#!/usr/bin/env python3
"""TS01–TS12 locais; reutiliza Client do smoke; preserva o estado original do banco."""
import copy
import html
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys
sys.dont_write_bytecode=True
from smoke import Client, ROOT
sys.path.insert(0,str(ROOT/'tests/E2E'))
from browser import Browser

PHP = r'''require "vendor/autoload.php"; $db=HelpDesk\Config\Database::connect();
$p=json_decode(stream_get_contents(STDIN),true,512,JSON_THROW_ON_ERROR);
if($p['op']==='snapshot') {
 $data=[];foreach(['users','tickets'] as $table){$data[$table]=$db->query("SELECT * FROM $table ORDER BY id")->fetchAll();}
 echo json_encode(['fingerprint'=>hash('sha256',json_encode($data)),'users'=>count($data['users']),'tickets'=>count($data['tickets'])]);
} elseif($p['op']==='hashes') {
 $valid=true;$count=0;foreach($db->query('SELECT email,password_hash FROM users') as $u){$count++;$valid=$valid && password_get_info($u['password_hash'])['algo']!==null;
 if(isset($p['credentials'][$u['email']])){$valid=$valid && password_verify($p['credentials'][$u['email']],$u['password_hash']) && $p['credentials'][$u['email']]!==$u['password_hash'];}}
 echo json_encode(['valid'=>$valid,'count'=>$count]);
} elseif($p['op']==='counts') {
 $q=$db->prepare('SELECT t.status,COUNT(*) AS total FROM tickets t JOIN users u ON u.id=t.user_id WHERE u.email=? GROUP BY t.status');$q->execute([$p['email']]);echo json_encode($q->fetchAll());
} elseif($p['op']==='user') {
 $q=$db->prepare('SELECT id,perfil FROM users WHERE email=?');$q->execute([$p['email']]);echo json_encode($q->fetch());
} elseif($p['op']==='cleanup') {
 $db->beginTransaction();
 foreach($p['ids'] as $id){$q=$db->prepare('DELETE FROM tickets WHERE id=? AND titulo LIKE ?');$q->execute([$id,$p['prefix'].'%']);}
 $q=$db->prepare('SELECT id,password_hash FROM users WHERE email=?');$q->execute([$p['email']]);$u=$q->fetch();
 if($u && password_verify($p['password'],$u['password_hash'])){$q=$db->prepare('DELETE FROM tickets WHERE user_id=?');$q->execute([$u['id']]);$q=$db->prepare('DELETE FROM users WHERE id=?');$q->execute([$u['id']]);}
 $db->commit();echo '{}';
}'''

def database(op,**data):
    result=subprocess.run(['docker','exec','-i','helpdesk-app','php','-r',PHP],input=json.dumps(dict(op=op,**data)),text=True,capture_output=True)
    if result.returncode:raise RuntimeError('Inspeção do banco falhou; nenhum detalhe sensível exibido')
    return json.loads(result.stdout)

def cookie_copy(client):
    replay=Client()
    replay.jar.set_cookie(copy.copy(next(c for c in client.jar if c.name=='helpdesk_session')))
    return replay

