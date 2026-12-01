# (b) 一度でも 3 m 以内 の既存の値から、灯り無しの背景 σ0（background_1110.jsonl）を引いた値と傾き・比を出す
import json, math
bg={(r['lo'],r['hi']):r['sig0_ever'] for r in map(json.loads,open('background_1110.jsonl'))}
th=bg[(0.5,40.0)]; tn=bg[(0.5,3.0)]; b1=bg[(0.5,2.5)]; b2=bg[(3.0,5.0)]
A=[json.loads(l) for l in open('rev4_a_1109.jsonl')]
def g(tag,I): return [r for r in A if r['tag']==tag and r['I']==I][0]
out=[]
k8={I:g('厚い層k8',I)['sig_ever'] for I in (4.0,16.0,64.0,400.0)}
d={I:v-th for I,v in k8.items()}
sl=lambda a,b,x,y: math.log(y/x)/math.log(b/a)
out.append(dict(item='厚い層k8 傾き(b-σ0)',all=round(sl(4,400,d[4.0],d[400.0]),3),seg=[round(sl(4,16,d[4.0],d[16.0]),3),round(sl(16,64,d[16.0],d[64.0]),3),round(sl(64,400,d[64.0],d[400.0]),3)]))
out.append(dict(item='厚い層k8 傾き(a)',all=round(sl(4,400,g('厚い層k8',4.0)['sig_total'],g('厚い層k8',400.0)['sig_total']),3)))
for tag,bgv in (('薄い層k16',tn),('厚い層k16',th)):
    n,f=g(tag,400.0),g(tag,3.2)
    out.append(dict(item=f'{tag} 月の比',b=round(n['sig_ever']/f['sig_ever'],2),b_minus_bg=round((n['sig_ever']-bgv)/(f['sig_ever']-bgv),2),a=round(n['sig_total']/f['sig_total'],2),a_minus_bg=round((n['sig_total']-(0.33 if bgv==tn else 0))/(f['sig_total']-(0.33 if bgv==tn else 0)),2)))
out.append(dict(item='Rc5 地面近く 月の比',b=round(80.36/19.13,2),b_minus_bg=round((80.36-tn)/(19.13-tn),2),a=round(80.36/16.69,2)))
for r in map(json.loads,open('moon_v_1109.jsonl')):
    bgv=b1 if r['band']==[0.5,2.5] else b2
    out.append(dict(item=f"moon_v 帯{r['band']} v={r['speed']}",b=r['ratio'],b_minus_bg=round((r['new']-bgv)/(r['full']-bgv),2)))
for r in map(json.loads,open('slope_v_1109.jsonl')):
    out.append(dict(item=f"slope_v v={r['speed']}",b=r['slope'],b_minus_bg=round(sl(4,64,r['sig4']-th,r['sig64']-th),3)))
S=[json.loads(l) for l in open('rev4_c_1109.jsonl')]
ss=[sl(4,64,r['ever4']-th,r['ever64']-th) for r in S]
m=sum(ss)/5; sd=(sum((x-m)**2 for x in ss)/4)**.5
out.append(dict(item='種5本 傾き(b-σ0)',each=[round(x,3) for x in ss],mean=round(m,3),ci95=[round(m-2.776*sd/5**.5,3),round(m+2.776*sd/5**.5,3)]))
for o in out: print(json.dumps(o,ensure_ascii=False))
