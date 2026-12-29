"""Loopback adapter smoke test with synthetic model responses."""
import json, os, threading
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from unittest.mock import patch
from local import Handler, HOST, PROMPT

class Fake(Handler):
    def do_POST(self):
        payload=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        assert self.path=='/v1/chat/completions' and payload['messages'][0]['content'].startswith(PROMPT)
        self.send(200,json.dumps({'choices':[{'message':{'content':'模拟答复'}}]}).encode())

def start(handler):
    s=ThreadingHTTPServer(('127.0.0.1',0),handler)
    threading.Thread(target=s.serve_forever,daemon=True).start()
    return s

if __name__=='__main__':
    http,fake=start(Handler),start(Fake)
    def call(code,origin='http://'+HOST,path='/review',data=None):
        client=HTTPConnection('127.0.0.1',http.server_port,timeout=5)
        body=json.dumps(data if data is not None else dict(msg='收到',ctx='',goal='',draft='',task='理解来话'))
        client.request('POST',path,body,{'Host':HOST,'Origin':origin,'Content-Type':'application/json'})
        r=client.getresponse()
        assert r.status==code,(r.status,code)
        content=r.read()
        if code==200:
            assert json.loads(content)['answer']=='模拟答复'
        client.close()
    try:
        with patch.dict(os.environ,{'BETWEEN_PORT':str(fake.server_port),'BETWEEN_MODEL':'test'}):
            call(200)
            call(403,'https://example.invalid')
            call(400,data={})
            call(413,data='a'*21000)
            os.environ['BETWEEN_MODEL']=''
            call(503)
        print("5 adapter checks passed (stub only)")
    finally:
        for s in [http,fake]:
            s.shutdown()
            s.server_close()
