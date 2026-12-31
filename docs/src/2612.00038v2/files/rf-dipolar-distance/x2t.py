import re,html,sys
for f in sys.argv[1:]:
    t=open(f).read(); t=re.sub(r'<(/?)(sup|sub|italic|bold)[^>]*>','',t); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))); open(f[:-4]+'.txt','w').write(t); print(f,t[:160] and re.sub(r'\s+',' ',t)[60:200],len(t))
