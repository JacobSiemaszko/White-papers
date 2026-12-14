// Refined Kempe statistics (A,B,C,G0,G1,G2) at degree-5 vertices; reads plantri -a output.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 32
int n,A_[MX][MX],rot[MX][MX],deg[MX],m,nbr[MX][MX],dg[MX],ordv[MX],col[MX];
long long cA,cB,cC,g0,g1,g2;
static int joined(int a,int b,int c1,int c2){ // is a connected to b through vertices coloured c1/c2 (a has c1 or c2)
  int seen[MX]={0},st[MX],sp=0; st[sp++]=a; seen[a]=1;
  while(sp){int x=st[--sp]; if(x==b)return 1; for(int e=0;e<dg[x];e++){int y=nbr[x][e]; if(!seen[y]&&(col[y]==c1||col[y]==c2)){seen[y]=1;st[sp++]=y;}}}
  return 0;}
static void leaf(void){
  int msk=0; for(int j=0;j<5;j++)msk|=1<<col[j];
  if(msk==15){ int j; for(j=0;j<5;j++) if(col[(j+4)%5]==col[(j+1)%5]) break;
    int n0=j,n2=(j+2)%5,n3=(j+3)%5;
    int x1=joined(n0,n2,col[n0],col[n2]), x2=joined(n0,n3,col[n0],col[n3]);
    if(x1&&x2)cC++; else if(x1||x2)cB++; else cA++;
  } else { int u; for(u=0;u<5;u++){int cnt=0;for(int t=0;t<5;t++)if(col[t]==col[u])cnt++; if(cnt==1)break;}
    int d=0; while(msk>>d&1)d++;
    int n1=(u+1)%5,n2=(u+2)%5,n3=(u+3)%5,n4=(u+4)%5;
    int p1=joined(n1,n3,col[n1],d), p2=joined(n2,n4,col[n2],d);
    if(p1&&p2)g2++; else if(p1||p2)g1++; else g0++;
  }}
static void rec(int i,int mx){ if(i==m){leaf();return;}
 int used=0;for(int t=0;t<dg[i];t++){int y=nbr[i][t];if(y<i)used|=1<<col[y];}
 int top=mx+1>3?3:mx+1;for(int c=0;c<=top;c++)if(!(used>>c&1)){col[i]=c;rec(i+1,c>mx?c:mx);} col[i]=-1; }
int main(int argc,char**argv){ char line[4000]; long long cases=0; long long viol[10]={0},tight[10]={0};
 FILE*dump=argc>1?fopen(argv[1],"w"):NULL; double minEm=10; long long shown=0;
 while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
  memset(A_,0,sizeof A_);int v=0;deg[0]=0;
  for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a';rot[v][deg[v]++]=w;A_[v][w]=A_[w][v]=1;} }
  for(int x=0;x<n;x++) if(deg[x]==5){
    int seen[MX]={0};m=0;seen[x]=1;for(int i=0;i<5;i++){ordv[m++]=rot[x][i];seen[rot[x][i]]=1;}
    while(m<n-1){int best=-1,bs=-1;for(int y=0;y<n;y++)if(!seen[y]){int sc=0;for(int j=0;j<m;j++)sc+=A_[y][ordv[j]];if(sc>bs){bs=sc;best=y;}}ordv[m++]=best;seen[best]=1;}
    for(int i=0;i<m;i++){dg[i]=0;for(int j=0;j<m;j++)if(A_[ordv[i]][ordv[j]])nbr[i][dg[i]++]=j;}
    cA=cB=cC=g0=g1=g2=0; for(int i=0;i<m;i++)col[i]=-1; rec(0,-1); cases++;
    if(2*cA+cB!=2*g0+g1){printf("IDENTITY FAIL %s",line);}
    long long e[10];
    e[0]=4*cA+cB-2*cC;            // K: 2C <= 4A+B
    e[1]=3*cB-2*cC;               // 2C <= 3B
    e[2]=cB+2*g0-2*cC;            // 2C <= B+2G0
    e[3]=cB+4*cA+g2-2*g1-2*cC;    // 2C <= B+4A+G2-2G1
    e[4]=4*cA+cB+3*g1+6*g2-2*cC;  // quarter law
    e[5]=cA+cB-cC;                // C <= A+B
    e[6]=3*(g0+g1+g2)-(cA+cB+cC); // quarter law direct
    e[7]=g0-cC;
    e[8]=12*cA+3*cB-6*cC+4*g1;   // F
    e[9]=5*cB-2*cC;
    for(int t=0;t<10;t++){ if(e[t]<0){viol[t]++; if(t==8)printf("F VIOLATION A=%lld B=%lld C=%lld G0=%lld G1=%lld G2=%lld v=%c %s",cA,cB,cC,g0,g1,g2,'a'+x,line); if(t==0&&shown<6){shown++;printf("K VIOLATION A=%lld B=%lld C=%lld G0=%lld G1=%lld G2=%lld v=%c %s",cA,cB,cC,g0,g1,g2,'a'+x,line);} } if(e[t]==0)tight[t]++; }
    if(dump)fprintf(dump,"%lld %lld %lld %lld %lld %lld\n",cA,cB,cC,g0,g1,g2);
  } }
 printf("cases=%lld\n",cases);
 const char*nm[10]={"K: 2C<=4A+B","2C<=3B","2C<=B+2G0","2C<=B+4A+G2-2G1","quarter(refined)","C<=A+B","quarter(direct)","C<=G0","F: 6C<=12A+3B+4G1","2C<=5B"};
 for(int t=0;t<10;t++)printf("%-22s violations=%lld tight=%lld\n",nm[t],viol[t],tight[t]);
 return 0;}
