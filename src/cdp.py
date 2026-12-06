import json, subprocess, time, urllib.request, base64, websocket, os, sys
class B:
    def __init__(s, port=9222):
        s.p = subprocess.Popen(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--remote-debugging-port=%d'%port,'--user-data-dir=/tmp/cd%d'%port,'about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        for _ in range(50):
            try:
                req=urllib.request.Request('http://127.0.0.1:%d/json/new?about:blank'%port,method='PUT'); d=json.load(urllib.request.urlopen(req)); break
            except Exception: time.sleep(.2)
        s.ws=websocket.create_connection(d['webSocketDebuggerUrl'],timeout=30); s.i=0; s.errors=[]
        s.send('Runtime.enable'); s.send('Page.enable'); s.send('Log.enable')
    def send(s,m,p=None):
        s.i+=1; s.ws.send(json.dumps({'id':s.i,'method':m,'params':p or {}}))
        while True:
            r=json.loads(s.ws.recv())
            if r.get('method')=='Runtime.exceptionThrown': s.errors.append(r['params']['exceptionDetails'].get('exception',{}).get('description','exc'))
            if r.get('method')=='Log.entryAdded' and r['params']['entry']['level']=='error': s.errors.append(r['params']['entry']['text']+' '+r['params']['entry'].get('url',''))
            if r.get('id')==s.i: return r.get('result',{})
    def nav(s,url,w=1280,h=800,mobile=False):
        s.send('Emulation.setDeviceMetricsOverride',{'width':w,'height':h,'deviceScaleFactor':1,'mobile':mobile})
        s.send('Page.navigate',{'url':url}); time.sleep(1.0)
    def ev(s,js):
        r=s.send('Runtime.evaluate',{'expression':js,'returnByValue':True,'awaitPromise':True})
        if 'exceptionDetails' in r: raise Exception(str(r['exceptionDetails'])[:300])
        return r['result'].get('value')
    def shot(s,path,full=True):
        h=s.ev('document.documentElement.scrollHeight') if full else None
        if full:
            w=s.ev('window.innerWidth'); s.send('Emulation.setDeviceMetricsOverride',{'width':w,'height':min(h,3000),'deviceScaleFactor':1,'mobile':s.ev('/Mobi|Android/.test(navigator.userAgent)') or w<500})
            time.sleep(.3)
        d=s.send('Page.captureScreenshot',{'format':'png'})
        open(path,'wb').write(base64.b64decode(d['data']))
    def close(s):
        try: s.p.terminate()
        except Exception: pass
