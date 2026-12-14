// Rigid bad colourings (two-block split has a single dual path through every triangle) and Thomason's lollipop partner.
// For every rho-rigid bad colouring: type of the partner obtained by keeping one end leg fixed (both ends).
// Reads plantri ascii (-a).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 48
#define MF 100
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
int BASE=97; int capP=-1, capSave[2][3];   // capP>=0: a triangle (p,p+1,p+2) is glued outside; leg id 5 = chord (p,p+2)
static void legEdge(int t,int*u,int*w){ if(t==5){*u=capP;*w=(capP+2)%5;} else {*u=t;*w=(t+1)%5;} }
static void capOn(int p){ capP=p; int f1=legface[p],f2=legface[(p+1)%5],T=F;
  fv[T][0]=p; fv[T][1]=(p+1)%5; fv[T][2]=(p+2)%5;
  fedge[T][0][0]=p; fedge[T][0][1]=(p+1)%5; fadj[T][0]=f1; fleg[T][0]=-1;
  fedge[T][1][0]=(p+1)%5; fedge[T][1][1]=(p+2)%5; fadj[T][1]=f2; fleg[T][1]=-1;
  fedge[T][2][0]=(p+2)%5; fedge[T][2][1]=p; fadj[T][2]=-1; fleg[T][2]=5;
  for(int k=0;k<3;k++){ if(fleg[f1][k]==p){ capSave[0][0]=f1; capSave[0][1]=k; fadj[f1][k]=T; fleg[f1][k]=-1; } }
  for(int k=0;k<3;k++){ if(fleg[f2][k]==(p+1)%5){ capSave[1][0]=f2; capSave[1][1]=k; fadj[f2][k]=T; fleg[f2][k]=-1; } }
  nbr[p][dg[p]++]=(p+2)%5; nbr[(p+2)%5][dg[(p+2)%5]++]=p; F++; }
static void capOff(void){ int p=capP; F--; dg[p]--; dg[(p+2)%5]--;
  fadj[capSave[0][0]][capSave[0][1]]=-1; fleg[capSave[0][0]][capSave[0][1]]=p;
  fadj[capSave[1][0]][capSave[1][1]]=-1; fleg[capSave[1][0]][capSave[1][1]]=(p+1)%5; capP=-1; }
// set col[] to the colouring with spine Q from leg ts to leg te ; returns 1 if ok
static int colourFromPath(const int*Q,int ts,int te){ static int cut[MX][MX]; memset(cut,0,sizeof cut);
  for(int i=0;i+1<F;i++){ int f=Q[i],g=Q[i+1],k; for(k=0;k<3;k++) if(fadj[f][k]==g) break; if(k==3) return 0; int u=fedge[f][k][0],w=fedge[f][k][1]; cut[u][w]=cut[w][u]=1; }
  int u,w; legEdge(ts,&u,&w); cut[u][w]=cut[w][u]=1; legEdge(te,&u,&w); cut[u][w]=cut[w][u]=1;
  int comp[MX],st[MX],k=0; for(int i=0;i<m;i++){comp[i]=-1;}
  for(int r=0;r<m;r++) if(comp[r]<0){ if(k>=2) return 0; int sp=0; st[sp++]=r; comp[r]=k; col[r]=2*k;
    while(sp){int x=st[--sp]; for(int e=0;e<dg[x];e++){int y=nbr[x][e]; if(cut[x][y])continue; if(comp[y]<0){comp[y]=k; col[y]=2*k+(1-(col[x]-2*k)); st[sp++]=y;} else if(col[y]==col[x]) return 0; }}
    k++; }
  return k==2; }
// lollipop partners for the split with class colours (p,q): path from leg ts, expected to end at leg teExp, optional cap.
// returns 1 if some partner is not deeply locked ; *applic = 1 if the split is rigid
static int lolliEscape(int p,int q,int ts,int teExp,int cap,int*applic){ int save[MX]; memcpy(save,col,sizeof(int)*m);
  int part[2][MX],ok[2]={0,0}; *applic=0;
  if(cap>=0) capOn(cap);
  int P[MF],t2; int len=spine(p,q,ts,P,&t2);
  if(len==F&&t2==teExp){ *applic=1;
    for(int e=0;e<2;e++){ int Pp[MF],Q[MF],te2,s0,e0;
      if(e==0){ memcpy(Pp,P,sizeof(int)*F); s0=ts; e0=teExp; } else { for(int i=0;i<F;i++)Pp[i]=P[F-1-i]; s0=teExp; e0=ts; }
      int steps=lollipop(Pp,s0,e0,Q,&te2); if(steps<0){fail++;continue;}
      if(!colourFromPath(Q,s0,te2)){fail++; memcpy(col,save,sizeof(int)*m); continue;}
      memcpy(part[e],col,sizeof(int)*m); ok[e]=1; memcpy(col,save,sizeof(int)*m); } }
  if(cap>=0) capOff();
  int esc=0; for(int e=0;e<2;e++) if(ok[e]){ memcpy(col,part[e],sizeof(int)*m); if(typeNow()!=tCd) esc=1; }
  memcpy(col,save,sizeof(int)*m); return esc; }


