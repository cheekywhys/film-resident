from shariki import *
b=img('hall3.jpg').copy()
for n,g,x,fr in(('us',dict(CALM,mc=.05,mw=.2),205,0),('br',GRIN,590,40),('de',SMIRK,960,20),('it',LAUGH,1330,60),('jp',WORRY,1715,80)): b=sharik(b,n,g,fr,x,900,166)
cv2.imwrite('/home/claude/OBRAZEC_shariki.jpg',b[150:1080][...,::-1],[1,95])
