// klock2: as klock.c, and also the quarter law per Kempe class (bad <= 3*good in every class).
// Vertex version of Kempe locking: D = T - v (v of degree 5). Kempe graph on the 4-colourings of D (up to permutation): swap any one
// Kempe chain of D. Reports every Kempe class that contains no good colouring (ring with 3 colours) = "locked class".
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MX 32
#define MAXC 4000000
int n,A_[MX][MX],rot[MX][MX],deg[MX],m,nbr[MX][MX],dg[MX],ordv[MX],col[MX];
uint64_t *code; unsigned char *isgood; int *par; long long nc; unsigned char *kind; unsigned char *iot;
static uint64_t enc(const int*c){ uint64_t x=0; for(int i=0;i<m;i++) x=(x<<2)|c[i]; return x; }
static void rec(int i,int mx){ if(i==m){ if(nc<MAXC){ code[nc]=enc(col); int msk=0; for(int j=0;j<5;j++)msk|=1<<col[j]; isgood[nc]=(msk!=15); } nc++; return; }
  int used=0; for(int t=0;t<dg[i];t++){int y=nbr[i][t]; if(y<i) used|=1<<col[y];}
  int top=mx+1>3?3:mx+1; for(int c=0;c<=top;c++) if(!(used>>c&1)){ col[i]=c; rec(i+1,c>mx?c:mx);} }
