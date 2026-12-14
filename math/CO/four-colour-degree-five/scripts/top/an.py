import pickle
from fractions import Fraction
from collections import Counter
res=pickle.load(open('res2.pkl','rb'))+pickle.load(open('res3.pkl','rb'))
c=Counter()
for x in res:
    sp,sb=sum(x[3]),sum(x[4])
    if sb: c[Fraction(sp,sb)]+=1
print(sorted(c.items())[:8])
print("deg-min by n:")
bn={}
for x in res:
    sp,sb=sum(x[3]),sum(x[4])
    if sb:
        r=Fraction(sp,sb); bn[x[0]]=min(bn.get(x[0],99),r)
print(sorted(bn.items()))
