// For every deeply locked colouring c at a degree-5 vertex: types of the canonical variants obtained by flipping
// ALL interior clusters of one colour pair (= flipping the ring cluster of that pair, up to renaming colours).
// Reads plantri ascii (-a) from stdin.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 32
int n,A_[MX][MX],rot[MX][MX],deg[MX],m,nbr[MX][MX],dg[MX],ordv[MX],col[MX];
enum {tA,tB1,tB2,tCk,tCi,tCs,tCd,NT};
const char*tn[NT]={"A","B1","B2","Ck","Ci","Cs","Cd"};
long long hist[3][NT][NT][NT];   // split (rho,sigma,tau) x type(first) x type(second) x type(both)
long long deepTot,stuckRho,stuckAll,stuckAllRigid,rigidRho,cases,casesDeep;
long long cnt[NT]; long long img[2][NT][2][NT]; long long p1viol,p2viol; int showp1;
static int compo(int a,int c1,int c2,int*in){ int st[MX],sp=0,sz=0; memset(in,0,sizeof(int)*m); st[sp++]=a; in[a]=1;
  while(sp){int x=st[--sp]; sz++; for(int e=0;e<dg[x];e++){int y=nbr[x][e]; if(!in[y]&&(col[y]==c1||col[y]==c2)){in[y]=1;st[sp++]=y;}}}
  return sz;}
static int joined(int a,int b,int c1,int c2){int in[MX]; compo(a,c1,c2,in); return in[b];}
static int compatible(int*K1,int*K4){ for(int x=0;x<m;x++) if(K1[x]){ if(K4[x])return 0; for(int e=0;e<dg[x];e++) if(K4[nbr[x][e]]) return 0; } return 1; }
static int classify(int j){ // bad colouring, special j
  int n0=j,n1=(j+1)%5,n2=(j+2)%5,n3=(j+3)%5,n4=(j+4)%5; int a=col[n0],b=col[n1],c=col[n2],d=col[n3];
  int x1=joined(n0,n2,a,c), x2=joined(n0,n3,a,d);
  if(!x1&&!x2) return tA; if(x1&&!x2) return tB1; if(x2&&!x1) return tB2;
  int K1[MX],K4[MX]; compo(n1,b,d,K1); compo(n4,b,c,K4);
  if(compatible(K1,K4)) return tCk;
  for(int x=0;x<m;x++)if(K1[x])col[x]=b+d-col[x];
  int jump1=joined(n2,n4,c,b);
  for(int x=0;x<m;x++)if(K1[x])col[x]=b+d-col[x];
  for(int x=0;x<m;x++)if(K4[x])col[x]=b+c-col[x];
  int jump4=joined(n3,n1,d,b);
  for(int x=0;x<m;x++)if(K4[x])col[x]=b+c-col[x];
  return jump1&&jump4?tCd:(jump1||jump4?tCs:tCi); }
// flip all interior clusters of colours p,q ; returns number of interior clusters; mark[] gets flipped vertices
static int iota(int p,int q,int*mark){ int seen[MX]={0},in[MX],k=0; memset(mark,0,sizeof(int)*m);
  for(int x=0;x<m;x++) if(!seen[x]&&(col[x]==p||col[x]==q)){ compo(x,p,q,in); int ring=0; for(int y=0;y<m;y++) if(in[y]){seen[y]=1; if(y<5)ring=1;}
    if(!ring){k++; for(int y=0;y<m;y++) if(in[y]) mark[y]=1;} }
  for(int x=0;x<m;x++) if(mark[x]) col[x]=p+q-col[x];
  return k; }
static void undo(int p,int q,int*mark){ for(int x=0;x<m;x++) if(mark[x]) col[x]=p+q-col[x]; }
long long cd_case,toA_ab,toA_cd,toA_any,ca_case;
static void leaf(void){ int msk=0; for(int j=0;j<5;j++)msk|=1<<col[j]; if(msk!=15) return;
  int j; for(j=0;j<5;j++) if(col[(j+4)%5]==col[(j+1)%5]) break;
  int t=classify(j); cnt[t]++; if(t==tA) ca_case++;
  { int a=col[j],b=col[(j+1)%5],c=col[(j+2)%5],d=col[(j+3)%5]; int mk[MX];
    int k=iota(a,b,mk); int ti=classify(j); undo(a,b,mk); img[0][t][k>0][ti]++;
    if(t==tCd&&k>0&&ti>=tCk){ p1viol++; }
    int k2=iota(c,d,mk); int tj=classify(j); undo(c,d,mk); img[1][t][k2>0][tj]++;
    if(t==tCd&&k==0&&k2>0&&tj==tCd){ p2viol++; } }
  if(t!=tCd) return;
  deepTot++; cd_case++;
  int a=col[j],b=col[(j+1)%5],c=col[(j+2)%5],d=col[(j+3)%5];
  int P[3][2][2]={{{a,b},{c,d}},{{a,c},{b,d}},{{a,d},{b,c}}};
  int allCd=1,rigid=1,rhoCd=1;
  for(int s=0;s<3;s++){ int m1[MX],m2[MX];
    int k1=iota(P[s][0][0],P[s][0][1],m1); int t1=classify(j); undo(P[s][0][0],P[s][0][1],m1);
    int k2=iota(P[s][1][0],P[s][1][1],m2); int t2=classify(j);
    iota(P[s][0][0],P[s][0][1],m1); int t3=classify(j); undo(P[s][0][0],P[s][0][1],m1); undo(P[s][1][0],P[s][1][1],m2);
    hist[s][t1][t2][t3]++;
    if(k1+k2) rigid=0; if(s==0&&k1+k2==0) rigidRho++;
    if(t1!=tCd||t2!=tCd||t3!=tCd){ allCd=0; if(s==0) rhoCd=0; }
    if(s==0){ if(t1==tA) toA_ab++; if(t2==tA) toA_cd++; if(t1==tA||t2==tA||t3==tA) toA_any++; }
  }
  if(rhoCd) stuckRho++; if(allCd){ stuckAll++; if(rigid) stuckAllRigid++; } }
