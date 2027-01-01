/*
 * bfacf_wl.c  --  number of simple-cubic lattice polygons of a FIXED knot type,
 * as a function of length n, by BFACF moves with Wang-Landau (1/t) weights,
 * followed by a fixed-weight (multicanonical) production run.
 *
 * BFACF moves sweep an empty unit plaquette, so they never change the knot
 * type, and they are irreducible on polygons of a fixed knot type in the SC
 * lattice (Janse van Rensburg & Whittington 1991).  With target weight
 * pi(w) ∝ 1/g(n(w)) the histogram over n is flat when g(n) ∝ p_n(K), the
 * number of polygons (up to translation) of length n and knot type K.
 *
 * Proposal: pick an edge uniformly (prob 1/n), pick one of the 4 unit vectors
 * perpendicular to it.  The reverse of every move is proposed with prob
 * 1/(4 n'), so the acceptance is  min(1, g(n)/g(n') * n/n').
 *
 * usage:
 *   bfacf_wl <init.xyz> <nlo> <nhi> <seed> <out_prefix> [wl_lnf_stop] [prod_sweeps] [lng_in]
 *     init.xyz : closed polygon, one "x y z" per line, unit steps, last->first is a unit step
 *     nlo,nhi  : even lengths; moves leaving [nlo,nhi] are rejected
 *     wl_lnf_stop : stop the WL phase when ln f falls below this (default 1e-6)
 *     prod_sweeps : production moves = prod_sweeps * (number of bins) * 1e6 (default 1)
 *     lng_in   : optional file "n lng" to start from (skips WL if wl_lnf_stop<0)
 * output:
 *   <out_prefix>.lng   lines "n lng_wl H_prod lnZ" with lnZ = lng_wl + ln H_prod (arbitrary constant)
 *   <out_prefix>.xyz   final conformation
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

/* ---------- RNG: xoshiro256** ---------- */
static uint64_t s_[4];
static inline uint64_t rotl(uint64_t x, int k){ return (x<<k)|(x>>(64-k)); }
static inline uint64_t rng(void){
    uint64_t r = rotl(s_[1]*5,7)*9, t = s_[1]<<17;
    s_[2]^=s_[0]; s_[3]^=s_[1]; s_[1]^=s_[2]; s_[0]^=s_[3]; s_[2]^=t; s_[3]=rotl(s_[3],45);
    return r;
}
static void seed_rng(uint64_t seed){
    for(int i=0;i<4;i++){ seed += 0x9E3779B97F4A7C15ULL; uint64_t z=seed;
        z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; s_[i]=z^(z>>31); }
}
static inline double urand(void){ return (rng()>>11)*(1.0/9007199254740992.0); }
static inline uint32_t irand(uint32_t m){ return (uint32_t)(((rng()>>32)*(uint64_t)m)>>32); }

/* ---------- polygon: linked nodes + active list + hash of sites ---------- */
#define MASK21 0x1FFFFFULL
static inline uint64_t key3(int x,int y,int z){
    return ((uint64_t)x&MASK21) | (((uint64_t)y&MASK21)<<21) | (((uint64_t)z&MASK21)<<42) | (1ULL<<63);
}
static int MAXN;              /* node capacity */
static int *X,*Y,*Z,*NX,*PV,*AIDX;
static int *ACT; static int nact;
static int *FREE; static int nfree;
static uint64_t *HK; static int *HV; static uint64_t HMASK;

static inline uint64_t hh(uint64_t k){ k^=k>>33; k*=0xff51afd7ed558ccdULL; k^=k>>33; return k; }
static inline int hfind(uint64_t k){
    uint64_t i=hh(k)&HMASK;
    while(HK[i]){ if(HK[i]==k) return HV[i]; i=(i+1)&HMASK; }
    return -1;
}
static inline void hins(uint64_t k,int v){
    uint64_t i=hh(k)&HMASK;
    while(HK[i]) i=(i+1)&HMASK;
    HK[i]=k; HV[i]=v;
}
static inline void hdel(uint64_t k){
    uint64_t i=hh(k)&HMASK;
    while(HK[i]!=k){ if(!HK[i]){ fprintf(stderr,"hdel: missing key\n"); exit(3);} i=(i+1)&HMASK; }
    /* backward-shift deletion for linear probing */
    uint64_t j=i;
    for(;;){
        j=(j+1)&HMASK;
        if(!HK[j]) break;
        uint64_t h=hh(HK[j])&HMASK;
        /* can the entry at j move to i?  yes iff h is not cyclically in (i, j] */
        int move = (i<=j) ? (h<=i || h>j) : (h<=i && h>j);
        if(move){ HK[i]=HK[j]; HV[i]=HV[j]; i=j; }
    }
    HK[i]=0;
}
static inline int newnode(int x,int y,int z){
    if(!nfree){ fprintf(stderr,"node pool exhausted\n"); exit(3); }
    int u=FREE[--nfree]; X[u]=x; Y[u]=y; Z[u]=z;
    AIDX[u]=nact; ACT[nact++]=u; hins(key3(x,y,z),u); return u;
}
static inline void delnode(int u){
    hdel(key3(X[u],Y[u],Z[u]));
    int i=AIDX[u], last=ACT[--nact]; ACT[i]=last; AIDX[last]=i;
    FREE[nfree++]=u;
}
static inline void movenode(int u,int x,int y,int z){
    hdel(key3(X[u],Y[u],Z[u])); X[u]=x; Y[u]=y; Z[u]=z; hins(key3(x,y,z),u);
}

