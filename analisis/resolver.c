// Busca una tabla «signo -> letra» (varios signos por letra, sin espacios) para la copia,
// comparando con castellano escrito (Quijote, sin espacios), con recocido simulado.
// Estudio lingüístico de unas cartas de 1578-1579: solo lee la copia de los signos.
//
// Uso: [LAM=peso] resolver corpus.txt cifra.txt semilla reinicios pasos [t0 t1]
//   LAM: peso de una penalización chi-cuadrado de las frecuencias de letras (evita «lalala»).
//   cifra.txt: una línea por renglón: «etiqueta ficha ficha ...»; «??» corta; «=x» es la letra x en claro.
// Salida, una línea por reinicio: puntos/letra, lectura, tabla.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define A 26
#define N5 (A*A*A*A*A)
static float *P5;               // log2 P(letra | 4 anteriores)
static float P1[A];
static uint64_t rs;
static double rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)*(1.0/9007199254740992.0);}
static char name[128][12]; static int K=0, fixd[128];
static int txt[20000], T=0;      // -1 = corte
static int key[128]; static double lam=0.0, fr0[A]; static int Lc=0;
static double score(void){
  double r=0; int ctx=0, len=0;
  for(int i=0;i<T;i++){
    if(txt[i]<0){len=0;ctx=0;continue;}
    int v=key[txt[i]];
    if(len>=4) r+=P5[ctx*A+v];
    ctx=(ctx*A+v)%(A*A*A*A); len++;
  }
  if(lam>0){ int cnt[A]={0}; for(int i=0;i<T;i++) if(txt[i]>=0) cnt[key[txt[i]]]++;
    double chi=0; for(int v=0;v<A;v++){ double e=Lc*fr0[v]+0.5; chi+=(cnt[v]-e)*(cnt[v]-e)/e; }
    r-=lam*chi; }
  return r;
}
int main(int ac,char**av){
  if(ac<6){fprintf(stderr,"uso: resolver corpus cifra semilla reinicios pasos [t0 t1]\n");return 1;}
  // modelo
  FILE*f=fopen(av[1],"r"); if(!f){perror("corpus");return 1;}
  int *c5=calloc(N5,4), *c4=calloc(A*A*A*A,4), *c3=calloc(A*A*A,4), *c2=calloc(A*A,4), c1[A]={0};
  int h[5]={0}, ch; long n=0;
  while((ch=fgetc(f))!=EOF){ if(ch<'a'||ch>'z') continue; int v=ch-'a';
    h[0]=h[1];h[1]=h[2];h[2]=h[3];h[3]=h[4];h[4]=v; n++;
    c1[v]++; if(n>=2)c2[h[3]*A+v]++; if(n>=3)c3[(h[2]*A+h[3])*A+v]++;
    if(n>=4)c4[((h[1]*A+h[2])*A+h[3])*A+v]++; if(n>=5)c5[(((h[0]*A+h[1])*A+h[2])*A+h[3])*A+v]++; }
  fclose(f);
  P5=malloc(sizeof(float)*N5);
  for(int v=0;v<A;v++)P1[v]=log2((c1[v]+1.0)/(n+A));
  for(int a=0;a<A*A*A*A;a++){
    int b3=a%(A*A*A), b2=a%(A*A), b1=a%A; long s4=0,s3=0,s2=0,s1=0; int d4=0,d3=0,d2=0;
    for(int v=0;v<A;v++){ int x=c5[a*A+v]; s4+=x; d4+=x>0; x=c4[b3*A+v]; s3+=x; d3+=x>0; x=c3[b2*A+v]; s2+=x; d2+=x>0; s1+=c2[b1*A+v]; }
    for(int v=0;v<A;v++){ double p=(c1[v]+1.0)/(n+A);
      p=(c2[b1*A+v]+10*p)/(s1+10); p=(c3[b2*A+v]+(d2+1)*p)/(s2+d2+1);
      p=(c4[b3*A+v]+(d3+1)*p)/(s3+d3+1); p=(c5[a*A+v]+(d4+1)*p)/(s4+d4+1);
      P5[a*A+v]=(float)log2(p); } }
  // cifra
  f=fopen(av[2],"r"); if(!f){perror("cifra");return 1;}
  char line[8000];
  while(fgets(line,sizeof line,f)){
    if(line[0]=='#')continue;
    char*p=strtok(line," \t\n"); p=strtok(0," \t\n");
    while(p){
      if(!strcmp(p,"??")) txt[T++]=-1;
      else { int k; for(k=0;k<K;k++) if(!strcmp(name[k],p)) break;
        if(k==K){ strncpy(name[K],p,11); fixd[K]=(p[0]=='=')?(p[1]-'a')+1:0; K++; }
        txt[T++]=k; }
      p=strtok(0," \t\n");
    }
    txt[T++]=-2; // fin de renglón: la palabra sigue (no corta)
  }
  fclose(f);
  { int t2=0; for(int i=0;i<T;i++) if(txt[i]!=-2) txt[t2++]=txt[i]; T=t2; }
  int L=0; for(int i=0;i<T;i++) if(txt[i]>=0) L++;
  rs=strtoull(av[3],0,10)*0x9E3779B97F4A7C15ULL|1;
  int R=atoi(av[4]); long S=atol(av[5]);
  double t0=ac>6?atof(av[6]):60.0, t1=ac>7?atof(av[7]):0.5;
  lam=getenv("LAM")?atof(getenv("LAM")):0.0;
  double fr[A]; for(int v=0;v<A;v++){ fr[v]=(double)c1[v]/n; fr0[v]=fr[v]; }
  Lc=L;
  double cum[A]; { double s=0; for(int v=0;v<A;v++){ s+=fr[v]; cum[v]=s; } }
  #define DRAW() ({ double u_=rnd(); int v_=0; while(v_<A-1 && cum[v_]<u_) v_++; v_; })
  int nfree=0; for(int k=0;k<K;k++) if(!fixd[k]) nfree++;
  if(nfree<2) S=0; // todo fijo: solo puntúa
  for(int r=0;r<R;r++){
    for(int k=0;k<K;k++) key[k]= fixd[k]? fixd[k]-1 : DRAW();
    double cur=score(), best=cur; int bk[128]; memcpy(bk,key,sizeof key);
    for(long i=0;i<S;i++){
      double t=t0*pow(t1/t0,(double)i/S);
      int k; do k=(int)(rnd()*K); while(fixd[k]);
      int old=key[k], j=-1, oj=0;
      if(rnd()<0.8){ int v; do v=DRAW(); while(v==old); key[k]=v; }
      else { do j=(int)(rnd()*K); while(fixd[j]||j==k); oj=key[j]; key[j]=old; key[k]=oj; }
      double nw=score();
      if(nw>=cur || rnd()<exp((nw-cur)/t)){ cur=nw; if(nw>best){best=nw; memcpy(bk,key,sizeof key);} }
      else { key[k]=old; if(j>=0) key[j]=oj; }
    }
    memcpy(key,bk,sizeof key);
    { double l0=lam; lam=0; double ng=score(); lam=l0; printf("%.4f\t%.4f\t",best/L,ng/L); }
    for(int i=0;i<T;i++) putchar(txt[i]<0?'_':'a'+key[txt[i]]);
    printf("\t"); for(int k=0;k<K;k++) printf("%s=%c ",name[k],'a'+key[k]); printf("\n"); fflush(stdout);
  }
  return 0;
}
