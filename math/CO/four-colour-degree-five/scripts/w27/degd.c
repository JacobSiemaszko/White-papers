// General-degree test: T planar triangulation, v a vertex of degree d.  Among the 4-colourings of T - v (up to colour permutation), those whose ring
// uses at most 3 colours extend to v.  Conjecture(d): good >= 2^(3-d) * all, i.e. all <= 2^(d-3) * good.  Reads plantri ascii (-a) from stdin.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 40
static int n,deg[MX],rot[MX][MX],A_[MX][MX],m,ordv[MX],nbr[MX][MX],dg[MX],col[MX],ringsz; static long long good,all;
static void rec(int i,int mx){ if(i==m){ int msk=0; for(int k=0;k<ringsz;k++) msk|=1<<col[k]; all++; if(msk!=15) good++; return; }
  int used=0; for(int k=0;k<dg[i];k++){int j=nbr[i][k]; if(j<i) used|=1<<col[j];}
  int lim=mx+1; if(lim>3) lim=3; for(int c=0;c<=lim;c++) if(!((used>>c)&1)){ col[i]=c; rec(i+1,c>mx?c:mx);} col[i]=-1; }
int main(int argc,char**argv){ static char line[4000]; int dmax=argc>1?atoi(argv[1]):8;
  long long cases[MX]={0},viol[MX]={0},tight[MX]={0}; double worst[MX]; for(int i=0;i<MX;i++) worst[i]=1e9;
  while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
    memset(A_,0,sizeof A_); int v=0; deg[0]=0;
    for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a'; rot[v][deg[v]++]=w; A_[v][w]=A_[w][v]=1;} }
    for(int x=0;x<n;x++) if(deg[x]>=3&&deg[x]<=dmax){ int d=deg[x];
      int sn[MX]={0}; m=0; sn[x]=1; for(int i=0;i<d;i++){ordv[m++]=rot[x][i]; sn[rot[x][i]]=1;} ringsz=d;
      while(m<n-1){int b2=-1,bs=-1; for(int y=0;y<n;y++) if(!sn[y]){int sc=0; for(int j=0;j<m;j++) sc+=A_[y][ordv[j]]; if(sc>bs){bs=sc;b2=y;}} ordv[m++]=b2; sn[b2]=1;}
      for(int i=0;i<m;i++){dg[i]=0; for(int j=0;j<m;j++) if(A_[ordv[i]][ordv[j]]) nbr[i][dg[i]++]=j;}
      good=all=0; for(int i=0;i<m;i++) col[i]=-1; rec(0,-1);
      cases[d]++; long long f=1LL<<(d-3); if(all>f*good){ viol[d]++; if(viol[d]<=3) printf("VIOLATION d=%d good=%lld all=%lld  v=%d %s",d,good,all,x,line); }
      if(all==f*good) tight[d]++; if(all>0){ double r=(double)good/all*f; if(r<worst[d]) worst[d]=r; } } }
  for(int d=3;d<=dmax;d++) if(cases[d]) printf("degree %d: cases %lld  violations %lld  equality %lld  smallest good*2^(d-3)/all = %.4f\n",d,cases[d],viol[d],tight[d],worst[d]);
  return 0; }
