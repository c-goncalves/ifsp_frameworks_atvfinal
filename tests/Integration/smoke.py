#!/usr/bin/env python3
"""Verificações incrementais locais B01–B06; não substitui a auditoria B07.
Cria uma conta/chamados próprios de teste e os remove ao terminar, sem tocar no seed.
"""
import http.cookiejar
import json
from pathlib import Path
import re
import secrets
import subprocess
import urllib.error
import urllib.parse
import urllib.request

BASE = 'http://127.0.0.1:8082'
ROOT = Path(__file__).resolve().parents[2]

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

class Client:
    def __init__(self):
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar), NoRedirect())

    def request(self, path, data=None, expected=200):
        request = urllib.request.Request(BASE + path, data=urllib.parse.urlencode(data).encode() if data is not None else None)
        try:
            response = self.opener.open(request, timeout=10)
        except urllib.error.HTTPError as error:
            response = error
        body = response.read().decode()
        assert response.code == expected, f'{path}: HTTP {response.code}, esperado {expected}'
        return body, response.headers

    def csrf(self, path):
        body, _ = self.request(path)
        return re.search(r'name="csrf" value="([a-f0-9]+)"', body)[1]

    def login(self, email, password):
        token = self.csrf('/auth/login.php')
        before = next(c.value for c in self.jar if c.name == 'helpdesk_session')
        self.request('/auth/login.php', {'csrf': token, 'email': email, 'login_senha': password}, 303)
        after = next(c.value for c in self.jar if c.name == 'helpdesk_session')
        assert before != after, 'ID de sessão não regenerado'
        return self.request('/', expected=302)[1]['Location']

    def post(self, path, data, token_path, expected=303):
        data = dict(data, csrf=self.csrf(token_path))
        return self.request(path, data, expected)

# Queries restritas à inspeção e à limpeza da conta criada por este script.
PHP_DB = r'''require "vendor/autoload.php";
$db=HelpDesk\Config\Database::connect();
$p=json_decode(stream_get_contents(STDIN),true,512,JSON_THROW_ON_ERROR);
if($p['op']==='inspect') {
 $out=[];
 foreach(['users','tickets'] as $table) {$out[$table]=(int)$db->query("SELECT COUNT(*) FROM $table")->fetchColumn();}
 $q=$db->prepare('SELECT id,perfil,password_hash FROM users WHERE email=?');$q->execute([$p['email']]);$u=$q->fetch();
 $out['funcionario']=$u && $u['perfil']==='funcionario';
 $out['hash_ok']=$u && password_verify($p['password'],$u['password_hash']);
 $q=$db->prepare('SELECT id,user_id,status,resposta,titulo,descricao FROM tickets WHERE titulo LIKE ?');$q->execute([$p['prefix'].'%']);$out['tickets_test']=$q->fetchAll();
 $out['counts']=$db->query('SELECT user_id,status,COUNT(*) AS total FROM tickets GROUP BY user_id,status')->fetchAll();
 $out['schema']=$db->query("SELECT table_name,column_name,column_default,column_type FROM information_schema.columns WHERE table_schema=DATABASE() AND column_name IN ('perfil','status')")->fetchAll();
 echo json_encode($out);
} elseif($p['op']==='cleanup') {
 $db->beginTransaction();$q=$db->prepare('SELECT id,password_hash FROM users WHERE email=?');$q->execute([$p['email']]);$u=$q->fetch();
 if($u && password_verify($p['password'],$u['password_hash'])) {
  $q=$db->prepare('DELETE FROM tickets WHERE user_id=?');$q->execute([$u['id']]);
  $q=$db->prepare('DELETE FROM users WHERE id=?');$q->execute([$u['id']]);
 }
 $db->commit();
}'''

def database(op, email, password, prefix):
    result = subprocess.run(['docker', 'exec', '-i', 'helpdesk-app', 'php', '-r', PHP_DB], input=json.dumps(dict(op=op, email=email, password=password, prefix=prefix)), text=True, capture_output=True)
    if result.returncode:
        raise AssertionError('Falha na inspeção/limpeza do banco; revisar localmente sem divulgar credenciais.')
    return json.loads(result.stdout) if result.stdout else None


