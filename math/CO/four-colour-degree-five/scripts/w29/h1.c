// klock4: Kempe classes of the 4-colourings of D = T - v (v of degree 5), and for EVERY class the refined counts
//   G0, G1, G2 (good colourings with 2, 1, 0 free moves), A, B (bad with 2, 1 free moves), Ck, Ci, Cs, Cd (locked: repairable / neither / one / both
//   rotation images locked).  Tests per class:  quarter law bad <= 3 good;  D: 2Cd <= 2A+B;  D2: 2Cd <= 2A+2Ck+G1;  J: 2C <= 3B;  F: 6C <= 12A+3B+4G1.
// usage: plantri -m5 -a N | ./klock4 [verbose]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MX 32
#define MAXC 8000000
int n,A_[MX][MX],rot[MX][MX],deg[MX],m,nbr[MX][MX],dg[MX],ordv[MX],col[MX];
uint64_t *code; unsigned char *kind,*h1,*h1s; int *par; long long nc; int degT[MX];
static uint64_t enc(const int*c){ uint64_t x=0; for(int i=0;i<m;i++) x=(x<<2)|c[i]; return x; }
static void rec(int i,int mx){ if(i==m){ if(nc<MAXC) code[nc]=enc(col); nc++; return; }
  int used=0; for(int t=0;t<dg[i];t++){int y=nbr[i][t]; if(y<i) used|=1<<col[y];}
  int top=mx+1>3?3:mx+1; for(int c=0;c<=top;c++) if(!(used>>c&1)){ col[i]=c; rec(i+1,c>mx?c:mx);} }
static int find(int x){ while(par[x]!=x){ par[x]=par[par[x]]; x=par[x]; } return x; }
static long long lookup(uint64_t x){ long long lo=0,hi=nc-1; while(lo<=hi){ long long mid=(lo+hi)/2; if(code[mid]==x) return mid; if(code[mid]<x) lo=mid+1; else hi=mid-1; } return -1; }
static void chain(const int*c,int s,int p,int q,int*in){ int st[MX],sp=0; memset(in,0,sizeof(int)*m); st[sp++]=s; in[s]=1;
  while(sp){ int u=st[--sp]; for(int e=0;e<dg[u];e++){ int w=nbr[u][e]; if(!in[w]&&(c[w]==p||c[w]==q)){ in[w]=1; st[sp++]=w; } } } }
enum {G0,G1,G2,tA,tB,Ck,Ci,Cs,Cd,NK};
static int classify(int*c){
  int in[MX],in2[MX]; int msk=0; for(int k=0;k<5;k++) msk|=1<<c[k];
  if(msk!=15){ // good: lone vertex u = the ring vertex whose two ring neighbours have different colours from each other and ...
    int u=-1; for(int k=0;k<5;k++){ int cnt=0; for(int l=0;l<5;l++) if(c[l]==c[k]) cnt++; if(cnt==1) u=k; }
    int z=0; while(msk>>z&1) z++;   // absent colour
    int p=c[(u+1)%5], q=c[(u+2)%5]; int f=0;
    chain(c,(u+1)%5,p,z,in); if(!in[(u+3)%5]) f++;
    chain(c,(u+2)%5,q,z,in); if(!in[(u+4)%5]) f++;
    return f==2?G0:(f==1?G1:G2); }
  int pp=-1,qq=-1; for(int a2=0;a2<5;a2++) for(int b2=a2+1;b2<5;b2++) if(c[a2]==c[b2]){pp=a2;qq=b2;}
  int j=((qq-pp)%5==3)?(pp+4)%5:(qq+4)%5; int n1=(j+1)%5,n2=(j+2)%5,n3=(j+3)%5,n4=(j+4)%5; int a=c[j],b=c[n1],cc=c[n2],d=c[n3];
  chain(c,j,a,cc,in); int x1=in[n2]; chain(c,j,a,d,in); int x2=in[n3];
  if(!x1&&!x2) return tA; if(!x1||!x2) return tB;
  chain(c,n1,b,d,in); chain(c,n4,b,cc,in2);
  int compat=1; for(int x=0;x<m&&compat;x++) if(in[x]){ if(in2[x]) compat=0; for(int e=0;e<dg[x]&&compat;e++) if(in2[nbr[x][e]]) compat=0; }
  if(compat) return Ck;
  int c2[MX],t[MX]; memcpy(c2,c,sizeof(int)*m); for(int x=0;x<m;x++) if(in[x]) c2[x]=b+d-c2[x];
  chain(c2,n2,cc,b,t); int l1=t[n4];
  memcpy(c2,c,sizeof(int)*m); for(int x=0;x<m;x++) if(in2[x]) c2[x]=b+cc-c2[x];
  chain(c2,n3,d,b,t); int l4=t[n1];
  return (l1&&l4)?Cd:((l1||l4)?Cs:Ci); }
