// Stepwise test of the general-degree law.  Ring n_0..n_{d-1} of a vertex v of degree d, colourings of T - v.
// E_k(s) = number of colourings in which the k consecutive ring vertices n_s..n_{s+k-1} use at most 3 colours (E_3 = all, E_d = good).
// Question: is E_{k+1}(s) >= E_k(s)/2 for every start s and every k = 3..d-1 ?
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 40
static int n,deg[MX],rot[MX][MX],A_[MX][MX],m,ordv[MX],nbr[MX][MX],dg[MX],col[MX],d; static long long E[MX][MX];
static void rec(int i,int mx){ if(i==m){ for(int s=0;s<d;s++){ int msk=0; for(int k=1;k<=d;k++){ msk|=1<<col[(s+k-1)%d]; if(msk==15) break; E[s][k]++; } } return; }
  int used=0; for(int k=0;k<dg[i];k++){int j=nbr[i][k]; if(j<i) used|=1<<col[j];}
  int lim=mx+1; if(lim>3) lim=3; for(int c=0;c<=lim;c++) if(!((used>>c)&1)){ col[i]=c; rec(i+1,c>mx?c:mx);} col[i]=-1; }
int main(int argc,char**argv){ static char line[4000]; int dmax=argc>1?atoi(argv[1]):8;
  long long cases[MX]={0},viol[MX]={0}; double worst[MX]; for(int i=0;i<MX;i++) worst[i]=1e9;
  while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
    memset(A_,0,sizeof A_); int v=0; deg[0]=0;
    for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a'; rot[v][deg[v]++]=w; A_[v][w]=A_[w][v]=1;} }
    for(int x=0;x<n;x++) if(deg[x]>=5&&deg[x]<=dmax){ d=deg[x];
      int sn[MX]={0}; m=0; sn[x]=1; for(int i=0;i<d;i++){ordv[m++]=rot[x][i]; sn[rot[x][i]]=1;}
      while(m<n-1){int b2=-1,bs=-1; for(int y=0;y<n;y++) if(!sn[y]){int sc=0; for(int j=0;j<m;j++) sc+=A_[y][ordv[j]]; if(sc>bs){bs=sc;b2=y;}} ordv[m++]=b2; sn[b2]=1;}
      for(int i=0;i<m;i++){dg[i]=0; for(int j=0;j<m;j++) if(A_[ordv[i]][ordv[j]]) nbr[i][dg[i]++]=j;}
      memset(E,0,sizeof E); for(int i=0;i<m;i++) col[i]=-1; rec(0,-1);
      cases[d]++; int bad=0;
      for(int s=0;s<d;s++) for(int k=3;k<d;k++){ if(2*E[s][k+1]<E[s][k]) bad=1; if(E[s][k]>0){ double r=2.0*E[s][k+1]/E[s][k]; if(r<worst[d]) worst[d]=r; } }
      if(bad){ viol[d]++; if(viol[d]<=2) printf("stepwise violation d=%d v=%d %s",d,x,line); } } }
  for(int dd=5;dd<=dmax;dd++) if(cases[dd]) printf("degree %d: cases %lld  with a stepwise violation %lld  smallest 2*E_{k+1}/E_k = %.4f\n",dd,cases[dd],viol[dd],worst[dd]);
  return 0; }