long long nDeep, byDepth[8], unresolved; int MAXD=3;
static int iotaFlip(int p,int q,int*mark){ int seen[MX]={0},in[MX],k=0; memset(mark,0,sizeof(int)*m);
  for(int x=0;x<m;x++) if(!seen[x]&&(col[x]==p||col[x]==q)){ compo(x,p,q,in); int ring=0; for(int y=0;y<m;y++) if(in[y]){seen[y]=1; if(y<5)ring=1;}
    if(!ring){k++; for(int y=0;y<m;y++) if(in[y]) mark[y]=1;} }
  for(int x=0;x<m;x++) if(mark[x]) col[x]=p+q-col[x];
  return k; }
static int lolliImages(int p,int q,int ts,int teExp,int cap,int out[][MX]){ int save[MX]; memcpy(save,col,sizeof(int)*m); int cnt=0;
  if(cap>=0) capOn(cap);
  int P[MF],t2; int len=spine(p,q,ts,P,&t2);
  if(len==F&&t2==teExp){
    for(int e=0;e<2;e++){ int Pp[MF],Q[MF],te2,s0,e0;
      if(e==0){ memcpy(Pp,P,sizeof(int)*F); s0=ts; e0=teExp; } else { for(int i=0;i<F;i++)Pp[i]=P[F-1-i]; s0=teExp; e0=ts; }
      int steps=lollipop(Pp,s0,e0,Q,&te2); if(steps<0){fail++;continue;}
      if(!colourFromPath(Q,s0,te2)){fail++; memcpy(col,save,sizeof(int)*m); continue;}
      memcpy(out[cnt++],col,sizeof(int)*m); memcpy(col,save,sizeof(int)*m); } }
  if(cap>=0) capOff();
  memcpy(col,save,sizeof(int)*m); return cnt; }
// all images of the current (deeply locked) colouring under the 17 moves
int curIds[8][20];
static int images(int out[][MX],int*ids){ int j; for(j=0;j<5;j++) if(col[(j+4)%5]==col[(j+1)%5]) break;
  int n0=j,n1=(j+1)%5,n2=(j+2)%5,n3=(j+3)%5,n4=(j+4)%5; int a=col[n0],b=col[n1],c=col[n2],d=col[n3];
  int save[MX]; memcpy(save,col,sizeof(int)*m); int cnt=0; int K[MX];
  compo(n1,b,d,K); for(int x=0;x<m;x++)if(K[x])col[x]=b+d-col[x]; ids[cnt]=0; memcpy(out[cnt++],col,sizeof(int)*m); memcpy(col,save,sizeof(int)*m);
  compo(n4,b,c,K); for(int x=0;x<m;x++)if(K[x])col[x]=b+c-col[x]; ids[cnt]=1; memcpy(out[cnt++],col,sizeof(int)*m); memcpy(col,save,sizeof(int)*m);
  int Pq[3][2][2]={{{a,b},{c,d}},{{a,c},{b,d}},{{a,d},{b,c}}};
  for(int s2=0;s2<3;s2++){ int m1[MX],m2[MX];
    int k1=iotaFlip(Pq[s2][0][0],Pq[s2][0][1],m1); if(k1){ ids[cnt]=2+3*s2; memcpy(out[cnt++],col,sizeof(int)*m);} memcpy(col,save,sizeof(int)*m);
    int k2=iotaFlip(Pq[s2][1][0],Pq[s2][1][1],m2); if(k2){ ids[cnt]=3+3*s2; memcpy(out[cnt++],col,sizeof(int)*m);}
    if(k1&&k2){ iotaFlip(Pq[s2][0][0],Pq[s2][0][1],m1); ids[cnt]=4+3*s2; memcpy(out[cnt++],col,sizeof(int)*m); }
    memcpy(col,save,sizeof(int)*m); }
  {int c0=cnt; cnt+=lolliImages(a,b,n1,n3,-1,out+cnt); for(int i=c0;i<cnt;i++)ids[i]=11; c0=cnt; cnt+=lolliImages(a,c,n0,n4,n1,out+cnt); for(int i=c0;i<cnt;i++)ids[i]=13; c0=cnt; cnt+=lolliImages(a,d,n0,n4,n2,out+cnt); for(int i=c0;i<cnt;i++)ids[i]=15;}
  return cnt; }
