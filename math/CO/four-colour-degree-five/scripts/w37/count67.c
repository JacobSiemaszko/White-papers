// Counts the 4-colourings of G - v (v = 0) up to colour names for a witness file,
// and classifies each by its ring: types A, B, C, deeply locked (chain rotation), G0, G1, G2.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N 128
int n, adjn[N], adj[N][N], order[N], pos[N], col[N];
int ring[5]={1,2,3,4,5};
unsigned long long cnt[8]; // A,B,C,Cd,G0,G1,G2, Ck(repairable)
unsigned long long total=0, limit=0;
static int stamp[N], st=0, queue[N];
static int joined(int x,int y,int p,int q){ // y in the p-q chain of x ?
    st++; int h=0,t=0; queue[t++]=x; stamp[x]=st;
    while(h<t){int u=queue[h++]; if(u==y) return 1;
        for(int i=0;i<adjn[u];i++){int w=adj[u][i]; if(w&&stamp[w]!=st&&(col[w]==p||col[w]==q)){stamp[w]=st;queue[t++]=w;}}}
    return 0;
}
static int chainlist[N], chlen;
static void getchain(int x,int p,int q){
    st++; int h=0; chlen=0; chainlist[chlen++]=x; stamp[x]=st;
    while(h<chlen){int u=chainlist[h++];
        for(int i=0;i<adjn[u];i++){int w=adj[u][i]; if(w&&stamp[w]!=st&&(col[w]==p||col[w]==q)){stamp[w]=st;chainlist[chlen++]=w;}}}
}
static int special(void){
    int rc[5]; for(int i=0;i<5;i++) rc[i]=col[ring[i]];
    int used=0; for(int i=0;i<5;i++) used|=1<<rc[i];
    if(__builtin_popcount(used)!=4) return -1;
    for(int j=0;j<5;j++) if(rc[(j+1)%5]==rc[(j+4)%5]) return j;
    return -1;
}
static int locked_at(void){ // 1 if current colouring is bad and locked
    int j=special(); if(j<0) return 0;
    int a=col[ring[j]], c=col[ring[(j+2)%5]], d=col[ring[(j+3)%5]];
    return joined(ring[j],ring[(j+2)%5],a,c) && joined(ring[j],ring[(j+3)%5],a,d);
}
static void classify(void){
    int j=special();
    if(j>=0){
        int nj=ring[j],n1=ring[(j+1)%5],n2=ring[(j+2)%5],n3=ring[(j+3)%5],n4=ring[(j+4)%5];
        int a=col[nj],b=col[n1],c=col[n2],d=col[n3];
        int f1=!joined(nj,n2,a,c), f2=!joined(nj,n3,a,d);
        if(f1&&f2) cnt[0]++; else if(f1||f2) cnt[1]++; else {
            cnt[2]++;
            // deeply locked: both chain-rotation neighbours locked
            int save[N]; int deep=1;
            getchain(n1,b,d); int L=chlen; memcpy(save,chainlist,sizeof(int)*L);
            for(int i=0;i<L;i++) col[save[i]]= col[save[i]]==b?d:b;
            if(!locked_at()) deep=0;
            for(int i=0;i<L;i++) col[save[i]]= col[save[i]]==b?d:b;
            if(deep){
                getchain(n4,b,c); L=chlen; memcpy(save,chainlist,sizeof(int)*L);
                for(int i=0;i<L;i++) col[save[i]]= col[save[i]]==b?c:b;
                if(!locked_at()) deep=0;
                for(int i=0;i<L;i++) col[save[i]]= col[save[i]]==b?c:b;
            }
            if(deep) cnt[3]++;
        }
    } else {
        // good: ring (a,b,c,b,c) from n_u, colour d absent. pairs of equal ring vertices: (n_{u+1},n_{u+3}) colour b, (n_{u+2},n_{u+4}) colour c
        int rc[5]; for(int i=0;i<5;i++) rc[i]=col[ring[i]];
        int used=0; for(int i=0;i<5;i++) used|=1<<rc[i];
        int dd=__builtin_ctz((~used)&15);
        int u=-1; for(int i=0;i<5;i++){int same=0; for(int k=0;k<5;k++) if(k!=i&&rc[k]==rc[i]) same=1; if(!same) u=i;}
        int k=0;
        k+=joined(ring[(u+1)%5],ring[(u+3)%5],rc[(u+1)%5],dd);
        k+=joined(ring[(u+2)%5],ring[(u+4)%5],rc[(u+2)%5],dd);
        cnt[4+k]++;
    }
}
static void dfs(int i){
    if(limit && total>=limit) return;
    if(i==n-1){ total++; classify(); return; }
    int x=order[i]; int forb=0;
    for(int k=0;k<adjn[x];k++){int w=adj[x][k]; if(w&&col[w]>=0) forb|=1<<col[w];}
    for(int c=0;c<4;c++) if(!(forb&(1<<c))){ col[x]=c; dfs(i+1); }
    col[x]=-1;
}
int main(int argc,char**argv){
    FILE*f=fopen(argv[1],"r"); char line[4096]; if(argc>2) limit=strtoull(argv[2],0,10);
    while(fgets(line,sizeof line,f)){ int x,y;
        if(line[0]=='V') sscanf(line+1,"%d",&n);
        else if(line[0]=='E'&&sscanf(line+1,"%d %d",&x,&y)==2){adj[x][adjn[x]++]=y;adj[y][adjn[y]++]=x;}
    }
    // order: start with triangle 1,2,t (t common neighbour, not 0), then greedy most-coloured-neighbours
    int t=-1; for(int i=0;i<adjn[1]&&t<0;i++){int w=adj[1][i]; if(w&&w!=2) for(int k=0;k<adjn[2];k++) if(adj[2][k]==w) t=w;}
    for(int i=0;i<n;i++){col[i]=-1;pos[i]=-1;}
    int done[N]={0}; done[0]=1; order[0]=1;order[1]=2;order[2]=t; done[1]=done[2]=done[t]=1;
    for(int i=3;i<n-1;i++){int best=-1,bs=-1; for(int x=1;x<n;x++) if(!done[x]){int s=0; for(int k=0;k<adjn[x];k++) if(done[adj[x][k]]&&adj[x][k]) s++; if(s>bs){bs=s;best=x;}} order[i]=best;done[best]=1;}
    col[1]=0;col[2]=1;col[t]=2;
    // fixed triangle: every colouring up to names is counted once
    { int i=3; dfs(i); }
    printf("total %llu%s\nA %llu B %llu C %llu Cd %llu | G0 %llu G1 %llu G2 %llu\n",total,(limit&&total>=limit)?" (LIMIT)":"",cnt[0],cnt[1],cnt[2],cnt[3],cnt[4],cnt[5],cnt[6]);
    return 0;
}
