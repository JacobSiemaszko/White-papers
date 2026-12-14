import sys
sys.argv=[sys.argv[0]]
from chains import parse, analyse
line="17 bcdef,afghijc,abjklmd,acme,admnogf,aegb,bfeoh,bgopqi,bhqkj,bikc,cjiql,ckqpnm,clned,emlpo,enphg,honlq,hplki"
n,rot=parse(line)
print('degrees',[len(r) for r in rot])
for v in range(n):
    if len(rot[v])!=5: continue
    A,b1,b2,C,lens,cyc=analyse(n,rot,v)
    print('  v=%s ring=%s A=%d B=%d C=%d chains(C per chain)=%s cycles=%s  2C-3B=%d'%(chr(97+v),''.join(chr(97+x) for x in rot[v]),A,b1+b2,C,sorted(lens),cyc,2*C-3*(b1+b2)))