static void rec(int i,int mx){ if(i==m){leaf();return;} int used=0;for(int t=0;t<dg[i];t++){int y=nbr[i][t];if(y<i)used|=1<<col[y];}
 int top=mx+1>3?3:mx+1;for(int c=0;c<=top;c++)if(!(used>>c&1)){col[i]=c;rec(i+1,c>mx?c:mx);} col[i]=-1; }
int main(int argc,char**argv){ char line[4000]; long long shown=0;
 while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
  memset(A_,0,sizeof A_);int v=0;deg[0]=0;
  for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a';rot[v][deg[v]++]=w;A_[v][w]=A_[w][v]=1;} }
  for(int x=0;x<n;x++) if(deg[x]==5){
    int seen[MX]={0};m=0;seen[x]=1;for(int i=0;i<5;i++){ordv[m++]=rot[x][i];seen[rot[x][i]]=1;}
    while(m<n-1){int best2=-1,bs=-1;for(int y=0;y<n;y++)if(!seen[y]){int sc=0;for(int j=0;j<m;j++)sc+=A_[y][ordv[j]];if(sc>bs){bs=sc;best2=y;}}ordv[m++]=best2;seen[best2]=1;}
    for(int i=0;i<m;i++){dg[i]=0;for(int j=0;j<m;j++)if(A_[ordv[i]][ordv[j]])nbr[i][dg[i]++]=j;}
    for(int i=0;i<m;i++)col[i]=-1; cd_case=ca_case=0; long long s0=stuckAll; rec(0,-1); cases++; if(cd_case) casesDeep++;
    if(stuckAll>s0 && shown<6){shown++; printf("stuck (no canonical variant leaves Cd): %lld colourings, v=%c %s",stuckAll-s0,'a'+x,line);}
  } }
 printf("cases=%lld with deep=%lld ; bad by type:",cases,casesDeep); for(int t=0;t<NT;t++)printf(" %s=%lld",tn[t],cnt[t]); printf("\n");
 printf("deep=%lld  rho-rigid=%lld  stuck under rho variants=%lld  stuck under all 9 variants=%lld (of which triply rigid %lld)\n",deepTot,rigidRho,stuckRho,stuckAll,stuckAllRigid);
 printf("deep with iota_ab in A: %lld ; iota_cd in A: %lld ; some rho variant in A: %lld\n",toA_ab,toA_cd,toA_any);
 printf("P1 violations (deep, interior ab cluster, iota_ab still locked): %lld ; P2 violations (deep, no interior ab, interior cd, iota_cd still deep): %lld\n",p1viol,p2viol);
 for(int w=0;w<2;w++){ printf("images under iota_%s, rows: source type / has interior cluster ; columns A B1 B2 Ck Ci Cs Cd\n",w?"cd":"ab");
   for(int t=0;t<NT;t++)for(int k=0;k<2;k++){ long long tot=0; for(int u=0;u<NT;u++)tot+=img[w][t][k][u]; if(!tot)continue; printf("   %-2s %d :",tn[t],k); for(int u=0;u<NT;u++)printf(" %10lld",img[w][t][k][u]); printf("\n"); } }
 const char*sn[3]={"rho (ab | cd | both)","sigma (ac | bd | both)","tau (ad | bc | both)"};
 for(int s=0;s<3;s++){ printf("%s:\n",sn[s]); for(int a=0;a<NT;a++)for(int b=0;b<NT;b++)for(int c=0;c<NT;c++) if(hist[s][a][b][c]) printf("   %-2s %-2s %-2s : %lld\n",tn[a],tn[b],tn[c],hist[s][a][b][c]); }
 return 0;}
