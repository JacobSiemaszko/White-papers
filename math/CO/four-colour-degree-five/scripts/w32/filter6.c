// Reads plantri ASCII triangulations (minimum degree 5 expected) and prints those that are internally 6-connected:
// no separating triangle, no separating 4-cycle, and every separating 5-cycle has exactly one vertex on one of its sides.
// With argument 1: prints instead those that are 5-connected but NOT internally 6-connected.  With argument 2: prints a count summary only.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 64
static int n,deg[MX],adj[MX][MX],A[MX][MX];
static int sides(const int*cyc,int len,int*small){ // returns number of components of G - cycle, *small = size of the smallest component
  int mark[MX]={0}; for(int i=0;i<len;i++) mark[cyc[i]]=1; int comps=0,mn=1000;
  for(int s=0;s<n;s++) if(!mark[s]){ int st[MX],sp=0,sz=0; st[sp++]=s; mark[s]=2; while(sp){ int u=st[--sp]; sz++; for(int e=0;e<deg[u];e++){ int w=adj[u][e]; if(!mark[w]){ mark[w]=2; st[sp++]=w; } } } comps++; if(sz<mn) mn=sz; }
  *small=mn; return comps; }
static int check(void){ // 0 = not 5-connected, 1 = 5-connected but has a separating 5-cycle with >= 2 vertices on both sides, 2 = internally 6-connected
  int cyc[5],sm; int res=2;
  for(int a=0;a<n;a++) for(int i=0;i<deg[a];i++){ int b=adj[a][i]; if(b<a) continue;
    for(int j=0;j<deg[b];j++){ int c=adj[b][j]; if(c<=a||c==a) continue;
      if(A[c][a]&&b<c){ cyc[0]=a;cyc[1]=b;cyc[2]=c; if(sides(cyc,3,&sm)>=2) return 0; }
      for(int k=0;k<deg[c];k++){ int d=adj[c][k]; if(d<=a||d==b) continue;
        if(A[d][a]&&b<d){ cyc[0]=a;cyc[1]=b;cyc[2]=c;cyc[3]=d; if(!A[a][c]||!A[b][d]||1){ if(sides(cyc,4,&sm)>=2) return 0; } }
        for(int l=0;l<deg[d];l++){ int e=adj[d][l]; if(e<=a||e==b||e==c) continue;
          if(A[e][a]&&b<e){ cyc[0]=a;cyc[1]=b;cyc[2]=c;cyc[3]=d;cyc[4]=e; if(sides(cyc,5,&sm)>=2&&sm>=2) res=1; } } } } }
  return res; }
int main(int argc,char**argv){ static char line[8000]; int mode=argc>1?atoi(argv[1]):0; long long cnt[3]={0,0,0};
  while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX) continue; while(*p==' ')p++;
    memset(A,0,sizeof A); int v=0; deg[0]=0;
    for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a'; adj[v][deg[v]++]=w; A[v][w]=1;} }
    int r=check(); cnt[r]++;
    if(mode==0&&r==2) fputs(line,stdout); if(mode==1&&r==1) fputs(line,stdout); }
  if(mode==2) printf("not 5-connected %lld, 5-connected with a non-trivial separating 5-cycle %lld, internally 6-connected %lld\n",cnt[0],cnt[1],cnt[2]);
  return 0; }
