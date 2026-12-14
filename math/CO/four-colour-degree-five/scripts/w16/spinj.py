# Check: traces of five spin-j generators for a good pattern (x x x y z) and a bad pattern (x y x z x), against the predicted
# weights  good ~ (3c-1),  bad ~ -(2-c)  with c = j(j+1)   (relative sign from the j=1/2 case: +2i vs -2i)
import numpy as np
def spin(j):
    d=int(round(2*j+1)); m=[j-k for k in range(d)]
    Jp=np.zeros((d,d),complex)
    for k in range(1,d): Jp[k-1,k]=np.sqrt(j*(j+1)-m[k]*(m[k]+1))
    Jm=Jp.conj().T; return (Jp+Jm)/2,(Jp-Jm)/(2*j_),np.diag(m).astype(complex)
j_=1j
for j in [0.5,1,1.5,2,2.5,3,5]:
    X,Y,Z=spin(j); c=j*(j+1); d=2*j+1
    good=np.trace(X@X@X@Y@Z); bad=np.trace(X@Y@X@Z@X)
    # also the other good pattern orderings and bad ones
    good2=np.trace(X@X@Y@Z@X); bad2=np.trace(X@Y@X@X@Z)
    print(f"j={j}: good={good:.4f} bad={bad:.4f}  good/(i d c (3c-1))={good/(1j*d*c*(3*c-1)):.5f}  bad/(i d c (2-c))={bad/(1j*d*c*(2-c)) if abs(2-c)>1e-9 else 0:.5f}   [good2={good2:.3f} bad2={bad2:.3f}]")