def run():
    credentials=json.loads((ROOT/'.env.demo.json').read_text())
    baseline=database('snapshot')
    prefix='Auditoria '+secrets.token_hex(5)
    email='audit-'+secrets.token_hex(5)+'@example.test';password=secrets.token_urlsafe(18)
    results=[];ids=[];browser=None
    guest,carlos,mariana,admin,new=Client(),Client(),Client(),Client(),Client()
    def record(id,result,observed):
        results.append(dict(id=id,result=result,observed=observed))
        print(id+': '+result+' — '+observed,flush=True)
    def unchanged(before):
        assert database('snapshot')==before,'Operação negada alterou o banco'
    def deny(client,path,data,status):
        before=database('snapshot');client.request(path,data,expected=status);unchanged(before)
    def create(client,title):
        _,headers=client.post('/employee/create.php',dict(titulo=title,descricao='Descrição fictícia da auditoria final.',categoria='rede',prioridade='baixa'),'/employee/create.php')
        id=re.search(r'id=(\d+)',headers['Location'])[1];ids.append(id);return id
    try:
        routes=['/employee/index.php','/employee/create.php','/employee/edit.php?id=1','/employee/ticket.php?id=1','/admin/index.php','/admin/ticket.php?id=1']
        before=database('snapshot')
        for path in routes:guest.request(path,expected=302)
        for path in ['/employee/delete.php','/admin/delete.php','/admin/status.php','/admin/response.php']:guest.request(path,{},expected=303)
        unchanged(before);record('TS01','Aprovado','Rotas privadas de leitura/alteração bloqueadas sem sessão; banco intacto.')
        deny(guest,'/auth/login.php',dict(csrf=guest.csrf('/auth/login.php'),email='carlos@example.test',login_senha='Incorreta!123'),422)
        guest.request('/employee/index.php',expected=302);record('TS02','Aprovado','Senha incorreta recusada com HTTP 422; sem acesso privado.')
        assert database('hashes',credentials=credentials)['valid'];record('TS03','Aprovado','Hashes de todos os usuários reconhecidos; senhas fictícias verificadas sem expor valores.')
        for client,name in [(carlos,'carlos'),(mariana,'mariana'),(admin,'roberto')]:client.login(name+'@example.test',credentials[name+'@example.test'])
        cid=create(carlos,prefix+' Carlos');mid=create(mariana,prefix+' Mariana')
        for path in ['/employee/ticket.php?id='+mid,'/employee/edit.php?id='+mid]:deny(carlos,path,None,404)
        for path in ['/employee/edit.php','/employee/delete.php']:
            deny(carlos,path,dict(csrf=carlos.csrf('/employee/index.php'),id=mid,titulo='Não permitido',confirmar='sim'),404)
        record('TS04','Aprovado','Carlos recebeu 404 ao consultar/editar/excluir chamado temporário de Mariana; banco intacto.')
        new.post('/auth/register.php',dict(nome='Conta da auditoria',email=email,senha=password,confirmacao=password,perfil='administrador'),'/auth/register.php')
        assert database('user',email=email)['perfil']=='funcionario';new.login(email,password)
        deny(new,'/admin/index.php',None,403);record('TS05','Aprovado','Cadastro com perfil manipulado persistiu funcionário e não acessou admin.')
        for path in ['/admin/index.php','/admin/ticket.php?id='+cid]:deny(carlos,path,None,403)
        for path in ['/admin/status.php','/admin/response.php','/admin/delete.php']:
            deny(carlos,path,dict(csrf=carlos.csrf('/employee/index.php'),id=cid,status='resolvido',resposta='Proibida',confirmar='sim'),403)
        record('TS06','Aprovado','Todas as rotas administrativas recusaram funcionário com 403; banco intacto.')
        payload=dict(csrf=carlos.csrf('/employee/index.php'),id=cid,titulo=prefix+' Carlos',descricao='Conteúdo original de auditoria.',categoria='rede',prioridade='baixa',status='resolvido',resposta='Injetada',user_id='999999')
        carlos.request('/employee/edit.php',payload,303)
        body,_=carlos.request('/employee/ticket.php?id='+cid)
        assert 'Pendente' in body and 'Ainda não há resposta.' in body
        deny(carlos,'/admin/status.php',dict(csrf=payload['csrf'],id=cid,status='resolvido'),403)
        record('TS07','Aprovado','Campos status/resposta/autor injetados na edição ignorados; rota de status negada.')
        for attack in ["' OR 1=1 -- ","carlos@example.test' OR '1'='1"]:
            g=Client();deny(g,'/auth/login.php',dict(csrf=g.csrf('/auth/login.php'),email=attack,login_senha=attack),422)
        deny(carlos,"/employee/ticket.php?id=1%20OR%201=1",None,422)
        deny(carlos,'/employee/create.php',dict(csrf=carlos.csrf('/employee/create.php'),titulo='Ataque',descricao='Conteúdo de teste da auditoria',categoria="rede' OR 1=1 --",prioridade='alta'),422)
        injection=prefix+" ' OR 1=1 --"
        carlos.post('/employee/edit.php',dict(payload,titulo=injection),'/employee/edit.php?id='+cid)
        body,_=carlos.request('/employee/ticket.php?id='+cid);assert injection in html.unescape(body)
        record('TS08','Aprovado','Tentativas em login/ID/enum recusadas; texto SQL permaneceu literal, sem autenticar ou alterar estrutura.')
        attack='<script>window.__helpdesk_xss=1</script><img src=x onerror="window.__helpdesk_xss=2">'
        carlos.post('/employee/edit.php',dict(payload,titulo=prefix+' XSS '+attack[:47],descricao=attack),'/employee/edit.php?id='+cid)
        admin.post('/admin/response.php',dict(id=cid,resposta=attack),'/admin/ticket.php?id='+cid)
        for client,path in [(carlos,'/employee/ticket.php?id='+cid),(admin,'/admin/ticket.php?id='+cid)]:
            body,_=client.request(path);assert html.escape(attack,quote=True) in body and attack not in body
        try:browser=Browser()
        except (RuntimeError,OSError):browser=None
        if browser:
            browser.login_cookie(carlos)
            for path in ['/employee/index.php','/employee/ticket.php?id='+cid,'/employee/edit.php?id='+cid]:
                browser.navigate(path);assert browser.evaluate('window.__helpdesk_xss === undefined')
                assert browser.evaluate('document.querySelectorAll("script").length')==0
            browser.login_cookie(admin)
            for path in ['/admin/index.php','/admin/ticket.php?id='+cid]:
                browser.navigate(path);assert browser.evaluate('window.__helpdesk_xss === undefined')
            record('TS09','Aprovado','Título/descrição/resposta com payload escapados; Chromium não executou marcador em listas, detalhe e edição.')
        else:record('TS09','Não testado','Escape HTTP confirmado; execução no navegador indisponível.')
        carlos.post('/employee/edit.php',dict(payload,titulo=prefix+' Carlos',descricao='Descrição fictícia preservada após teste XSS.'),'/employee/edit.php?id='+cid)
        admin.post('/admin/response.php',dict(id=cid,resposta='Resposta fictícia após teste XSS.'),'/admin/ticket.php?id='+cid)
        postcases=[(Client(),'/auth/login.php',{'email':email,'login_senha':password}),(Client(),'/auth/register.php',{'nome':'Teste','email':'nao-criar@example.test','senha':password,'confirmacao':password}),(carlos,'/auth/logout.php',{}),(carlos,'/employee/create.php',payload),(carlos,'/employee/edit.php',dict(payload,id=cid)),(carlos,'/employee/delete.php',{'id':cid,'confirmar':'sim'}),(admin,'/admin/status.php',{'id':cid,'status':'em_atendimento','status_anterior':'pendente'}),(admin,'/admin/response.php',{'id':cid,'resposta':'Não gravar'}),(admin,'/admin/delete.php',{'id':cid,'confirmar':'sim'})]
        for client,path,data in postcases:
            for token in [None,'invalido']:
                data={k:v for k,v in data.items() if k!='csrf'}
                if token is not None:data['csrf']=token
                deny(client,path,data,403)
        record('TS10','Aprovado','Nove POST testados sem token e com token inválido; todos 403 e banco intacto.')
        admin.post('/admin/status.php',dict(id=cid,status='em_atendimento',status_anterior='pendente'),'/admin/ticket.php?id='+cid)
        deny(carlos,'/employee/edit.php?id='+cid,None,403)
        for path in ['/employee/edit.php','/employee/delete.php']:
            deny(carlos,path,dict(payload,csrf=carlos.csrf('/employee/index.php'),id=cid,confirmar='sim'),403)
        record('TS11','Aprovado','Próprio chamado em atendimento não pode ser editado/excluído, inclusive via POST; banco intacto.')
        for client,role in [(carlos,'employee'),(admin,'admin')]:
            replay=cookie_copy(client)
            client.post('/auth/logout.php',{},'/'+role+'/index.php')
            client.request('/'+role+'/index.php',expected=302)
            replay.request('/'+role+'/index.php',expected=302)
        record('TS12','Aprovado','Logout invalidou sessão; cookie antigo de funcionário/admin não reabre página privada.')
        visual(browser,mariana,new,credentials,results,mid)
    finally:
        if browser:browser.close()
        database('cleanup',ids=ids,prefix=prefix,email=email,password=password)
        final=database('snapshot')
        assert final==baseline,'Base original divergente após limpeza'
        print('Preservação: fingerprint original idêntico; somente dados temporários removidos.',flush=True)
        (ROOT/'docs/evidencias/auditoria-resultados.json').write_text(json.dumps(dict(tests=results,original_data_preserved=final==baseline,baseline_counts=dict(users=baseline['users'],tickets=baseline['tickets'])),ensure_ascii=False,indent=2))
    assert len([r for r in results if r['id'].startswith('TS')])==12
    return results