static const int PERP[3][4][3]={
    {{0,1,0},{0,-1,0},{0,0,1},{0,0,-1}},
    {{1,0,0},{-1,0,0},{0,0,1},{0,0,-1}},
    {{1,0,0},{-1,0,0},{0,1,0},{0,-1,0}} };

/* ---------- weights ---------- */
static int NLO,NHI,NB;            /* bins: n = NLO + 2*b */
static double *LNG; static double *H;
static inline int bin(int n){ return (n-NLO)>>1; }

static int changed;  /* set by attempt() when the conformation changed */
static double SHRINKQ=0.01;
static int GROW;     /* pre-phase: +1 accept every +2 and reject every -2; -1 the reverse; weights ignored */
/* one attempted move; returns new length */
static inline int attempt(void){
    changed=0;
    int n=nact;
    int u=ACT[irand(n)], v=NX[u];
    int ex=X[v]-X[u], ey=Y[v]-Y[u];
    int ax = ex?0:(ey?1:2);
    const int *d=PERP[ax][irand(4)];
    int ux=X[u]+d[0], uy=Y[u]+d[1], uz=Z[u]+d[2];
    int vx=X[v]+d[0], vy=Y[v]+d[1], vz=Z[v]+d[2];
    int p=PV[u], w=NX[v];
    int pis = (X[p]==ux && Y[p]==uy && Z[p]==uz);
    int wis = (X[w]==vx && Y[w]==vy && Z[w]==vz);
    if(pis && wis){                       /* -2 : p->u->v->w  becomes p->w */
        int nn=n-2; if(GROW>0 || nn<NLO) return n;
        if(!GROW){
            double a = LNG[bin(n)]-LNG[bin(nn)] + log((double)n/nn);
            if(a<0 && urand()>=exp(a)) return n;
        }
        NX[p]=w; PV[w]=p; delnode(u); delnode(v); changed=1; return nn;
    } else if(pis){                       /* 0 : p->u->v becomes p->v'->v */
        if(hfind(key3(vx,vy,vz))>=0) return n;
        movenode(u,vx,vy,vz); changed=1; return n;
    } else if(wis){                       /* 0 : u->v->w becomes u->u'->w */
        if(hfind(key3(ux,uy,uz))>=0) return n;
        movenode(v,ux,uy,uz); changed=1; return n;
    } else {                              /* +2 : u->v becomes u->u'->v'->v */
        int nn=n+2; if(nn>NHI || (GROW<0 && urand()>=SHRINKQ)) return n;  /* shrink: rare +2 to leave jammed shapes */
        if(hfind(key3(ux,uy,uz))>=0 || hfind(key3(vx,vy,vz))>=0) return n;
        if(!GROW){
            double a = LNG[bin(n)]-LNG[bin(nn)] + log((double)n/nn);
            if(a<0 && urand()>=exp(a)) return n;
        }
        int a1=newnode(ux,uy,uz), a2=newnode(vx,vy,vz);
        NX[u]=a1; PV[a1]=u; NX[a1]=a2; PV[a2]=a1; NX[a2]=v; PV[v]=a2;
        changed=1; return nn;
    }
}

