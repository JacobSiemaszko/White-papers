// Rigid bad colourings (two-block split has a single dual path through every triangle) and Thomason's lollipop partner.
// For every rho-rigid bad colouring: type of the partner obtained by keeping one end leg fixed (both ends).
// Reads plantri ascii (-a).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 32
#define MF 64
int n,A_[MX][MX],rot[MX][MX],deg[MX],m,nbr[MX][MX],dg[MX],ordv[MX],inv[MX],col[MX];
int F,fv[MF][3],fadj[MF][3],fedge[MF][3][2],fleg[MF][3],legface[5];   // fadj[f][k] = neighbour face across edge k (or -1), fleg = ring edge index or -1
enum {tA,tB1,tB2,tCk,tCi,tCs,tCd,tG,NT};
const char*tn[NT]={"A","B1","B2","Ck","Ci","Cs","Cd","G"};
long long tab[NT][NT],rig[NT],deepJoint[NT][NT],deepTR[NT][NT],lenhist[8],fail,notinv,deepRig,deepTRn,bothDeep,bothDeepTR;
static int compo(int a,int c1,int c2,int*in){ int st[MX],sp=0,sz=0; memset(in,0,sizeof(int)*m); st[sp++]=a; in[a]=1;
  while(sp){int x=st[--sp]; sz++; for(int e=0;e<dg[x];e++){int y=nbr[x][e]; if(!in[y]&&(col[y]==c1||col[y]==c2)){in[y]=1;st[sp++]=y;}}}
  return sz;}