def visual(browser,employee,new,credentials,results,ticket):
    if not browser:
        results.append(dict(id='VISUAL',result='Não testado',observed='Chromium indisponível nesta execução.'))
        return
    evidence=ROOT/'docs/evidencias'
    admin=Client();admin.login('roberto@example.test',credentials['roberto@example.test'])
    # Não capturar páginas que contenham os payloads de XSS; somente dados fictícios normais.
    paths=[('/employee/index.php',employee),('/employee/create.php',employee),('/employee/ticket.php?id='+ticket,employee),('/employee/edit.php?id='+ticket,employee),('/admin/index.php',admin),('/admin/ticket.php?id='+ticket,admin)]
    observations=[]
    for width in [1366,360]:
        browser.viewport(width,900 if width>768 else 800)
        for path,client in paths:
            browser.login_cookie(client);browser.navigate(path)
            state=browser.evaluate('''(() => ({h1:document.querySelectorAll('h1').length,overflow:document.documentElement.scrollWidth>innerWidth,unlabeled:[...document.querySelectorAll('input:not([type=hidden]),textarea,select')].filter(e=>!e.labels?.length).length,main:!!document.querySelector('main'),nav:!!document.querySelector('nav'),passwords:[...document.querySelectorAll('input[type=password]')].some(e=>e.value.length>0)}))()''')
            assert state['h1']==1 and state['main'] and state['nav'] and not state['overflow'] and not state['unlabeled'] and not state['passwords'],(path,width,state)
            browser.call('Input.dispatchKeyEvent',dict(type='keyDown',key='Tab',code='Tab',windowsVirtualKeyCode=9))
            browser.call('Input.dispatchKeyEvent',dict(type='keyUp',key='Tab',code='Tab',windowsVirtualKeyCode=9))
            assert browser.evaluate('document.activeElement.tagName') in ['A','SUMMARY','BUTTON','INPUT','SELECT','TEXTAREA']
            observations.append(dict(path=path,width=width,overflow=False,labels=True,keyboard_focus=True))
            if path in ['/employee/index.php','/employee/create.php','/admin/index.php'] or path.startswith('/admin/ticket'):
                name=('mobile-' if width==360 else 'desktop-')+('admin-atendimento' if path.startswith('/admin/ticket') else path.strip('/').replace('/','-').replace('.php',''))+'.png'
                # Capturar apenas pixels visíveis; não salvar DOM, cookies ou campos ocultos.
                browser.evaluate("document.activeElement.blur()")
                browser.screenshot(evidence/name)
        # Menu móvel abre/fecha com teclado/HTML nativo e pode ser reaberto.
        browser.login_cookie(employee);browser.navigate('/employee/index.php')
        browser.evaluate("document.querySelector('details.sidebar').open=true;document.querySelector('details.sidebar summary').focus()")
        for expected_open in [False,True]:
            browser.call('Input.dispatchKeyEvent',dict(type='keyDown',key='Enter',code='Enter',text='\r',unmodifiedText='\r',windowsVirtualKeyCode=13))
            browser.call('Input.dispatchKeyEvent',dict(type='keyUp',key='Enter',code='Enter',windowsVirtualKeyCode=13))
            assert browser.evaluate("document.querySelector('details.sidebar').open")==expected_open
        assert browser.evaluate("[...document.querySelectorAll('.table thead th')].every(e=>getComputedStyle(e).whiteSpace==='nowrap')")
    # Login/cadastro sem sessão, desktop e móvel; senha vazia nas capturas.
    browser.call('Network.clearBrowserCookies')
    for width in [1366,360]:
        browser.viewport(width,800)
        for path in ['/auth/login.php','/auth/register.php']:
            browser.navigate(path)
            assert browser.evaluate('document.documentElement.scrollWidth<=innerWidth')
            assert browser.evaluate('[...document.querySelectorAll("input:not([type=hidden])")].every(e=>e.labels.length>0)')
    # Estado vazio com conta temporária sem chamados.
    browser.login_cookie(new);browser.navigate('/employee/index.php')
    assert browser.evaluate('document.body.innerText.includes("Nenhum chamado encontrado")')
    results.append(dict(id='VISUAL',result='Aprovado',observed='Chromium desktop 1366 e móvel 360: sete famílias de telas, labels, foco, menu e estado vazio; revisão humana aprofundada ainda recomendada.',checks=observations))
    print('VISUAL: Chromium desktop/móvel, screenshots e verificações de estrutura/foco: OK',flush=True)

