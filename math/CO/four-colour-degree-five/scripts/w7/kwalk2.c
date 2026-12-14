// Adaptive "defect walk" on Tait colourings of the dual tangle of D = T - v.
// Frame: two path colours (p,q), chord colour r.  Start leg kept; the other end leg is released (recoloured r), which
// leaves a defect (two r-edges) at its vertex.  Step from defect t along its forward r-edge e=(t,g):
//   g on a p-q cycle  -> absorb the cycle (Kempe step);   g on the path -> rotate (remove g's path edge towards t).
// Stop when the forward r-edge is a leg.  With no cycles this is Thomason's lollipop.
// Frames used for a bad colouring (legs x,y,x,z,x from the special vertex): (y,z | x) ends e12,e34 ;
// (x,y | z) with a triangle glued on n_{j+1},n_{j+2},n_{j+3} ; (x,z | y) with a triangle on n_{j+2},n_{j+3},n_{j+4}.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 32
#define MF 64
int n,A_[MX][MX],rot[MX][MX],deg[MX],m,nbr[MX][MX],dg[MX],ordv[MX],inv[MX],col[MX];
int F,fv[MF][3],fadj[MF][3],fedge[MF][3][2],fleg[MF][3],opp[MF][3],legface[6],ecol[MF][3];
enum {tA,tB1,tB2,tCk,tCi,tCs,tCd,tG,tLOOP,tNA,NT};
const char*tn[NT]={"A","B1","B2","Ck","Ci","Cs","Cd","good","loop","n/a"};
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
static unsigned long long code(void){ int mp[4]={-1,-1,-1,-1},k=0; unsigned long long h=0; for(int i=0;i<m;i++){ if(mp[col[i]]<0)mp[col[i]]=k++; h=h*4+mp[col[i]]; } return h; }
// ---- cap
int capP=-1,capSave[2][2],Forig;
static void setE(int f,int k,int c){ ecol[f][k]=c; if(fadj[f][k]>=0) ecol[fadj[f][k]][opp[f][k]]=c; }
static void capOn(int p){ capP=p; int f1=legface[p],f2=legface[(p+1)%5],T=F; int k1=-1,k2=-1;
  for(int k=0;k<3;k++){ if(fleg[f1][k]==p)k1=k; if(fleg[f2][k]==(p+1)%5)k2=k; }
  if(f1==f2){ capP=-2; return; }   // ring vertex of degree 2: no cap
  fv[T][0]=p; fv[T][1]=(p+1)%5; fv[T][2]=(p+2)%5;
  fedge[T][0][0]=p; fedge[T][0][1]=(p+1)%5; fadj[T][0]=f1; fleg[T][0]=-1; opp[T][0]=k1; ecol[T][0]=ecol[f1][k1];
  fedge[T][1][0]=(p+1)%5; fedge[T][1][1]=(p+2)%5; fadj[T][1]=f2; fleg[T][1]=-1; opp[T][1]=k2; ecol[T][1]=ecol[f2][k2];
  fedge[T][2][0]=(p+2)%5; fedge[T][2][1]=p; fadj[T][2]=-1; fleg[T][2]=5; opp[T][2]=-1; ecol[T][2]=3-ecol[T][0]-ecol[T][1];
  capSave[0][0]=f1; capSave[0][1]=k1; fadj[f1][k1]=T; fleg[f1][k1]=-1; opp[f1][k1]=0;
  capSave[1][0]=f2; capSave[1][1]=k2; fadj[f2][k2]=T; fleg[f2][k2]=-1; opp[f2][k2]=1;
  legface[5]=T; F++; }
static void capOff(void){ if(capP<0){capP=-1;return;} int p=capP; F--;
  fadj[capSave[0][0]][capSave[0][1]]=-1; fleg[capSave[0][0]][capSave[0][1]]=p; opp[capSave[0][0]][capSave[0][1]]=-1;
  fadj[capSave[1][0]][capSave[1][1]]=-1; fleg[capSave[1][0]][capSave[1][1]]=(p+1)%5; opp[capSave[1][0]][capSave[1][1]]=-1; capP=-1; }
