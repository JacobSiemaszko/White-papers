// Fine structure of locked colourings at degree-5 vertices; reads plantri -a output.
// Classes: A,B1,B2,C ; C split into repairable Ck / error Ce ; C by number of jumps (iso, single, double);
// f = #CC links, z = #zero chains (B1 -> B2 directly); G0 split compatible / incompatible; G1, G2.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 32
int n,A_[MX][MX],rot[MX][MX],deg[MX],m,nbr[MX][MX],dg[MX],ordv[MX],col[MX];
long long cA,cB1,cB2,cCk,cCe,cIsoE,cSingle,cDouble,f1,f4,zz,g0c,g0i,g1,g2;
static int compo(int a,int c1,int c2,int*in){ // marks component of a in colours c1/c2; returns size
  int st[MX],sp=0,sz=0; memset(in,0,sizeof(int)*m); st[sp++]=a; in[a]=1;
  while(sp){int x=st[--sp]; sz++; for(int e=0;e<dg[x];e++){int y=nbr[x][e]; if(!in[y]&&(col[y]==c1||col[y]==c2)){in[y]=1;st[sp++]=y;}}}
  return sz;}
static int joined(int a,int b,int c1,int c2){int in[MX]; compo(a,c1,c2,in); return in[b];}
static int compatible(int*K1,int*K4){ for(int x=0;x<m;x++) if(K1[x]){ if(K4[x])return 0; for(int e=0;e<dg[x];e++) if(K4[nbr[x][e]]) return 0; } return 1; }
static void leaf(void){ int msk=0; for(int j=0;j<5;j++)msk|=1<<col[j];
  if(msk==15){ int j; for(j=0;j<5;j++) if(col[(j+4)%5]==col[(j+1)%5]) break;
    int n0=j,n1=(j+1)%5,n2=(j+2)%5,n3=(j+3)%5,n4=(j+4)%5; int a=col[n0],b=col[n1],c=col[n2],d=col[n3];
    int x1=joined(n0,n2,a,c), x2=joined(n0,n3,a,d);
    if(!x1&&!x2){cA++;return;}
    int K1[MX],K4[MX];
    if(x1&&!x2){ cB1++; // zero chain? flip K1 (b<->d on comp of n1) and test chain n2 ~ n4 in colours c,b
      compo(n1,b,d,K1); for(int x=0;x<m;x++)if(K1[x])col[x]=b+d-col[x];
      int j1=joined(n2,n4,c,b); for(int x=0;x<m;x++)if(K1[x])col[x]=b+d-col[x];
      if(!j1)zz++; return; }
    if(x2&&!x1){ cB2++; return; }
    // C type
    compo(n1,b,d,K1); compo(n4,b,c,K4);
    int rep=compatible(K1,K4);
    for(int x=0;x<m;x++)if(K1[x])col[x]=b+d-col[x];
    int jump1=joined(n2,n4,c,b);            // after T1: special n2 ; locked iff n2 ~ n4 via c,b
    for(int x=0;x<m;x++)if(K1[x])col[x]=b+d-col[x];
    for(int x=0;x<m;x++)if(K4[x])col[x]=b+c-col[x];
    int jump4=joined(n3,n1,d,b);            // after T4: special n3 ; locked iff n3 ~ n1 via d,b
    for(int x=0;x<m;x++)if(K4[x])col[x]=b+c-col[x];
    f1+=jump1; f4+=jump4;
    if(rep){cCk++; if(jump1||jump4)printf("REPAIRABLE BUT JUMPS?!\n");}
    else { cCe++; if(jump1&&jump4)cDouble++; else if(jump1||jump4)cSingle++; else cIsoE++; }
  } else { int u; for(u=0;u<5;u++){int cnt=0;for(int t=0;t<5;t++)if(col[t]==col[u])cnt++; if(cnt==1)break;}
    int bb=0; while(msk>>bb&1)bb++; int n1=(u+1)%5,n2=(u+2)%5,n3=(u+3)%5,n4=(u+4)%5;
    int K1[MX],K4[MX]; compo(n1,col[n1],bb,K1); compo(n4,col[n4],bb,K4);
    int p1=K1[n3], p2=K4[n2];
    if(p1&&p2)g2++; else if(p1||p2)g1++; else { if(compatible(K1,K4))g0c++; else g0i++; } }}