static int joined(int a,int b,int c1,int c2){int in[MX]; compo(a,c1,c2,in); return in[b];}
static int compatible(int*K1,int*K4){ for(int x=0;x<m;x++) if(K1[x]){ if(K4[x])return 0; for(int e=0;e<dg[x];e++) if(K4[nbr[x][e]]) return 0; } return 1; }
static int classify(int j){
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
static int typeNow(void){ int msk=0; for(int j=0;j<5;j++)msk|=1<<col[j]; if(msk!=15) return tG;
  int j; for(j=0;j<5;j++) if(col[(j+4)%5]==col[(j+1)%5]) break; return classify(j); }
static int nInterior(int p,int q){ int seen[MX]={0},in[MX],k=0;
  for(int x=0;x<m;x++) if(!seen[x]&&(col[x]==p||col[x]==q)){ compo(x,p,q,in); int ring=0; for(int y=0;y<m;y++) if(in[y]){seen[y]=1; if(y<5)ring=1;} if(!ring)k++; }
  return k; }
// spine: returns length (F if rigid) ; path in P ; legs t1 (start) t2 (end)
static int spine(int a,int b,int t1,int*P,int*t2){
  int f=legface[t1],prevEdge=-1,len=0; // prevEdge: index k in face f of the edge we entered through
  for(int k=0;k<3;k++) if(fleg[f][k]==t1) prevEdge=k;
  while(1){ P[len++]=f; if(len>F) return -1;
    int nk=-1; for(int k=0;k<3;k++) if(k!=prevEdge){ int u=fedge[f][k][0],w=fedge[f][k][1]; int cu=(col[u]==a||col[u]==b),cw=(col[w]==a||col[w]==b); if(cu!=cw){ nk=k; } }
    if(nk<0) return -1;
    if(fadj[f][nk]<0){ *t2=fleg[f][nk]; return len; }
    int g=fadj[f][nk]; int pk=-1; for(int k=0;k<3;k++) if(fadj[g][k]==f) pk=k; f=g; prevEdge=pk; } }
// lollipop keeping the start leg ; path P (length F) ending with leg te ; result in Q, *te2 ; returns steps or -1
static int lollipop(const int*P,int ts,int te,int*Q,int*te2){
  memcpy(Q,P,sizeof(int)*F); int t=Q[F-1];
  for(int k=0;k<3;k++) if(fleg[t][k]>=0&&fleg[t][k]!=te&&!(F==1&&fleg[t][k]==ts)){ *te2=fleg[t][k]; return 0; }
  int back=-1,steps=0;
  while(1){ t=Q[F-1];
    if(steps>0){ for(int k=0;k<3;k++) if(fleg[t][k]>=0){ *te2=fleg[t][k]; return steps; } }
    int g=-1,cnt=0; for(int k=0;k<3;k++){ int h=fadj[t][k]; if(h>=0&&h!=Q[F-2]&&h!=back){g=h;cnt++;} }
    if(cnt!=1) return -1;
    int pos=-1; for(int i=0;i<F;i++) if(Q[i]==g){pos=i;break;}
    for(int i=pos+1,j=F-1;i<j;i++,j--){int tmp=Q[i];Q[i]=Q[j];Q[j]=tmp;}
    back=g; steps++; if(steps>2000000) return -1; } }
// set col[] to the colouring with spine Q from leg ts to leg te ; returns 1 if ok
static int colourFromPath(const int*Q,int ts,int te){ static int cut[MX][MX]; memset(cut,0,sizeof cut);
  for(int i=0;i+1<F;i++){ int f=Q[i],g=Q[i+1],k; for(k=0;k<3;k++) if(fadj[f][k]==g) break; if(k==3) return 0; int u=fedge[f][k][0],w=fedge[f][k][1]; cut[u][w]=cut[w][u]=1; }
  cut[ts][(ts+1)%5]=cut[(ts+1)%5][ts]=1; cut[te][(te+1)%5]=cut[(te+1)%5][te]=1;
  int comp[MX],st[MX],k=0; for(int i=0;i<m;i++){comp[i]=-1;}
  for(int r=0;r<m;r++) if(comp[r]<0){ if(k>=2) return 0; int sp=0; st[sp++]=r; comp[r]=k; col[r]=2*k;
    while(sp){int x=st[--sp]; for(int e=0;e<dg[x];e++){int y=nbr[x][e]; if(cut[x][y])continue; if(comp[y]<0){comp[y]=k; col[y]=2*k+(1-(col[x]-2*k)); st[sp++]=y;} else if(col[y]==col[x]) return 0; }}
    k++; }
  return k==2; }
static void leaf(void){ int msk=0; for(int j=0;j<5;j++)msk|=1<<col[j]; if(msk!=15) return;
  int j; for(j=0;j<5;j++) if(col[(j+4)%5]==col[(j+1)%5]) break;
  int a=col[j],b=col[(j+1)%5],c=col[(j+2)%5],d=col[(j+3)%5];
  int P[MF],t2; int t1=(j+1)%5; int len=spine(a,b,t1,P,&t2); if(len!=F) return;
  int t=classify(j); rig[t]++;
  int save[MX]; memcpy(save,col,sizeof(int)*m);
  int tr=0; if(t==tCd){ tr = (nInterior(a,c)+nInterior(b,d)+nInterior(a,d)+nInterior(b,c)==0); deepRig++; if(tr)deepTRn++; }
  int res[2];
  for(int e=0;e<2;e++){ int Pp[MF],Q[MF],te2,ts,te;
    if(e==0){ memcpy(Pp,P,sizeof(int)*F); ts=t1; te=t2; } else { for(int i=0;i<F;i++)Pp[i]=P[F-1-i]; ts=t2; te=t1; }
    int steps=lollipop(Pp,ts,te,Q,&te2); res[e]=-1;
    if(steps<0){fail++; continue;}
    if(!colourFromPath(Q,ts,te2)){fail++; memcpy(col,save,sizeof(int)*m); continue;}
    int t3=typeNow(); res[e]=t3; tab[t][t3]++; if(t==tCd) lenhist[steps>7?7:steps]++;
    // involution check
    int Q2[MF],te3; int s2=lollipop(Q,ts,te2,Q2,&te3); if(s2<0||te3!=te||memcmp(Q2,Pp,sizeof(int)*F)) notinv++;
    memcpy(col,save,sizeof(int)*m); }
  if(t==tCd&&res[0]>=0&&res[1]>=0){ deepJoint[res[0]][res[1]]++; if(tr)deepTR[res[0]][res[1]]++; if(res[0]==tCd&&res[1]==tCd){bothDeep++; if(tr)bothDeepTR++;} } }
static void rec(int i,int mx){ if(i==m){leaf();return;} int used=0;for(int t=0;t<dg[i];t++){int y=nbr[i][t];if(y<i)used|=1<<col[y];}
 int top=mx+1>3?3:mx+1;for(int c=0;c<=top;c++)if(!(used>>c&1)){col[i]=c;rec(i+1,c>mx?c:mx);} col[i]=-1; }
int main(void){ char line[4000]; long long cases=0;
 while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
  memset(A_,0,sizeof A_);int v=0;deg[0]=0;
  for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-'a';rot[v][deg[v]++]=w;A_[v][w]=A_[w][v]=1;} }
  for(int x=0;x<n;x++) if(deg[x]==5){
    int seen[MX]={0};m=0;seen[x]=1;for(int i=0;i<5;i++){ordv[m++]=rot[x][i];seen[rot[x][i]]=1;}
    while(m<n-1){int best2=-1,bs=-1;for(int y=0;y<n;y++)if(!seen[y]){int sc=0;for(int j=0;j<m;j++)sc+=A_[y][ordv[j]];if(sc>bs){bs=sc;best2=y;}}ordv[m++]=best2;seen[best2]=1;}
    for(int i=0;i<n;i++)inv[i]=-1; for(int i=0;i<m;i++)inv[ordv[i]]=i;
    for(int i=0;i<m;i++){dg[i]=0;for(int j=0;j<m;j++)if(A_[ordv[i]][ordv[j]])nbr[i][dg[i]++]=j;}
    // faces of D
    F=0; for(int u=0;u<n;u++) if(u!=x) for(int i=0;i<deg[u];i++){ int a=rot[u][i],b=rot[u][(i+1)%deg[u]]; if(a==x||b==x) continue; if(u<a&&u<b){ fv[F][0]=inv[u]; fv[F][1]=inv[a]; fv[F][2]=inv[b]; F++; } }
    if(F!=2*m-7){ fprintf(stderr,"face count %d != %d\n",F,2*m-7); continue; }
    for(int f=0;f<F;f++) for(int k=0;k<3;k++){ int u=fv[f][k],w=fv[f][(k+1)%3]; fedge[f][k][0]=u; fedge[f][k][1]=w; fadj[f][k]=-1; fleg[f][k]=-1;
      for(int g=0;g<F;g++) if(g!=f){ int hu=0,hw=0; for(int q=0;q<3;q++){ if(fv[g][q]==u)hu=1; if(fv[g][q]==w)hw=1; } if(hu&&hw) fadj[f][k]=g; }
      if(fadj[f][k]<0){ int t=-1; if(u<5&&w<5){ if((u+1)%5==w)t=u; else if((w+1)%5==u)t=w; } fleg[f][k]=t; if(t>=0)legface[t]=f; } }
    for(int i=0;i<m;i++)col[i]=-1; rec(0,-1); cases++;
  } }
 printf("cases=%lld  rho-rigid bad colourings by type:",cases); for(int t=0;t<tG;t++)printf(" %s=%lld",tn[t],rig[t]); printf("\nlollipop failures=%lld  involution failures=%lld\n",fail,notinv);
 printf("partner type (columns A B1 B2 Ck Ci Cs Cd G), rows = source type; both ends counted\n");
 for(int t=0;t<tG;t++){ long long tot=0; for(int u=0;u<NT;u++)tot+=tab[t][u]; if(!tot)continue; printf("  %-2s:",tn[t]); for(int u=0;u<NT;u++)printf(" %9lld",tab[t][u]); printf("   good share %.1f%%\n",100.0*tab[t][tG]/tot); }
 printf("deeply locked rigid: %lld (triply rigid %lld) ; both partners deeply locked: %lld (triply rigid %lld)\n",deepRig,deepTRn,bothDeep,bothDeepTR);
 printf("joint partner types for deeply locked rigid (first end, second end): count [triply rigid]\n");
 for(int a=0;a<NT;a++)for(int b=0;b<NT;b++) if(deepJoint[a][b]) printf("   %-2s %-2s : %lld [%lld]\n",tn[a],tn[b],deepJoint[a][b],deepTR[a][b]);
 printf("lollipop lengths for deep (0..6,7+):"); for(int i=0;i<8;i++)printf(" %lld",lenhist[i]); printf("\n");
 return 0;}
