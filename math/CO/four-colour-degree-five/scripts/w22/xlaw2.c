// xlaw: orbits of permutation groups acting on the 4-colourings of D = T - v (v of degree 5), counted up to colour permutation.
// Generators: the two particle moves (always), and a chosen subset of six involutions.  An involution is named by a split
//   X (the value carried by three of the five ring edges), Y (value of the particle at ring edge j+1 for a bad colouring, u for a good one),
//   Z (value of the other particle), and by "m" (the pair of that split that contains the marked colour) or "o" (the other pair);
//   it swaps ALL chains of that colour pair that do not meet the ring.   bits: Xm=1 Xo=2 Ym=4 Yo=8 Zm=16 Zo=32.
// For each mask in the list: number of orbits (classes), orbits with bad > 3 good, orbits without a good colouring, orbits with bad = 3 good.
// usage: plantri -m5 -a N | ./xlaw [verbose]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MX 32
#define MAXC 4000000
#define NM 6
// bit 64: omega = recolour the arc gamma of the (y,z) system that joins the two particles (XOR x on one side of gamma)
static const int MASK[NM]={0,3,64,65,66,67}; static const char*MN[NM]={"none","X","omega","omega+Xm","omega+Xo","omega+X"};
int n,A_[MX][MX],rot[MX][MX],deg[MX],m,nbr[MX][MX],dg[MX],ordv[MX],col[MX];
uint64_t *code; long long nc; int *par[NM]; int *cg,*cb; unsigned char *isg;
static uint64_t enc(const int*c){ uint64_t x=0; for(int i=0;i<m;i++) x=(x<<2)|c[i]; return x; }
static void rec(int i,int mx){ if(i==m){ if(nc<MAXC) code[nc]=enc(col); nc++; return; }
  int used=0; for(int t=0;t<dg[i];t++){int y=nbr[i][t]; if(y<i) used|=1<<col[y];}
  int top=mx+1>3?3:mx+1; for(int c=0;c<=top;c++) if(!(used>>c&1)){ col[i]=c; rec(i+1,c>mx?c:mx);} }
static int find(int*p,int x){ while(p[x]!=x){ p[x]=p[p[x]]; x=p[x]; } return x; }
static long long lookup(uint64_t x){ long long lo=0,hi=nc-1; while(lo<=hi){ long long mid=(lo+hi)/2; if(code[mid]==x) return mid; if(code[mid]<x) lo=mid+1; else hi=mid-1; } return -1; }
static long long clookup(const int*c2){ int mp[4]={-1,-1,-1,-1},nx=0,c3[MX]; for(int k=0;k<m;k++){ if(mp[c2[k]]<0) mp[c2[k]]=nx++; c3[k]=mp[c2[k]]; } return lookup(enc(c3)); }
static void chain(const int*c,int s,int p,int q,int*in){ int st[MX],sp=0; memset(in,0,sizeof(int)*m); st[sp++]=s; in[s]=1;
  while(sp){ int u=st[--sp]; for(int e=0;e<dg[u];e++){ int w=nbr[u][e]; if(!in[w]&&(c[w]==p||c[w]==q)){ in[w]=1; st[sp++]=w; } } } }
// particle move of the particle on ring edge (i,i+1)
static long long pmove(const int*c,int i,int x){ int a=i,b=(i+1)%5,s=c[a]^c[b],t=x^s; int K[MX],K2[MX],S[MX],st[MX],sp=0,c2[MX];
  chain(c,a,c[a],c[a]^t,K); chain(c,b,c[b],c[b]^t,K2);
  memset(S,0,sizeof(int)*m); S[b]=1; st[sp++]=b;
  while(sp){ int u=st[--sp]; for(int e=0;e<dg[u];e++){ int w=nbr[u][e]; if(S[w]) continue; if((K[u]&&K2[w])||(K2[u]&&K[w])) continue; S[w]=1; st[sp++]=w; } }
  if(S[a]) return -2;
  for(int k=0;k<m;k++) c2[k]=S[k]?(c[k]^t):c[k];
  return clookup(c2); }
static long long omega(const int*c,int a,int b,int x){ int K[MX],K2[MX],S[MX],st[MX],sp=0,c2[MX];
  chain(c,a,c[a],c[a]^x,K); chain(c,b,c[b],c[b]^x,K2);
  memset(S,0,sizeof(int)*m); S[a]=1; st[sp++]=a;
  while(sp){ int u=st[--sp]; for(int e=0;e<dg[u];e++){ int w=nbr[u][e]; if(S[w]) continue; if((K[u]&&K2[w])||(K2[u]&&K[w])) continue; S[w]=1; st[sp++]=w; } }
  if(S[b]) return -2;
  for(int k=0;k<m;k++) c2[k]=S[k]?(c[k]^x):c[k];
  return clookup(c2); }
static long long tauflip(const int*c,int p,int q){ int seen[MX]={0},in[MX],c2[MX],any=0; memcpy(c2,c,sizeof(int)*m);
  for(int x=0;x<m;x++) if(!seen[x]&&(c[x]==p||c[x]==q)){ chain(c,x,p,q,in); int ring=0; for(int y=0;y<m;y++) if(in[y]){ seen[y]=1; if(y<5) ring=1; }
    if(!ring){ any=1; for(int y=0;y<m;y++) if(in[y]) c2[y]=p+q-c[y]; } }
  if(!any) return -1; return clookup(c2); }