static void rec(int i,int mx){ if(i==m){leaf();return;} int used=0;for(int t=0;t<dg[i];t++){int y=nbr[i][t];if(y<i)used|=1<<col[y];}
 int top=mx+1>3?3:mx+1;for(int c=0;c<=top;c++)if(!(used>>c&1)){col[i]=c;rec(i+1,c>mx?c:mx);} col[i]=-1; }
int main(int argc,char**argv){ char line[4000]; long long cases=0,vio[10]={0},tig[10]={0}; FILE*dump=argc>1?fopen(argv[1],"w"):NULL; long long shown=0;
 while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
  memset(A_,0,sizeof A_);int v=0;deg[0]=0;
  for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a';rot[v][deg[v]++]=w;A_[v][w]=A_[w][v]=1;} }
  for(int x=0;x<n;x++) if(deg[x]==5){
    int seen[MX]={0};m=0;seen[x]=1;for(int i=0;i<5;i++){ordv[m++]=rot[x][i];seen[rot[x][i]]=1;}
    while(m<n-1){int best2=-1,bs=-1;for(int y=0;y<n;y++)if(!seen[y]){int sc=0;for(int j=0;j<m;j++)sc+=A_[y][ordv[j]];if(sc>bs){bs=sc;best2=y;}}ordv[m++]=best2;seen[best2]=1;}
    for(int i=0;i<m;i++){dg[i]=0;for(int j=0;j<m;j++)if(A_[ordv[i]][ordv[j]])nbr[i][dg[i]++]=j;}
    cA=cB1=cB2=cCk=cCe=cIsoE=cSingle=cDouble=f1=f4=zz=g0c=g0i=g1=g2=0; for(int i=0;i<m;i++)col[i]=-1; rec(0,-1); cases++;
    long long C=cCk+cCe,B=cB1+cB2,G0=g0c+g0i,f=f1; long long e[10];
    e[0]=(cB1==cB2)&&(f1==f4)&&(cCk==g0c)&&(2*cA+B==2*G0+g1) ? 0 : -1;       // identities
    e[1]=2*g0i+g1-(2*cIsoE+cSingle);                                          // (star)
    e[2]=2*cA+3*g1+6*g2-2*f;                                                  // (L)  f <= A + 1.5 G1 + 3 G2
    e[3]=3*(G0+g1+g2)-(cA+B+C);                                               // quarter
    e[4]=cA+g0i+2*g1+3*g2-cCe;                                                // quarter in Ce form (must equal e[3] sign)
    e[5]=2*cA+g1-2*f;                                                         // f <= A + G1/2
    e[6]=cA+g1+g2-f;                                                          // f <= A + G1 + G2
    e[7]=3*B-2*C;                                                             // J
    e[8]=2*cA+B-2*cDouble;                                                  // D: Cdouble <= A + B/2
    e[9]=2*cA+2*cCk+g1-2*cDouble;                                         // D2: 2Cdouble <= 2A+2Ck+G1
    for(int t=0;t<10;t++){ if(e[t]<0){vio[t]++; if(t==8&&shown<5){shown++;printf("D VIOLATION A=%lld B=%lld Ck=%lld Ce=%lld(iso %lld single %lld double %lld) f=%lld z=%lld G0c=%lld G0i=%lld G1=%lld G2=%lld v=%c %s",cA,B,cCk,cCe,cIsoE,cSingle,cDouble,f,zz,g0c,g0i,g1,g2,'a'+x,line);} } if(e[t]==0)tig[t]++; }
    if(dump)fprintf(dump,"%lld %lld %lld %lld %lld %lld %lld %lld %lld %lld %lld %lld %lld\n",cA,B,cCk,cIsoE,cSingle,cDouble,f,zz,g0c,g0i,g1,g2,(long long)n);
  } }
 const char*nm[10]={"identities","(star) 2Ciso_e+Csingle<=2G0inc+G1","(L) f<=A+1.5G1+3G2","quarter","quarter (Ce form)","f<=A+G1/2","f<=A+G1+G2","J","D: Cdouble<=A+B/2","D2: 2Cdouble<=2A+2Ck+G1"};
 printf("cases=%lld\n",cases); for(int t=0;t<10;t++)printf("%-40s violations=%lld tight=%lld\n",nm[t],vio[t],tig[t]);
 return 0;}