/* key of the conformation up to translation: order-independent sum of mixed site keys */
static uint64_t conf_key(void){
    int mx=1<<30,my=1<<30,mz=1<<30;
    for(int i=0;i<nact;i++){ int u=ACT[i]; if(X[u]<mx)mx=X[u]; if(Y[u]<my)my=Y[u]; if(Z[u]<mz)mz=Z[u]; }
    uint64_t k=0;
    for(int i=0;i<nact;i++){ int u=ACT[i]; uint64_t q=key3(X[u]-mx,Y[u]-my,Z[u]-mz); q^=q>>31; q*=0x9E3779B97F4A7C15ULL; q^=q>>29; q*=0xBF58476D1CE4E5B9ULL; q^=q>>32; k+=q; }
    return k|1;
}
/* set of keys seen at n = NLO */
static uint64_t *SK; static uint64_t SMASK, nseen;
static int seen_insert(uint64_t k){
    uint64_t i=hh(k)&SMASK;
    while(SK[i]){ if(SK[i]==k) return 0; i=(i+1)&SMASK; }
    SK[i]=k; nseen++;
    if(nseen*2>SMASK){ fprintf(stderr,"seen table full\n"); exit(5); }
    return 1;
}

static void check_polygon(void){
    int u=ACT[0], c=0;
    do{ int v=NX[u];
        int dd=abs(X[v]-X[u])+abs(Y[v]-Y[u])+abs(Z[v]-Z[u]);
        if(dd!=1 || PV[v]!=u){ fprintf(stderr,"broken polygon\n"); exit(4); }
        if(hfind(key3(X[u],Y[u],Z[u]))!=u){ fprintf(stderr,"hash mismatch\n"); exit(4); }
        u=v; c++; } while(u!=ACT[0] && c<=nact);
    if(c!=nact){ fprintf(stderr,"cycle length %d != n %d\n",c,nact); exit(4); }
}

static void write_xyz(const char *fn){
    FILE *f=fopen(fn,"w"); int u=ACT[0];
    do{ fprintf(f,"%d %d %d\n",X[u],Y[u],Z[u]); u=NX[u]; } while(u!=ACT[0]);
    fclose(f);
}

