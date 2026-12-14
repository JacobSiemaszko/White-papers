import sys
sys.argv=[sys.argv[0]]
from chains import parse, analyse
for line in ["17 bcdef,afghc,abhid,acijke,adklf,aelmgb,bfmnh,bgnoic,chojd,diopk,djple,ekpqmf,flqng,gmqoh,hnqpji,joqlk,lponm",
             "17 bcdef,afghc,abhid,acijke,adklmf,aemgb,bfmnh,bgnoic,chojd,diopk,djple,ekpqm,elqngf,gmqoh,hnqpji,joqlk,lponm"]:
    n,rot=parse(line)
    print(line, 'degrees',sorted(len(r) for r in rot))
    for v in range(n):
        if len(rot[v])!=5: continue
        A,b1,b2,C,lens,cyc=analyse(n,rot,v)
        print('  v=%s A=%d B=%d C=%d chains(C per chain)=%s cycles=%s'%(chr(97+v),A,b1+b2,C,sorted(lens),cyc))
