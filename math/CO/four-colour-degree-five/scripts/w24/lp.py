import sys, pickle, numpy as np
from scipy.optimize import linprog
rows={}
for f in sys.argv[1:]:
    for k,v in pickle.load(open(f,'rb')).items():
        if k not in rows or rows[k]>v: rows[k]=v
A=np.array(list(rows.keys()),dtype=float); b=np.array(list(rows.values()),dtype=float)
n=A.shape[1]
# maximise t subject to A theta + t <= b
c=np.zeros(n+1); c[-1]=-1
Aub=np.hstack([A,np.ones((A.shape[0],1))])
res=linprog(c,A_ub=Aub,b_ub=b,bounds=[(-100,100)]*n+[(None,5)],method='highs')
print('rows',A.shape[0],'status',res.status,res.message[:60])
if res.status==0:
    t=res.x[-1]; print('best margin t =',round(t,4))
    names=['1','Xm','Xo','Ym','Yo','Zm','Zo','psi','act','pas','act*pas']
    th=res.x[:-1]
    print('bad :',{names[i]:round(th[i],3) for i in range(11)})
    print('good:',{names[i]:round(th[11+i],3) for i in range(11)})
    if t<0:
        slack=b-A@th; worst=np.argsort(slack)[:5]
        for i in worst: print('  tight row',A[i].astype(int).tolist(),'rhs',b[i],'slack',round(slack[i],3))