int main(int argc,char**argv){ static char line[4000]; int verbose=argc>1?atoi(argv[1]):0;
  long long cases=0,cls[NM]={0},viol[NM]={0},lock[NM]={0},tight[NM]={0},errs=0;
  code=malloc(sizeof(uint64_t)*MAXC); for(int k=0;k<NM;k++) par[k]=malloc(sizeof(int)*MAXC); cg=malloc(sizeof(int)*MAXC); cb=malloc(sizeof(int)*MAXC); isg=malloc(MAXC);
  while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
    memset(A_,0,sizeof A_); int v=0; deg[0]=0;
    for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a'; rot[v][deg[v]++]=w; A_[v][w]=A_[w][v]=1;} }
    for(int x=0;x<n;x++) if(deg[x]==5){
      int seen[MX]={0}; m=0; seen[x]=1; for(int i=0;i<5;i++){ordv[m++]=rot[x][i]; seen[rot[x][i]]=1;}
      while(m<n-1){int b2=-1,bs=-1; for(int y=0;y<n;y++) if(!seen[y]){int sc=0; for(int j=0;j<m;j++) sc+=A_[y][ordv[j]]; if(sc>bs){bs=sc;b2=y;}} ordv[m++]=b2; seen[b2]=1;}
      for(int i=0;i<m;i++){dg[i]=0; for(int j=0;j<m;j++) if(A_[ordv[i]][ordv[j]]) nbr[i][dg[i]++]=j;}
      nc=0; for(int i=0;i<m;i++) col[i]=-1; rec(0,-1); if(nc>=MAXC){printf("too many colourings\n"); continue;}
      cases++; for(int k=0;k<NM;k++) for(long long i=0;i<nc;i++) par[k][i]=i;
      int c[MX];
      for(long long i=0;i<nc;i++){ uint64_t x2=code[i]; for(int k=m-1;k>=0;k--){ c[k]=x2&3; x2>>=2; }
        int L[5],cnt[4]={0}; for(int k=0;k<5;k++){ L[k]=c[k]^c[(k+1)%5]; cnt[L[k]]++; }
        int xx=0; for(int vv=1;vv<4;vv++) if(cnt[vv]==3) xx=vv; if(!xx){ errs++; continue; }
        int msk=0; for(int k=0;k<5;k++) msk|=1<<c[k];
        int la,lb,mu,y,z,ra,rb;
        if(msk!=15){ int u=-1; for(int k=0;k<5;k++){ int q=0; for(int l=0;l<5;l++) if(c[l]==c[k]) q++; if(q==1) u=k; }
          mu=0; while(msk>>mu&1) mu++; la=u; lb=(u+4)%5; isg[i]=1; ra=u; rb=(u+1)%5; }
        else { int j; for(j=0;j<5;j++) if(c[(j+4)%5]==c[(j+1)%5]) break; mu=c[j]; la=(j+1)%5; lb=(j+3)%5; isg[i]=0; ra=j; rb=(j+2)%5; }
        y=L[la]; z=L[lb]; if(y==xx||z==xx||y==z){ errs++; continue; }
        long long nb[2]; nb[0]=pmove(c,la,xx); nb[1]=pmove(c,lb,xx);
        for(int e=0;e<2;e++){ if(nb[e]<0){ errs++; continue; } for(int k=0;k<NM;k++){ int a=find(par[k],i),b=find(par[k],nb[e]); if(a!=b) par[k][a]=b; } }
        { int use=0; for(int k=0;k<NM;k++) if(MASK[k]&64) use=1;
          if(use){ long long t=omega(c,ra,rb,xx); if(t<0) errs++; else for(int k=0;k<NM;k++) if(MASK[k]&64){ int a=find(par[k],i),b=find(par[k],t); if(a!=b) par[k][a]=b; } } }
        int sv[3]={xx,y,z};
        for(int s2=0;s2<3;s2++) for(int o=0;o<2;o++){ int bit=1<<(2*s2+o); int use=0; for(int k=0;k<NM;k++) if(MASK[k]&bit) use=1; if(!use) continue;
          int pp=mu,qq=mu^sv[s2]; if(o){ int r[2],nr=0; for(int cc=0;cc<4;cc++) if(cc!=pp&&cc!=qq) r[nr++]=cc; pp=r[0]; qq=r[1]; }
          long long t=tauflip(c,pp,qq); if(t<0) continue;
          for(int k=0;k<NM;k++) if(MASK[k]&bit){ int a=find(par[k],i),b=find(par[k],t); if(a!=b) par[k][a]=b; } }
      }
      for(int k=0;k<NM;k++){ for(long long i=0;i<nc;i++){ cg[i]=0; cb[i]=0; }
        for(long long i=0;i<nc;i++){ int r=find(par[k],i); if(isg[i]) cg[r]++; else cb[r]++; }
        for(long long i=0;i<nc;i++) if(par[k][i]==i){ cls[k]++; if(cb[i]>3*cg[i]){ viol[k]++; if(verbose&&k==1) printf("X-VIOLATION v=%d good=%d bad=%d %s",x,cg[i],cb[i],line); }
          if(cg[i]==0) lock[k]++; if(cb[i]==3*cg[i]) tight[k]++; } }
    } }
  printf("cases=%lld errors=%lld\n",cases,errs);
  for(int k=0;k<NM;k++) printf("  %-8s orbits=%lld  violating=%lld  without good=%lld  tight=%lld\n",MN[k],cls[k],viol[k],lock[k],tight[k]);
  return 0; }
