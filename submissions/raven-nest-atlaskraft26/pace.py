# Whole-second reference simulation. Actions resolve at the beginning of each second.
def run(misses=(),interval=35,feed=True):
 h,g,f,empty=65,0,0,0
 for t in range(1800):
  if feed and t%40==16 and (t-16)//40 not in misses:h=min(100,h+26)
  if interval and t>=30 and (t-30)%interval==0 and h>=25 and f<100:
   h-=4;f=min(100,f+5)
  g=min(100000,g+(140 if h>=50 else 85 if h>=20 else 30 if h else 0))
  h=max(0,round(h-.42,2));empty=empty+1 if h==0 else 0
  if empty==30:return ('death',t+1)
  if g==100000 and f==100:return ('ready',t+1)
 return ('waiting',g,f)
for case in [{},{'misses':[2,5,8]},{'interval':43},{'feed':False,'interval':0},{'interval':0}]:print(case,run(**case))
assert run()==('ready',715)
assert run(interval=0)==('waiting',100000,0)
assert run(feed=False,interval=0)==('death',184)
assert run(misses=[2,5,8])==('ready',810)
assert run(interval=43)==('ready',848)
