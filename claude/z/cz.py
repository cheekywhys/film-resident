import base64,sys
from playwright.sync_api import sync_playwright
JS="""()=>{const W=WC,A=CNU.A;const S=W.scene('cov',0,X=>{
A(X,'US',{r:310,path:[[0,440,1230],[9,440,1230]],eyes:[[0,'Ужас']],mouth:[[0,'челюсть вниз']],hands:[[0,'машет в панике']],gaze:()=>[.15,.05]});
A(X,'BR',{r:310,path:[[0,2120,1230],[9,2120,1230]],eyes:[[0,'Ужас']],mouth:[[0,'вопль вбок']],hands:[[0,'за щёки']],gaze:()=>[-.15,.05]});
A(X,'JP',{r:245,path:[[0,1285,1330],[9,1285,1330]],eyes:[[0,'Ужас']],mouth:[[0,'дуга ужаса']],hands:[[0,'нет']],gaze:()=>[0,.05]});
return{END:9,loc:'summit',shots:[[[0,1280,720,.75],[9,1280,720,.75]]]};});
const c=document.getElementById('c');S.draw(c.getContext('2d'),2.3);return c.toDataURL('image/png')}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/can/w/index.html');g.wait_for_function('window.ready===1',timeout=120000)
    open('/tmp/cz.png','wb').write(base64.b64decode(g.evaluate(JS).split(',')[1]))
