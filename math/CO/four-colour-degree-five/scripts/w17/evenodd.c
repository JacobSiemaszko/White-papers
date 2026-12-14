// Even and odd 4-colourings of planar triangulations (Tutte/Fisk parity): parity = number of odd-degree vertices in a colour class
// (the same for all four classes). Reads plantri -a ; prints for each graph E, O (colourings up to permutation of colours).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 40
int n,adj[MX][MX],deg[MX],nb[MX][MX],col[MX],odd[MX]; long long E,O,bad;
static void rec(int i,int mx){ if(i==n){ int cnt[4]={0,0,0,0}; for(int u=0;u<n;u++) if(odd[u]) cnt[col[u]]++;
    int p=cnt[0]&1; if(((cnt[1]&1)!=p)||((cnt[2]&1)!=p)||((cnt[3]&1)!=p)) bad++; if(p)O++; else E++; return; }
  int used=0; for(int t=0;t<deg[i];t++){int y=nb[i][t]; if(y<i) used|=1<<col[y];}
  int top=mx+1>3?3:mx+1; for(int c=0;c<=top;c++) if(!(used>>c&1)){ col[i]=c; rec(i+1,c>mx?c:mx);} }
int main(int argc,char**argv){ char line[4000]; long long graphs=0,zero=0; long long hist[64]={0}; int verbose=argc>1;
  while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
    int v=0; deg[0]=0; for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else nb[v][deg[v]++]=*p-'a'; }
    for(int u=0;u<n;u++) odd[u]=deg[u]&1;
    E=O=0; rec(0,-1); graphs++;
    if(E==O){ zero++; if(zero<=5) printf("E=O=%lld: %s",E,line); }
    if(verbose) printf("E=%lld O=%lld diff=%lld %s",E,O,E-O,line);
  }
  printf("graphs=%lld with E=O: %lld  parity inconsistencies=%lld\n",graphs,zero,bad); return 0; }