def main():
    credentials = json.loads((ROOT / '.env.demo.json').read_text())
    suffix = secrets.token_hex(5)
    email = f'incremental-{suffix}@example.test'
    password = secrets.token_urlsafe(15)
    prefix = 'Verificação ' + suffix
    user, carlos, mariana, admin = Client(), Client(), Client(), Client()
    try:
        # Entrada, cadastro, normalização, duplicidade e perfil controlado pelo servidor.
        _, headers = user.request('/', expected=302)
        assert headers['Location'] == '/auth/login.php'
        user.request('/employee/index.php', expected=302)
        user.request('/auth/register.php', {'nome': 'Teste'}, expected=403)
        invalid = dict(nome='Teste incremental', email=email, senha=password, confirmacao='divergente', perfil='administrador')
        user.post('/auth/register.php', invalid, '/auth/register.php', expected=422)
        valid = dict(invalid, email='  ' + email.upper() + '  ', confirmacao=password)
        user.post('/auth/register.php', valid, '/auth/register.php')
        user.post('/auth/register.php', dict(valid, email=email), '/auth/register.php', expected=422)
        user.post('/auth/login.php', {'email':email,'login_senha':'incorreta'}, '/auth/login.php', expected=422)
        assert user.login(email.upper(), password) == '/employee/index.php'
        initial = database('inspect', email, password, prefix)
        assert initial['funcionario'] and initial['hash_ok']
        body, _ = user.request('/employee/index.php')
        assert 'Nenhum chamado encontrado' in body
        assert all(f'data-status="{s}">0</p>' in body for s in ['pendente','em_atendimento','resolvido'])
        user.request('/admin/index.php', expected=403)
        print('B02/B03: cadastro, normalização, duplicidade, perfil fixo, hash, login e sessão: OK')

        assert carlos.login('carlos@example.test', credentials['carlos@example.test']) == '/employee/index.php'
        assert mariana.login('mariana@example.test', credentials['mariana@example.test']) == '/employee/index.php'
        assert admin.login('roberto@example.test', credentials['roberto@example.test']) == '/admin/index.php'
        cb, _ = carlos.request('/employee/index.php')
        mb, _ = mariana.request('/employee/index.php')
        carlos_ids = set(re.findall(r'data-ticket-id="(\d+)"', cb))
        mariana_ids = set(re.findall(r'data-ticket-id="(\d+)"', mb))
        assert carlos_ids and mariana_ids and not carlos_ids & mariana_ids
        carlos.request('/employee/ticket.php?id=' + next(iter(mariana_ids)), expected=404)
        admin.request('/employee/create.php', expected=403)

        payload = dict(titulo=prefix, descricao='Descrição fictícia para teste incremental.', categoria='software', prioridade='media', user_id='999999', status='resolvido', resposta='injetada')
        user.post('/employee/create.php', dict(payload, titulo='X'), '/employee/create.php', expected=422)
        _, headers = user.post('/employee/create.php', payload, '/employee/create.php')
        ticket_id = re.search(r'id=(\d+)', headers['Location'])[1]
        path = '/employee/ticket.php?id=' + ticket_id
        state = database('inspect', email, password, prefix)
        ticket = state['tickets_test'][0]
        assert ticket['status']=='pendente' and ticket['resposta'] is None
        assert str(ticket['user_id']) != '999999'
        edited = dict(payload, id=ticket_id, titulo=prefix+' editado', descricao='Texto <strong>literal</strong> de teste seguro.')
        user.post('/employee/edit.php', edited, '/employee/edit.php?id='+ticket_id)
        user.post('/employee/edit.php', edited, '/employee/edit.php?id='+ticket_id) # no-op permitido
        body, _ = user.request(path)
        assert '&lt;strong&gt;literal&lt;/strong&gt;' in body and '<strong>literal</strong>' not in body
        user.request('/employee/delete.php?id='+ticket_id, expected=405)
        user.request('/employee/delete.php', {'id':ticket_id,'confirmar':'sim'}, expected=403)
        print('B04: isolamento, criação controlada, edição/no-op, escape e exclusão protegida: OK')

        adminpath = '/admin/ticket.php?id=' + ticket_id
        user.request('/admin/status.php', {'id':ticket_id}, expected=403)
        admin.post('/admin/status.php', {'id':ticket_id,'status':'resolvido','status_anterior':'pendente'}, adminpath, expected=422)
        admin.post('/admin/response.php', {'id':ticket_id,'resposta':'Primeira resposta.'}, adminpath)
        admin.post('/admin/response.php', {'id':ticket_id,'resposta':'Resposta administrativa editada.'}, adminpath)
        admin.post('/admin/status.php', {'id':ticket_id,'status':'em_atendimento','status_anterior':'pendente'}, adminpath)
        # Formulário preparado antes da transição não autoriza gravar depois dela.
        user.post('/employee/edit.php', edited, path, expected=403)
        user.post('/employee/delete.php', {'id':ticket_id,'confirmar':'sim'}, path, expected=403)
        admin.post('/admin/status.php', {'id':ticket_id,'status':'resolvido','status_anterior':'em_atendimento'}, adminpath)
        admin.post('/admin/status.php', {'id':ticket_id,'status':'pendente','status_anterior':'resolvido'}, adminpath, expected=422)
        body, _ = user.request(path)
        assert 'Resposta administrativa editada.' in body and 'apenas para consulta' in body
        user.request('/employee/edit.php?id='+ticket_id, expected=403)
        state=database('inspect', email, password, prefix)
        assert state['tickets_test'][0]['titulo']==prefix+' editado'
        assert len(state['tickets_test'])==1 and state['tickets_test'][0]['status']=='resolvido'
        print('B05: atendimento/resposta, transições, conteúdo preservado e bloqueio após status: OK')

        for client, is_admin in [(user,False),(carlos,False),(admin,True)]:
            body, _=client.request('/admin/index.php' if is_admin else '/employee/index.php')
            ids=set(re.findall(r'data-ticket-id="(\d+)"',body))
            assert ('href="/employee/create.php"' in body) == (not is_admin)
            assert ('Painel global' in body)==is_admin
            assert sum(int(n) for n in re.findall(r'data-status="[a-z_]+">(\d+)</p>',body))==len(ids)
            assert len(ids)==(state['tickets'] if is_admin else (1 if client is user else 3))
        admin.post('/admin/delete.php', {'id':ticket_id,'confirmar':'sim'}, adminpath)
        user.request(path, expected=404)
        # Exclusão de pendente pelo proprietário, usando somente dados criados pelo teste.
        _, headers=user.post('/employee/create.php', payload, '/employee/create.php')
        second=re.search(r'id=(\d+)',headers['Location'])[1]
        user.post('/employee/delete.php', {'id':second,'confirmar':'sim'}, '/employee/ticket.php?id='+second)
        token=user.csrf('/employee/index.php')
        user.request('/auth/logout.php', {'csrf':token}, expected=303)
        user.request('/employee/index.php', expected=302)
        print('B06: contagens reais, menu por perfil, exclusões permitidas e logout: OK')
    finally:
        database('cleanup', email, password, prefix)
        print('Limpeza: somente a conta e os chamados gerados nesta execução foram removidos.')
    print('Verificações incrementais concluídas; auditoria final e revisão visual permanecem pendentes.')

if __name__ == '__main__':
    main()
