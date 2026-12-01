"""Cliente mínimo CDP com biblioteca padrão para Chromium já instalado.
Perfil efêmero local; não usa perfil pessoal, credenciais de navegador ou serviços externos.
"""
import base64
import json
import os
from pathlib import Path
import shutil
import socket
import struct
import subprocess
import tempfile
import time
import urllib.request

class Browser:
    def __init__(self):
        candidates = [Path(p) for p in [os.environ.get('CHROME_BIN'), shutil.which('chromium'), shutil.which('google-chrome')] if p]
        candidates += sorted((Path.home()/'.cache/ms-playwright').glob('chromium-*/chrome-linux64/chrome'), reverse=True)
        executable = next((str(p) for p in candidates if p.is_file()), None)
        if not executable:
            raise RuntimeError('Chromium local não disponível')
        self.profile = tempfile.mkdtemp(prefix='helpdesk-browser-')
        self.process = subprocess.Popen([executable, '--headless', '--no-sandbox', '--disable-dev-shm-usage', '--disable-background-networking', '--disable-component-update', '--disable-sync', '--no-first-run', '--no-default-browser-check', '--disable-extensions', '--remote-debugging-port=0', '--remote-debugging-address=127.0.0.1', '--user-data-dir='+self.profile, 'about:blank'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.sock = None
        self.counter = 0
        try:
            for _ in range(100):
                f = Path(self.profile, 'DevToolsActivePort')
                if f.exists(): break
                if self.process.poll() is not None: raise RuntimeError('Chromium não iniciou')
                time.sleep(.1)
            port = int(f.read_text().splitlines()[0])
            with urllib.request.urlopen(f'http://127.0.0.1:{port}/json/list', timeout=5) as r:
                target = next(t for t in json.load(r) if t['type']=='page')
            from urllib.parse import urlsplit
            url = urlsplit(target['webSocketDebuggerUrl'])
            self.sock = socket.create_connection((url.hostname, url.port), timeout=10)
            key = base64.b64encode(os.urandom(16)).decode()
            self.sock.sendall((f'GET {url.path} HTTP/1.1\r\nHost: {url.netloc}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n').encode())
            response = b''
            while not response.endswith(b'\r\n\r\n'): response += self.sock.recv(1)
            if b' 101 ' not in response.split(b'\r\n')[0]: raise RuntimeError('CDP não conectou')
            self.call('Page.enable')
            self.call('Runtime.enable')
            self.call('Network.enable')
        except Exception:
            self.close()
            raise

    def read(self, n):
        result = b''
        while len(result)<n:
            chunk=self.sock.recv(n-len(result))
            if not chunk: raise RuntimeError('CDP desconectado')
            result+=chunk
        return result

    def frame(self, payload, opcode=1):
        mask=os.urandom(4);size=len(payload)
        header=bytes([0x80|opcode,0x80|(size if size<126 else 126 if size<65536 else 127)])
        if size>=126:header+=struct.pack('!H' if size<65536 else '!Q',size)
        self.sock.sendall(header+mask+bytes(c^mask[i%4] for i,c in enumerate(payload)))

    def receive(self):
        parts=b''
        while True:
            first,second=self.read(2);size=second&127
            if size==126:size=struct.unpack('!H',self.read(2))[0]
            if size==127:size=struct.unpack('!Q',self.read(8))[0]
            mask=self.read(4) if second&128 else None
            payload=self.read(size)
            if mask:payload=bytes(c^mask[i%4] for i,c in enumerate(payload))
            if first&15==8:raise RuntimeError('CDP fechou conexão')
            if first&15==9:self.frame(payload,10);continue
            if first&15==10:continue
            parts+=payload
            if first&128:return json.loads(parts)

    def call(self, method, params=None):
        self.counter+=1;identifier=self.counter
        self.frame(json.dumps(dict(id=identifier,method=method,params=params or {})).encode())
        while True:
            result=self.receive()
            if result.get('id')==identifier:
                if 'error' in result:raise RuntimeError('Falha CDP: '+method)
                return result.get('result',{})

    def evaluate(self, expression):
        result=self.call('Runtime.evaluate',dict(expression=expression,returnByValue=True,awaitPromise=True))
        if 'exceptionDetails' in result:raise RuntimeError('Expressão de verificação do navegador falhou')
        return result['result'].get('value')

    def navigate(self, path):
        self.call('Page.navigate',dict(url='http://127.0.0.1:8082'+path))
        for _ in range(100):
            try:
                if self.evaluate('document.readyState')=='complete': return
            except RuntimeError:pass
            time.sleep(.05)
        raise RuntimeError('Página não concluiu carregamento')

    def login_cookie(self, client):
        cookie=next(c for c in client.jar if c.name=='helpdesk_session')
        assert self.call('Network.setCookie',dict(name=cookie.name,value=cookie.value,url='http://127.0.0.1:8082',httpOnly=True,sameSite='Lax'))['success']

    def viewport(self,width,height=900):
        self.call('Emulation.setDeviceMetricsOverride',dict(width=width,height=height,deviceScaleFactor=1,mobile=width<768))

    def screenshot(self,path):
        result=self.call('Page.captureScreenshot',dict(format='png',captureBeyondViewport=False))
        Path(path).write_bytes(base64.b64decode(result['data']))

    def close(self):
        if self.sock:self.sock.close()
        self.process.terminate()
        try:self.process.wait(timeout=5)
        except subprocess.TimeoutExpired:self.process.kill();self.process.wait()
        shutil.rmtree(self.profile,ignore_errors=True)