def visual_only():
    credentials=json.loads((ROOT/'.env.demo.json').read_text())
    baseline=database('snapshot')
    employee=Client();employee.login('mariana@example.test',credentials['mariana@example.test'])
    body,_=employee.request('/employee/index.php')
    ticket=next(id for id in re.findall(r'data-ticket-id="(\d+)"',body) if '/employee/edit.php?id=' in employee.request('/employee/ticket.php?id='+id)[0])
    new=Client();email='visual-'+secrets.token_hex(5)+'@example.test';password=secrets.token_urlsafe(18)
    new.post('/auth/register.php',dict(nome='Revisão visual',email=email,senha=password,confirmacao=password),'/auth/register.php')
    new.login(email,password)
    browser=None;results=[]
    try:
        browser=Browser();visual(browser,employee,new,credentials,results,ticket)
    finally:
        if browser:browser.close()
        database('cleanup',ids=[],prefix='Sem registros',email=email,password=password)
        assert database('snapshot')==baseline
    p=ROOT/'docs/evidencias/auditoria-resultados.json'
    report=json.loads(p.read_text());report['tests']=[r for r in report['tests'] if r['id']!='VISUAL']+results
    report['visual_retest_after_table_refinement']=True
    p.write_text(json.dumps(report,ensure_ascii=False,indent=2))