int main(int argc,char **argv){
    if(argc<6){ fprintf(stderr,"usage: %s init.xyz nlo nhi seed out_prefix [wl_lnf_stop] [prod_sweeps] [lng_in]\n",argv[0]); return 1; }
    NLO=atoi(argv[2]); NHI=atoi(argv[3]); uint64_t seed=strtoull(argv[4],0,10);
    const char *out=argv[5];
    double lnf_stop = argc>6 ? atof(argv[6]) : 1e-6;
    double prod = argc>7 ? atof(argv[7]) : 1.0;
    if((NLO&1)||(NHI&1)||NHI<NLO){ fprintf(stderr,"nlo,nhi must be even, nlo<=nhi\n"); return 1; }
    NB=(NHI-NLO)/2+1;
    seed_rng(seed);

    int dump_at = getenv("DUMP_AT") ? atoi(getenv("DUMP_AT")) : 0;
    if(getenv("SHRINKQ")) SHRINKQ=atof(getenv("SHRINKQ"));
    int ninit=0;
    { FILE *c=fopen(argv[1],"r"); if(!c){ perror("init"); return 1; }
      int a,b,e; while(fscanf(c,"%d %d %d",&a,&b,&e)==3) ninit++; fclose(c); }
    MAXN = (ninit>NHI ? ninit : NHI)+8;
    X=malloc(MAXN*sizeof(int)); Y=malloc(MAXN*sizeof(int)); Z=malloc(MAXN*sizeof(int));
    NX=malloc(MAXN*sizeof(int)); PV=malloc(MAXN*sizeof(int)); AIDX=malloc(MAXN*sizeof(int));
    ACT=malloc(MAXN*sizeof(int)); FREE=malloc(MAXN*sizeof(int));
    nfree=0; for(int i=MAXN-1;i>=0;i--) FREE[nfree++]=i;
    uint64_t hs=1; while(hs<(uint64_t)MAXN*4) hs<<=1; HMASK=hs-1;
    HK=calloc(hs,sizeof(uint64_t)); HV=malloc(hs*sizeof(int));
    LNG=calloc(NB,sizeof(double)); H=calloc(NB,sizeof(double));

    /* read initial polygon */
    FILE *f=fopen(argv[1],"r"); if(!f){ perror("init"); return 1; }
    int x,y,z,first=-1,prev=-1;
    while(fscanf(f,"%d %d %d",&x,&y,&z)==3){
        if(hfind(key3(x,y,z))>=0){ fprintf(stderr,"init: repeated site\n"); return 1; }
        int u=newnode(x,y,z);
        if(prev>=0){ NX[prev]=u; PV[u]=prev; } else first=u;
        prev=u;
    }
    fclose(f);
    NX[prev]=first; PV[first]=prev;
    check_polygon();
    int n=nact;
    if(n>NHI){   /* shrink into the window */
        GROW=-1; uint64_t k=0, cap=(uint64_t)2e10;
        while(nact>NLO+2*((NHI-NLO)/4) && k<cap) { attempt(); k++; }
        GROW=0; n=nact;
        if(n>NHI){ fprintf(stderr,"could not shrink below nhi %d (n=%d after %.3g moves)\n",NHI,n,(double)k); return 1; }
        fprintf(stderr,"shrank to n=%d in %.3g moves\n",n,(double)k);
    }
    if(n<NLO){   /* grow into the window, then relax with neutral moves at the bottom */
        GROW=1; uint64_t k=0;
        while(nact<NLO+2*((NHI-NLO)/4)) { attempt(); k++; }
        GROW=0; n=nact;
        fprintf(stderr,"grew to n=%d in %.3g moves\n",n,(double)k);
    }
    fprintf(stderr,"init n=%d bins=%d\n",n,NB);

    if(argc>8){
        FILE *g=fopen(argv[8],"r"); int nn; double l;
        while(fscanf(g,"%d %lf%*[^\n]",&nn,&l)==2) if(nn>=NLO&&nn<=NHI&&!(nn&1)) LNG[bin(nn)]=l;
        fclose(g);
    }

    /* ---- phase 1: Wang-Landau with 1/t tail (Belardinelli-Pereyra) ---- */
    if(lnf_stop>0){
        double lnf=1.0; int stage=0; int one_over_t=0;
        uint64_t t=0; const uint64_t chunk=1000000;
        while(lnf>lnf_stop){
            for(uint64_t k=0;k<chunk;k++){
                n=attempt(); int b=bin(n); LNG[b]+=lnf; H[b]+=1.0;
                if(dump_at && n<=dump_at){ char fn2[512]; snprintf(fn2,sizeof fn2,"%s.short.xyz",out);
                    write_xyz(fn2); fprintf(stderr,"wrote %s at n=%d\n",fn2,n); return 0; }
            }
            t+=chunk;
            if(one_over_t){ lnf=(double)NB/(double)t; if(lnf>0.5) lnf=0.5; continue; }
            /* flatness over all bins */
            double mn=1e300,sm=0; for(int b=0;b<NB;b++){ sm+=H[b]; if(H[b]<mn) mn=H[b]; }
            double mean=sm/NB;
            if(mn>0.8*mean){
                lnf*=0.5; stage++; memset(H,0,NB*sizeof(double));
                fprintf(stderr,"WL stage %d lnf=%.3g t=%.3g n=%d\n",stage,lnf,(double)t,n);
                if(lnf < (double)NB/(double)t){ one_over_t=1; fprintf(stderr,"switch to 1/t at t=%.3g\n",(double)t); }
            }
        }
        fprintf(stderr,"WL done t=%.3g\n",(double)t);
        check_polygon();
    }

    /* ---- phase 2: fixed weights, histogram ---- */
    memset(H,0,NB*sizeof(double));
    uint64_t tot=(uint64_t)(prod*NB*1e6);
    const char *rec=getenv("RECORD_MIN");   /* RECORD_MIN=<file>: count distinct conformations at n=NLO */
    FILE *rf=0; uint64_t visits=0;
    if(rec){ rf=fopen(rec,"w"); uint64_t ss=1ULL<<22; SK=calloc(ss,sizeof(uint64_t)); SMASK=ss-1; nseen=0;
             fprintf(rf,"# moves visits_changed_at_nlo distinct\n"); }
    for(uint64_t k=0;k<tot;k++){
        n=attempt(); H[bin(n)]+=1.0;
        if(rf && n==NLO && changed){ visits++; seen_insert(conf_key());
            if((visits & (visits-1))==0) fprintf(rf,"%llu %llu %llu\n",(unsigned long long)k,(unsigned long long)visits,(unsigned long long)nseen); }
    }
    if(rf){ fprintf(rf,"%llu %llu %llu\n",(unsigned long long)tot,(unsigned long long)visits,(unsigned long long)nseen); fclose(rf); }
    check_polygon();

    char fn[1024];
    snprintf(fn,sizeof fn,"%s.lng",out);
    FILE *o=fopen(fn,"w");
    fprintf(o,"# n lng_wl H_prod lnZ   (init n=%d, seed=%llu, prod moves=%.3g)\n",nact,(unsigned long long)seed,(double)tot);
    for(int b=0;b<NB;b++){
        int nn=NLO+2*b;
        fprintf(o,"%d %.10f %.0f %.10f\n",nn,LNG[b],H[b], H[b]>0 ? LNG[b]+log(H[b]) : NAN);
    }
    fclose(o);
    snprintf(fn,sizeof fn,"%s.xyz",out); write_xyz(fn);
    return 0;
}
