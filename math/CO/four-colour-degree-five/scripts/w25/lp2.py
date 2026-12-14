import sys, pickle, numpy as np
from scipy.optimize import linprog
from feat2 import NAMES, NF
rows={}
for f in sys.argv[1:]:
    for k,v in pickle.load(open(f,'rb')).items():
        if k not in rows or rows[k]>v: rows[k]=v
A=np.array(list(rows.keys()),dtype=float); b=np.array(list(rows.values()),dtype=float)
n=A.shape[1]
c=np.zeros(n+1); c[-1]=-1
Aub=np.hstack([A,np.ones((A.shape[0],1))])
res=linprog(c,A_ub=Aub,b_ub=b,bounds=[(-50,50)]*n+[(None,5)],method='highs')
print('rows',A.shape[0],'status',res.status,res.message[:60])
if res.status==0:
    t=res.x[-1]; print('best margin t =',round(t,4)); th=res.x[:-1]
    print('bad :',{NAMES[i]:round(th[i],3) for i in range(NF) if abs(th[i])>1e-9})
    print('good:',{NAMES[i]:round(th[NF+i],3) for i in range(NF) if abs(th[NF+i])>1e-9})
    if t<0:
        slack=b-A@th; worst=np.argsort(slack)[:4]
        for i in worst: print('  tight row',A[i].astype(int).tolist(),'rhs',b[i],'slack',round(slack[i],3))