// ---- the walk.  returns number of steps (>=0), -1 = not applicable, -2 = loop.  On success ecol is a proper Tait colouring.
long long maxSteps,absorbed,rotations,tailswaps;
static int walk(int p,int q,int r,int ts,int te,int limit){
  int t=legface[te],back=-1; for(int k=0;k<3;k++) if(fleg[t][k]==te) back=k;
  if(back<0||(ecol[t][back]!=p&&ecol[t][back]!=q)) return -1;
  { // applicability: the p-q chain from te must end at leg ts
    int v=t,came=back,cnt=0; while(1){ int s=-1; for(int k=0;k<3;k++) if(k!=came&&(ecol[v][k]==p||ecol[v][k]==q)) s=k; if(s<0) return -1;
      if(fadj[v][s]<0){ if(fleg[v][s]!=ts) return -1; break; } came=opp[v][s]; v=fadj[v][s]; if(++cnt>F) return -1; } }
  ecol[t][back]=r; int steps=0; static int ord[MF];
  while(1){
    int kf=-1; for(int k=0;k<3;k++) if(k!=back&&ecol[t][k]==r) kf=k;
    if(kf<0) return -1;
    int w=-1; for(int k=0;k<3;k++) if(ecol[t][k]!=r) w=ecol[t][k]; int mm=p+q-w;
    if(fadj[t][kf]<0){ ecol[t][kf]=mm; if(steps>maxSteps)maxSteps=steps; return steps; }
    int g=fadj[t][kf],kg=opp[t][kf];
    // mark the path from t back to the start leg
    for(int f=0;f<F;f++) ord[f]=-1;
    { int v=t,came=-1,d=0; while(1){ ord[v]=d++; int s=-1; for(int k=0;k<3;k++) if(k!=came&&(ecol[v][k]==p||ecol[v][k]==q)) s=k; if(s<0||fadj[v][s]<0) break; came=opp[v][s]; v=fadj[v][s]; if(d>F+1) return -1; } }
    if(ord[g]<0){ // absorb a cycle: Kempe step
      int s=-1; for(int k=0;k<3;k++) if(k!=kg&&ecol[g][k]==mm) s=k; if(s<0||fadj[g][s]<0) return -1;
      setE(t,kf,mm); int g2=fadj[g][s],k2=opp[g][s]; setE(g,s,r); t=g2; back=k2; absorbed++;
    } else { // rotate
      int h=-1; for(int k=0;k<3;k++) if(k!=kg&&(ecol[g][k]==p||ecol[g][k]==q)&&fadj[g][k]>=0&&ord[fadj[g][k]]==ord[g]-1) h=k;
      if(h<0) return -1;
      int gp=fadj[g][h],kp=opp[g][h];
      if(ecol[g][h]==mm){ setE(t,kf,mm); setE(g,h,r); }
      else { // swap p<->q on the tail from t up to gp
        int v=t,came=-1; while(v!=gp){ int s=-1; for(int k=0;k<3;k++) if(k!=came&&(ecol[v][k]==p||ecol[v][k]==q)) s=k; if(s<0||fadj[v][s]<0) return -1;
          int nx=fadj[v][s],ko=opp[v][s]; setE(v,s,p+q-ecol[v][s]); came=ko; v=nx; }
        setE(t,kf,w); setE(g,h,r); tailswaps++; }
      t=gp; back=kp; rotations++;
    }
    if(++steps>limit) return -2;
  } }
// vertex colouring from ecol (faces 0..Forig-1); returns 1 if consistent
static int colourFromTait(void){ static int et[MX][MX]; memset(et,0,sizeof et);
  for(int f=0;f<Forig;f++) for(int k=0;k<3;k++){ int u=fedge[f][k][0],w=fedge[f][k][1]; et[u][w]=et[w][u]=ecol[f][k]+1; }
  int st[MX],sp=0; for(int i=0;i<m;i++)col[i]=-1; col[0]=0; st[sp++]=0;
  while(sp){ int x=st[--sp]; for(int e=0;e<dg[x];e++){ int y=nbr[x][e]; if(!et[x][y]) return 0; int c=col[x]^et[x][y]; if(col[y]<0){col[y]=c;st[sp++]=y;} else if(col[y]!=c) return 0; } }
  for(int i=0;i<m;i++) if(col[i]<0) return 0; return 1; }
// ---- statistics
long long nDeep,out[6][NT],remWalk,remRho,remAll,someGood,someUnlocked,injSrc[6],injDistinct[6],maxMult[6],consFail,multHist[6][8];
static int iotaFlip(int p,int q,int*mark){ int seen[MX]={0},in[MX],k=0; memset(mark,0,sizeof(int)*m);
  for(int x=0;x<m;x++) if(!seen[x]&&(col[x]==p||col[x]==q)){ compo(x,p,q,in); int ring=0; for(int y=0;y<m;y++) if(in[y]){seen[y]=1; if(y<5)ring=1;}
    if(!ring){k++; for(int y=0;y<m;y++) if(in[y]) mark[y]=1;} }
  for(int x=0;x<m;x++) if(mark[x]) col[x]=p+q-col[x];
  return k; }