int main(int argc,char**argv){ char line[4000]; int verbose=argc>1?atoi(argv[1]):0;
  long long cases=0,classes=0,multi=0,vq=0,vD=0,vD2=0,vJ=0,vF=0,tq=0,tD=0,tD2=0,lockedcls=0; double wD=0,wD2=0;
  code=malloc(sizeof(uint64_t)*MAXC); kind=malloc(MAXC); h1=malloc(MAXC); h1s=malloc(MAXC); static unsigned char *ch1=NULL,*ch1s=NULL; ch1=calloc(MAXC,1); ch1s=calloc(MAXC,1); long long noH1=0,noH1s=0,noH1_nosmall=0,cls_with_small=0; par=malloc(sizeof(int)*MAXC);
  static long long (*cnt)[NK]=NULL; cnt=calloc(MAXC,sizeof(*cnt));
  while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
    memset(A_,0,sizeof A_); int v=0; deg[0]=0;
    for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a'; rot[v][deg[v]++]=w; A_[v][w]=A_[w][v]=1;} }
    for(int x=0;x<n;x++) if(deg[x]==5){
      int seen[MX]={0}; m=0; seen[x]=1; for(int i=0;i<5;i++){ordv[m++]=rot[x][i]; seen[rot[x][i]]=1;}
      while(m<n-1){int b2=-1,bs=-1; for(int y=0;y<n;y++) if(!seen[y]){int sc=0; for(int j=0;j<m;j++) sc+=A_[y][ordv[j]]; if(sc>bs){bs=sc;b2=y;}} ordv[m++]=b2; seen[b2]=1;}
      for(int i=0;i<m;i++){dg[i]=0; for(int j=0;j<m;j++) if(A_[ordv[i]][ordv[j]]) nbr[i][dg[i]++]=j;} int anysmall=0; for(int k=0;k<5;k++){ degT[k]=deg[ordv[k]]; if(degT[k]<=6) anysmall=1; }
      nc=0; for(int i=0;i<m;i++) col[i]=-1; rec(0,-1); if(nc>=MAXC){printf("too many colourings\n"); continue;}
      cases++; for(long long i=0;i<nc;i++) par[i]=i;
      int c[MX],c2[MX],vis[MX],st[MX];
      for(long long i=0;i<nc;i++){ uint64_t x2=code[i]; for(int k=m-1;k>=0;k--){ c[k]=x2&3; x2>>=2; }
        kind[i]=classify(c); { int f=0,fs=0; for(int k=0;k<5;k++){ int msk=0; for(int e=0;e<dg[k];e++) msk|=1<<c[nbr[k][e]]; if(__builtin_popcount(msk)==2){ f=1; if(degT[k]<=6) fs=1; } } h1[i]=f; h1s[i]=fs; }
        for(int t=1;t<=3;t++){ memset(vis,0,sizeof(int)*m);
          for(int s=0;s<m;s++) if(!vis[s]){ int sp=0; st[sp++]=s; vis[s]=1; memcpy(c2,c,sizeof(int)*m); c2[s]^=t;
            while(sp){ int u=st[--sp]; for(int e=0;e<dg[u];e++){ int w=nbr[u][e]; if(!vis[w]&&(c[w]==c[s]||c[w]==(c[s]^t))){ vis[w]=1; c2[w]^=t; st[sp++]=w; } } }
            int mp[4]={-1,-1,-1,-1},nx=0,c3[MX]; for(int k=0;k<m;k++){ if(mp[c2[k]]<0) mp[c2[k]]=nx++; c3[k]=mp[c2[k]]; }
            long long j=lookup(enc(c3)); if(j<0){printf("LOOKUP FAIL\n"); continue;}
            int a=find(i),b=find(j); if(a!=b) par[a]=b; } } }
      for(long long i=0;i<nc;i++){ int r=find(i); cnt[r][kind[i]]++; if(h1[i]) ch1[r]=1; if(h1s[i]) ch1s[r]=1; }
      int ncomp=0; for(long long i=0;i<nc;i++) if(par[i]==i) ncomp++;
      if(ncomp>1) multi++;
      for(long long i=0;i<nc;i++) if(par[i]==i){ long long *q=cnt[i]; classes++;
        long long good=q[G0]+q[G1]+q[G2], C=q[Ck]+q[Ci]+q[Cs]+q[Cd], bad=q[tA]+q[tB]+C;
        if(good==0) lockedcls++; if(!ch1[i]){ noH1++; if(verbose==7) printf("noH1 class: n=%d v=%c ncomp=%d size=%lld G0=%lld G1=%lld G2=%lld A=%lld B=%lld Ck=%lld Ci=%lld Cs=%lld Cd=%lld ringdeg=%d%d%d%d%d\n",n,'a'+x,ncomp,good+bad,q[G0],q[G1],q[G2],q[tA],q[tB],q[Ck],q[Ci],q[Cs],q[Cd],degT[0],degT[1],degT[2],degT[3],degT[4]); } if(anysmall){ cls_with_small++; if(!ch1s[i]) noH1s++; }
        if(bad>3*good) vq++; if(bad==3*good) tq++;
        if(2*q[Cd]>2*q[tA]+q[tB]){ vD++; if(verbose) printf("D FAILS n=%d v=%c classes=%d  G0=%lld G1=%lld G2=%lld A=%lld B=%lld Ck=%lld Ci=%lld Cs=%lld Cd=%lld  %s",n,'a'+x,ncomp,q[G0],q[G1],q[G2],q[tA],q[tB],q[Ck],q[Ci],q[Cs],q[Cd],line); }
        if(2*q[Cd]==2*q[tA]+q[tB]&&q[Cd]>0) tD++;
        if(2*q[Cd]>2*q[tA]+2*q[Ck]+q[G1]){ vD2++; if(verbose) printf("D2 FAILS n=%d v=%c classes=%d  G0=%lld G1=%lld G2=%lld A=%lld B=%lld Ck=%lld Ci=%lld Cs=%lld Cd=%lld  %s",n,'a'+x,ncomp,q[G0],q[G1],q[G2],q[tA],q[tB],q[Ck],q[Ci],q[Cs],q[Cd],line); }
        if(2*q[Cd]==2*q[tA]+2*q[Ck]+q[G1]&&q[Cd]>0) tD2++;
        if(2*C>3*q[tB]) vJ++; if(6*C>12*q[tA]+3*q[tB]+4*q[G1]) vF++;
        if(2*q[tA]+q[tB]>0){ double r=2.0*q[Cd]/(2*q[tA]+q[tB]); if(r>wD) wD=r; }
        if(2*q[tA]+2*q[Ck]+q[G1]>0){ double r=2.0*q[Cd]/(2*q[tA]+2*q[Ck]+q[G1]); if(r>wD2) wD2=r; }
        // consistency: 2A+B = 2G0+G1 per class
        if(2*q[tA]+q[tB]!=2*q[G0]+q[G1]) printf("IDENTITY FAILS n=%d v=%c\n",n,'a'+x);
      }
      if(verbose==2){ long long best=-1,bg=0,bb=0; for(long long i=0;i<nc;i++) if(par[i]==i){ long long *q=cnt[i]; long long good=q[G0]+q[G1]+q[G2], bad=q[tA]+q[tB]+q[Ck]+q[Ci]+q[Cs]+q[Cd]; if(good+bad>best){best=good+bad;bg=good;bb=bad;} }
        if(bb==3*bg) printf("CASE %d %s",x,line); }
      if(verbose==3){ int any=0; for(long long i=0;i<nc;i++) if(par[i]==i){ long long *q=cnt[i]; long long good=q[G0]+q[G1]+q[G2], bad=q[tA]+q[tB]+q[Ck]+q[Ci]+q[Cs]+q[Cd]; if(bad==3*good) any=1; } if(any) printf("CASE %d %s",x,line); }
      for(long long i=0;i<nc;i++){ memset(cnt[i],0,sizeof(cnt[i])); ch1[i]=0; ch1s[i]=0; }
    } }
  printf("H1: classes without a colouring that 2-colours the link of a ring vertex: %lld of %lld; restricted to ring vertices of degree<=6 (cases having one): %lld of %lld\n",noH1,classes,noH1s,cls_with_small); printf("cases=%lld classes=%lld multi-class cases=%lld locked classes=%lld | per class: quarter fails=%lld (tight %lld), D fails=%lld (tight %lld, worst %.3f), D2 fails=%lld (tight %lld, worst %.3f), J fails=%lld, F fails=%lld\n",
    cases,classes,multi,lockedcls,vq,tq,vD,tD,wD,vD2,tD2,wD2,vJ,vF); return 0; }