static int find(int x){ while(par[x]!=x){ par[x]=par[par[x]]; x=par[x]; } return x; }
static long long lookup(uint64_t x){ long long lo=0,hi=nc-1; while(lo<=hi){ long long mid=(lo+hi)/2; if(code[mid]==x) return mid; if(code[mid]<x) lo=mid+1; else hi=mid-1; } return -1; }
int main(int argc,char**argv){ char line[4000]; long long cases=0,locked=0,multi=0,viol=0,violcases=0,tightcl=0,classes=0; double worst=0; int verbose=argc>1?atoi(argv[1]):1;
  code=malloc(sizeof(uint64_t)*MAXC); isgood=malloc(MAXC); par=malloc(sizeof(int)*MAXC); kind=malloc(MAXC); iot=malloc(MAXC); int mode=argc>2?atoi(argv[2]):0;
  while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
    memset(A_,0,sizeof A_); int v=0; deg[0]=0;
    for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a'; rot[v][deg[v]++]=w; A_[v][w]=A_[w][v]=1;} }
    for(int x=0;x<n;x++) if(deg[x]==5){
      int seen[MX]={0}; m=0; seen[x]=1; for(int i=0;i<5;i++){ordv[m++]=rot[x][i]; seen[rot[x][i]]=1;}
      while(m<n-1){int b2=-1,bs=-1; for(int y=0;y<n;y++) if(!seen[y]){int sc=0; for(int j=0;j<m;j++) sc+=A_[y][ordv[j]]; if(sc>bs){bs=sc;b2=y;}} ordv[m++]=b2; seen[b2]=1;}
      for(int i=0;i<m;i++){dg[i]=0; for(int j=0;j<m;j++) if(A_[ordv[i]][ordv[j]]) nbr[i][dg[i]++]=j;}
      nc=0; for(int i=0;i<m;i++) col[i]=-1; rec(0,-1); if(nc>=MAXC){printf("too many colourings\n"); continue;}
      cases++; for(long long i=0;i<nc;i++) par[i]=i;
      int c[MX],c2[MX],vis[MX],st[MX];
      for(long long i=0;i<nc;i++){ uint64_t x2=code[i]; for(int k=m-1;k>=0;k--){ c[k]=x2&3; x2>>=2; }
        { // classify colouring i
          int cnt[4]={0,0,0,0}; for(int k=0;k<5;k++) cnt[c[k]]++;
          int kd=0; int nint=0;
          // interior chains over the six pairs
          for(int p=0;p<4;p++) for(int q=p+1;q<4;q++){ int v2[MX]; memset(v2,0,sizeof(int)*m);
            for(int s=0;s<m;s++) if(!v2[s]&&(c[s]==p||c[s]==q)){ int sp=0,touch=0; st[sp++]=s; v2[s]=1; while(sp){ int u=st[--sp]; if(u<5) touch=1; for(int e=0;e<dg[u];e++){ int w=nbr[u][e]; if(!v2[w]&&(c[w]==p||c[w]==q)){ v2[w]=1; st[sp++]=w; } } } if(!touch) nint++; } }
          if(!isgood[i]){ int pp=-1,qq=-1; for(int a2=0;a2<5;a2++) for(int b2=a2+1;b2<5;b2++) if(c[a2]==c[b2]){pp=a2;qq=b2;}
            int j=((qq-pp)%5==3)?(pp+4)%5:(qq+4)%5; int n2=(j+2)%5,n3=(j+3)%5; int f=0;
            for(int which=0;which<2;which++){ int tgt=which?n3:n2; int ca=c[j],cb=c[tgt]; int v2[MX]; memset(v2,0,sizeof(int)*m); int sp=0; st[sp++]=j; v2[j]=1; int hit=0;
              while(sp){ int u=st[--sp]; if(u==tgt) hit=1; for(int e=0;e<dg[u];e++){ int w=nbr[u][e]; if(!v2[w]&&(c[w]==ca||c[w]==cb)){ v2[w]=1; st[sp++]=w; } } } if(!hit) f++; }
            kd=3-f; }
          kind[i]=kd; iot[i]=nint>255?255:nint; }
        for(int t=1;t<=3;t++){ memset(vis,0,sizeof(int)*m);
          for(int s=0;s<m;s++) if(!vis[s]){ int sp=0; st[sp++]=s; vis[s]=1; memcpy(c2,c,sizeof(int)*m); c2[s]^=t;
            while(sp){ int u=st[--sp]; for(int e=0;e<dg[u];e++){ int w=nbr[u][e]; if(!vis[w]&&(c[w]==c[s]||c[w]==(c[s]^t))){ vis[w]=1; c2[w]^=t; st[sp++]=w; } } }
            int mp[4]={-1,-1,-1,-1},nx=0,c3[MX]; for(int k=0;k<m;k++){ if(mp[c2[k]]<0) mp[c2[k]]=nx++; c3[k]=mp[c2[k]]; }
            long long j=lookup(enc(c3)); if(j<0){printf("LOOKUP FAIL\n"); continue;}
            int a=find(i),b=find(j); if(a!=b) par[a]=b; } } }
      // components
      static int *cntg=NULL,*cnta=NULL; if(!cntg){cntg=calloc(MAXC,sizeof(int)); cnta=calloc(MAXC,sizeof(int));}
      for(long long i=0;i<nc;i++){ int r=find(i); cnta[r]++; cntg[r]+=isgood[i]; }
      int ncomp=0,nlock=0; long long locksz=0,tg=0; for(long long i=0;i<nc;i++){ tg+=isgood[i]; if(par[i]==i){ ncomp++; if(cntg[i]==0){ nlock++; locksz+=cnta[i]; } } }
      if(ncomp>1) multi++;
      if(mode==4&&ncomp>1){ printf("CASE %d %s",x,line); }
      if(mode&&mode!=4){ static long long *cg=NULL,*cA,*cB,*cC,*cr,*ci; if(!cg){ cg=calloc(MAXC,8); cA=calloc(MAXC,8); cB=calloc(MAXC,8); cC=calloc(MAXC,8); cr=calloc(MAXC,8); ci=calloc(MAXC,8);} 
        for(long long i=0;i<nc;i++){ int r=find(i); if(kind[i]==0)cg[r]++; else if(kind[i]==1)cA[r]++; else if(kind[i]==2)cB[r]++; else cC[r]++; if(iot[i]==0)cr[r]++; ci[r]+=iot[i]; }
        for(long long i=0;i<nc;i++) if(par[i]==i){ long long g=cg[i],b=cA[i]+cB[i]+cC[i]; int tight=(b==3*g); int small=(ncomp>1);
          if((mode==1&&small)||(mode==2&&tight)||(mode==3)) printf("CLASS n=%d v=%c ncls=%d size=%lld good=%lld A=%lld B=%lld C=%lld rigid=%lld sumiota=%lld %s%s\n",n,'a'+x,ncomp,g+b,g,cA[i],cB[i],cC[i],cr[i],ci[i],tight?"TIGHT ":"",(cr[i]==g+b)?"ALLRIGID":""); }
        for(long long i=0;i<nc;i++){ cg[i]=cA[i]=cB[i]=cC[i]=cr[i]=ci[i]=0; } }
      { int vc=0; for(long long i=0;i<nc;i++) if(par[i]==i){ classes++; long long g=cntg[i],b=cnta[i]-cntg[i]; if(g>0){ if(b>3*g){ viol++; vc=1; if(verbose) printf("CLASS VIOLATION n=%d v=%c good=%lld bad=%lld of classes=%d  %s",n,'a'+x,g,b,ncomp,line); } if(b==3*g) tightcl++; double r=(double)b/g; if(r>worst) worst=r; } } violcases+=vc; }
      if(nlock){ locked++; if(verbose) printf("LOCKED n=%d v=%c classes=%d locked classes=%d (colourings %lld of %lld, good %lld) degs:",n,'a'+x,ncomp,nlock,locksz,nc,tg);
        if(verbose){ for(int i=0;i<5;i++) printf(" %d",deg[rot[x][i]]); printf("  %s",line); } }
      for(long long i=0;i<nc;i++){ cnta[i]=0; cntg[i]=0; }
    } }
  printf("cases=%lld with more than one Kempe class=%lld with a locked class=%lld | classes=%lld, classes with bad>3*good=%lld (in %lld cases), tight classes=%lld, worst bad/good=%.4f\n",cases,multi,locked,classes,viol,violcases,tightcl,worst); return 0; }