static void undoF(int p,int q,int*mark){ for(int x=0;x<m;x++) if(mark[x]) col[x]=p+q-col[x]; }
#define MAXD 200000
unsigned long long img[6][MAXD]; int nimg[6];
static int cmpull(const void*a,const void*b){ unsigned long long x=*(const unsigned long long*)a,y=*(const unsigned long long*)b; return x<y?-1:x>y; }
char curline[4000]; int curv; long long shown;
static void leaf(void){ int msk=0; for(int j=0;j<5;j++)msk|=1<<col[j]; if(msk!=15) return;
  int j; for(j=0;j<5;j++) if(col[(j+4)%5]==col[(j+1)%5]) break;
  if(classify(j)!=tCd) return; nDeep++;
  int a=col[j],b=col[(j+1)%5],c=col[(j+2)%5],d=col[(j+3)%5];
  int save[MX]; memcpy(save,col,sizeof(int)*m);
  // Tait colours: x=0 (ab,cd), y=1 (ad,bc), z=2 (ac,bd)
  for(int f=0;f<F;f++) for(int k=0;k<3;k++){ int u=col[fedge[f][k][0]],w=col[fedge[f][k][1]]; int t;
    if((u==a&&w==b)||(u==b&&w==a)||(u==c&&w==d)||(u==d&&w==c)) t=0; else if((u==a&&w==d)||(u==d&&w==a)||(u==b&&w==c)||(u==c&&w==b)) t=1; else t=2; ecol[f][k]=t; }
  static int esave[MF][3]; memcpy(esave,ecol,sizeof esave);
  int res[6]; Forig=F;
  // frame parameters: p,q,r, start leg, end leg, cap
  int L0=j,L1=(j+1)%5,L3=(j+3)%5,L4=(j+4)%5;
  int fr[6][6]={{1,2,0,L1,L3,-1},{1,2,0,L3,L1,-1},{0,1,2,L0,L4,(j+1)%5},{0,1,2,L4,L0,(j+1)%5},{0,2,1,L0,L4,(j+2)%5},{0,2,1,L4,L0,(j+2)%5}};
  for(int w=0;w<6;w++){ memcpy(ecol,esave,sizeof esave); res[w]=tNA;
    if(fr[w][5]>=0){ capOn(fr[w][5]); if(capP<0){ capOff(); out[w][tNA]++; continue; } }
    int st=walk(fr[w][0],fr[w][1],fr[w][2],fr[w][3],fr[w][4],5000);
    if(fr[w][5]>=0) capOff();
    if(st==-1){ out[w][tNA]++; continue; }
    if(st==-2){ res[w]=tLOOP; out[w][tLOOP]++; continue; }
    if(!colourFromTait()){ consFail++; memcpy(col,save,sizeof(int)*m); continue; }
    res[w]=typeNow(); out[w][res[w]]++;
    if(res[w]!=tCd&&nimg[w]<MAXD) img[w][nimg[w]++]=code();
    memcpy(col,save,sizeof(int)*m); }
  memcpy(ecol,esave,sizeof esave);
  int esc=0,escRho=0,good=0,unl=0; for(int w=0;w<6;w++) if(res[w]!=tCd&&res[w]!=tLOOP&&res[w]!=tNA){ esc=1; if(w<2)escRho=1; if(res[w]==tG)good=1; if(res[w]==tG||res[w]==tA||res[w]==tB1||res[w]==tB2)unl=1; }
  if(good)someGood++; if(unl)someUnlocked++;
  int other=0; { int n1=(j+1)%5,n4=(j+4)%5; int K[MX];
    compo(n1,b,d,K); for(int x=0;x<m;x++)if(K[x])col[x]=b+d-col[x]; if(typeNow()!=tCd)other=1; memcpy(col,save,sizeof(int)*m);
    compo(n4,b,c,K); for(int x=0;x<m;x++)if(K[x])col[x]=b+c-col[x]; if(typeNow()!=tCd)other=1; memcpy(col,save,sizeof(int)*m);
    int Pq[3][2][2]={{{a,b},{c,d}},{{a,c},{b,d}},{{a,d},{b,c}}};
    for(int s2=0;s2<3&&!other;s2++){ int m1[MX],m2[MX];
      iotaFlip(Pq[s2][0][0],Pq[s2][0][1],m1); if(classify(j)!=tCd)other=1; undoF(Pq[s2][0][0],Pq[s2][0][1],m1);
      iotaFlip(Pq[s2][1][0],Pq[s2][1][1],m2); if(classify(j)!=tCd)other=1;
      iotaFlip(Pq[s2][0][0],Pq[s2][0][1],m1); if(classify(j)!=tCd)other=1; undoF(Pq[s2][0][0],Pq[s2][0][1],m1); undoF(Pq[s2][1][0],Pq[s2][1][1],m2); } }
  if(!esc&&!other) remAll++;
  if(!esc){ remWalk++; if(shown<4){shown++; printf("walk remainder: results"); for(int w=0;w<6;w++)printf(" %s",tn[res[w]]); printf("  v=%c %s",'a'+curv,curline);} }
  if(!escRho) remRho++; }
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
    F=0; for(int u=0;u<n;u++) if(u!=x) for(int i=0;i<deg[u];i++){ int a=rot[u][i],b=rot[u][(i+1)%deg[u]]; if(a==x||b==x) continue; if(u<a&&u<b){ fv[F][0]=inv[u]; fv[F][1]=inv[a]; fv[F][2]=inv[b]; F++; } }
    if(F!=2*m-7){ fprintf(stderr,"face count %d != %d\n",F,2*m-7); continue; }
    for(int f=0;f<F;f++) for(int k=0;k<3;k++){ int u=fv[f][k],w=fv[f][(k+1)%3]; fedge[f][k][0]=u; fedge[f][k][1]=w; fadj[f][k]=-1; fleg[f][k]=-1; opp[f][k]=-1;
      for(int g=0;g<F;g++) if(g!=f){ int hu=0,hw=0; for(int q=0;q<3;q++){ if(fv[g][q]==u)hu=1; if(fv[g][q]==w)hw=1; } if(hu&&hw) fadj[f][k]=g; }
      if(fadj[f][k]<0){ int t=-1; if(u<5&&w<5){ if((u+1)%5==w)t=u; else if((w+1)%5==u)t=w; } fleg[f][k]=t; if(t>=0)legface[t]=f; } }
    for(int f=0;f<F;f++) for(int k=0;k<3;k++) if(fadj[f][k]>=0){ int g=fadj[f][k]; for(int q=0;q<3;q++) if(fadj[g][q]==f) opp[f][k]=q; }
    strcpy(curline,line); curv=x; for(int w=0;w<6;w++) nimg[w]=0;
    for(int i=0;i<m;i++)col[i]=-1; rec(0,-1); cases++;
    for(int w=0;w<6;w++) if(nimg[w]){ qsort(img[w],nimg[w],sizeof(unsigned long long),cmpull); injSrc[w]+=nimg[w]; long long run=1; injDistinct[w]++;
      for(int i=1;i<=nimg[w];i++){ if(i<nimg[w]&&img[w][i]==img[w][i-1]){run++; if(run>maxMult[w])maxMult[w]=run;} else { multHist[w][run>7?7:run]++; run=1; if(i<nimg[w])injDistinct[w]++;} } if(maxMult[w]<1)maxMult[w]=1; }
  } }
 const char*wn[6]={"2-block, keep e12","2-block, keep e34","3-block A, keep e01","3-block A, keep e40","3-block B, keep e01","3-block B, keep e40"};
 printf("cases=%lld deeply locked=%lld  consistency failures=%lld  longest walk=%lld steps  (absorptions %lld, rotations %lld, tail swaps %lld)\n",cases,nDeep,consFail,maxSteps,absorbed,rotations,tailswaps);
 printf("%-22s","walk"); for(int t=0;t<NT;t++)printf(" %7s",tn[t]); printf("   | non-deep images: sources / distinct / max multiplicity\n");
 for(int w=0;w<6;w++){ printf("%-22s",wn[w]); for(int t=0;t<NT;t++)printf(" %7lld",out[w][t]); printf("   | %lld / %lld / %lld\n",injSrc[w],injDistinct[w],maxMult[w]); }
 printf("REMAINDER: deeply locked with no walk ending outside the deeply locked set: %lld   (using only the two 2-block walks: %lld)\n",remWalk,remRho);
 printf("REMAINDER after walks + rotation + swaps: %lld\n",remAll);
 printf("deeply locked with some walk ending at a GOOD colouring: %lld (%.1f%%) ; at an unlocked colouring (good, A or B): %lld (%.1f%%)\n",someGood,100.0*someGood/(nDeep?nDeep:1),someUnlocked,100.0*someUnlocked/(nDeep?nDeep:1));
 printf("image multiplicities (targets hit by 1,2,3,.. deeply locked sources), all six walks:"); for(int k=1;k<8;k++){ long long t=0; for(int w=0;w<6;w++)t+=multHist[w][k]; printf(" %lld",t);} printf("\n");
 return 0;}