def functional_extra():
    credentials=json.loads((ROOT/'.env.demo.json').read_text());before=database('snapshot')
    employee=Client();employee.login('carlos@example.test',credentials['carlos@example.test'])
    token=employee.csrf('/employee/create.php')
    valid=dict(csrf=token,titulo='Verificação não persistida',descricao='Descrição válida para testar erros.',categoria='rede',prioridade='baixa')
    for invalid in [dict(titulo=''),dict(descricao=''),dict(categoria='invalida'),dict(prioridade='invalida')]:
        body,_=employee.request('/employee/create.php',dict(valid,**invalid),422)
        assert 'SQLSTATE' not in body and 'Stack trace' not in body
        assert database('snapshot')==before
    employee.request('/employee/ticket.php?id=4294967294',expected=404)
    employee.request('/employee/ticket.php?id[]=1',expected=422)
    body,_=employee.request('/employee/index.php')
    expected={s:0 for s in ['pendente','em_atendimento','resolvido']}
    expected.update({r['status']:int(r['total']) for r in database('counts',email='carlos@example.test')})
    observed={s:int(n) for s,n in re.findall(r'data-status="([a-z_]+)">(\d+)</p>',body)}
    assert observed==expected
    assert database('snapshot')==before
    path=ROOT/'docs/evidencias/auditoria-resultados.json';report=json.loads(path.read_text())
    report['functional_extra']='Aprovado: campos obrigatórios, categoria/prioridade inválidas, ID inexistente/malformado e contagens por status conferidas diretamente no banco; erros sem persistência.'
    path.write_text(json.dumps(report,ensure_ascii=False,indent=2))
    print(report['functional_extra'])

if __name__=='__main__':
    if '--visual-only' in sys.argv:visual_only()
    elif '--functional-extra' in sys.argv:functional_extra()
    else:run()