long long first1[20], pair2[20][20], nmoves1[20], d2first[20];
static int escapeWithin(int depth,int record){ static int buf[8][20][MX]; int save[MX]; memcpy(save,col,sizeof(int)*m);
  int (*out)[MX]=buf[depth]; int*ids=curIds[depth]; int cnt=images(out,ids); int res=0, nesc=0;
  for(int i=0;i<cnt;i++){ memcpy(col,out[i],sizeof(int)*m); if(typeNow()!=tCd){ if(!res&&record==1) first1[ids[i]]++; res=1; nesc++; if(record==2) { memcpy(col,save,sizeof(int)*m); return ids[i]+1; } } }
  if(record==1&&res) nmoves1[nesc]++;
  if(!res&&depth>1) for(int i=0;i<cnt;i++){ memcpy(col,out[i],sizeof(int)*m); int r=escapeWithin(depth-1,2); if(r){ if(!res) pair2[ids[i]][r-1]++; d2first[ids[i]]++; res=1; } }
  memcpy(col,save,sizeof(int)*m); return res; }
char curline[4000]; int curv; long long shown;
static void leaf(void){ int msk=0; for(int j=0;j<5;j++)msk|=1<<col[j]; if(msk!=15) return;
  int j; for(j=0;j<5;j++) if(col[(j+4)%5]==col[(j+1)%5]) break;
  if(classify(j)!=tCd) return; nDeep++;
  if(escapeWithin(1,1)){ byDepth[1]++; return; } for(int d=2;d<=MAXD;d++) if(escapeWithin(d,0)){ byDepth[d]++; return; }
  unresolved++; if(shown<3){shown++; printf("no escape within %d moves: v=%c %s",MAXD,BASE+curv,curline);} }
static void rec(int i,int mx){ if(i==m){leaf();return;} int used=0;for(int t=0;t<dg[i];t++){int y=nbr[i][t];if(y<i)used|=1<<col[y];}
 int top=mx+1>3?3:mx+1;for(int c=0;c<=top;c++)if(!(used>>c&1)){col[i]=c;rec(i+1,c>mx?c:mx);} col[i]=-1; }
int main(int argc,char**argv){ if(argc>1)BASE=atoi(argv[1]); if(argc>2)MAXD=atoi(argv[2]); char line[4000]; long long cases=0;
 while(fgets(line,sizeof line,stdin)){ char*p=line; n=strtol(p,&p,10); if(n<4||n>=MX)continue; while(*p==' ')p++;
  memset(A_,0,sizeof A_);int v=0;deg[0]=0;
  for(;*p&&*p!='\n';p++){ if(*p==','){v++;deg[v]=0;} else {int w=*p-BASE;rot[v][deg[v]++]=w;A_[v][w]=A_[w][v]=1;} }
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
    strcpy(curline,line); curv=x; for(int i=0;i<m;i++)col[i]=-1; rec(0,-1); cases++;
  } }
 printf("cases=%lld deeply locked=%lld  escape depth 1: %lld  depth 2: %lld  depth 3: %lld  depth 4: %lld  deeper than %d: %lld  lollipop failures=%lld\n",cases,nDeep,byDepth[1],byDepth[2],byDepth[3],byDepth[4],MAXD,unresolved,fail);
 const char*nm[17]={"T1","T4","rho:ab","rho:cd","rho:both","sig:ac","sig:bd","sig:both","tau:ad","tau:bc","tau:both","lol-rho","","lol-sig","","lol-tau",""};
 printf("depth 1, first escaping move (in list order):"); for(int i=0;i<17;i++) if(first1[i]) printf(" %s=%lld",nm[i],first1[i]); printf("\n");
 printf("depth 1, number of escaping moves:"); for(int i=1;i<20;i++) if(nmoves1[i]) printf(" %d:%lld",i,nmoves1[i]); printf("\n");
 printf("depth 2, usable first moves (counted per colouring and move):"); for(int i=0;i<17;i++) if(d2first[i]) printf(" %s=%lld",nm[i],d2first[i]); printf("\n");
 printf("depth 2, first working pair:"); for(int i=0;i<17;i++) for(int j=0;j<17;j++) if(pair2[i][j]) printf(" %s>%s=%lld",nm[i],nm[j],pair2[i][j]); printf("\n");
 return 0;}
