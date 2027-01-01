// Ajusta una tabla «signo -> letra» a la copia de los signos, comparando con castellano del siglo XVII (Quijote).
// Uso: buscar_tabla corpus.txt cifra.txt semilla reinicios pasos penal [usar_espacios]
// Cambio para CartasMendoza1579: una ficha "=x" es la letra x en claro (fija; no se mueve).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define A 27
static float *P5; static uint64_t s; 
static double rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)*(1.0/9007199254740992.0);}
static int c1[A],c2[A*A],c3[A*A*A],*c4,*c5;
static int nx[65536],n=0; static char name[64][8]; static int K=0; static int txt[4096],T=0;
static int key[64]; static int fixd[64];
static double score(){ // -1 hueco, -2 espacio
  double r=0;int c=0;int ctx=0;int broke=0; // ctx: 4 letras en base 27
  for(int i=0;i<T;i++){int v;if(txt[i]==-1){broke=1;ctx=0;continue;} v=txt[i]==-2?0:key[txt[i]];
    if(broke){ctx=v;broke=0;if(v==0)ctx=0;continue;}
    r+=P5[ctx*A+v];ctx=(ctx*A+v)%(A*A*A*A);}
  return r;}
int main(int ac,char**av){
  FILE*f=fopen(av[1],"r");c4=calloc(A*A*A*A,4);c5=calloc(A*A*A*A*A,4);P5=malloc(sizeof(float)*A*A*A*A*A);
  int ch,h[5]={0};long N=0;
  while((ch=fgetc(f))!=EOF){int v=ch==' '?0:ch-'a'+1;if(v<0||v>26)continue;h[0]=h[1];h[1]=h[2];h[2]=h[3];h[3]=h[4];h[4]=v;N++;
    c1[v]++;c2[h[3]*A+v]++;c3[(h[2]*A+h[3])*A+v]++;int q=((h[1]*A+h[2])*A+h[3])*A+v;c4[q]++;c5[(h[0]*A*A*A+(h[1]*A*A+h[2]*A+h[3]))*A+v]++;}
  fclose(f);
  for(int a=0;a<A*A*A*A;a++){int b3=a%(A*A*A),b2=a%(A*A),b1=a%A;long s4=0,s3=0,s2=0,s1=0;int d4=0,d3=0,d2=0;
    for(int v=0;v<A;v++){int x=c5[a*A+v];s4+=x;d4+=x>0;x=c4[b3*A+v];s3+=x;d3+=x>0;x=c3[b2*A+v];s2+=x;d2+=x>0;s1+=c2[b1*A+v];}
    for(int v=0;v<A;v++){double p=(c1[v]+1.0)/(N+A);p=(c2[b1*A+v]+10*p)/(s1+10);p=(c3[b2*A+v]+(d2+1)*p)/(s2+d2+1);p=(c4[b3*A+v]+(d3+1)*p)/(s3+d3+1);p=(c5[a*A+v]+(d4+1)*p)/(s4+d4+1);P5[a*A+v]=log2(p);}}
  f=fopen(av[2],"r");char line[2000];int sp=ac>7?atoi(av[7]):1;txt[T++]=-2;
  while(fgets(line,2000,f)){if(line[0]=='#')continue;char*p=strtok(line," \n");p=strtok(0," \n");int first=1;
    while(p){if(!strcmp(p,"/")){if(sp&&txt[T-1]!=-2)txt[T++]=-2;}else if(!strcmp(p,"??")||p[0]=='N')txt[T++]=-1;else{int k;for(k=0;k<K;k++)if(!strcmp(name[k],p))break;if(k==K){strcpy(name[K],p);fixd[K]=(p[0]=='=')?(p[1]-'a'+1):0;K++;}txt[T++]=k;}p=strtok(0," \n");}
    // fin de renglon: la palabra puede seguir; se trata como corte sin espacio
    txt[T++]=-3;}
  fclose(f);
  int fl=getenv("FL")?atoi(getenv("FL")):1; // 1: fin de renglon = espacio
  int t2=0;for(int i=0;i<T;i++){if(txt[i]==-3){if(fl)txt[t2++]=-2;}else txt[t2++]=txt[i];}T=t2;
  s=strtoull(av[3],0,10)*0x9E3779B97F4A7C15ULL|1;int R=atoi(av[4]);long S=atol(av[5]);double pen=atof(av[6]);
  double fr[A];long nl=0;for(int v=1;v<A;v++)nl+=c1[v];for(int v=1;v<A;v++)fr[v]=(double)c1[v]/nl;
  for(int r=0;r<R;r++){int u[A]={0};for(int k=0;k<K;k++){if(fixd[k]){key[k]=fixd[k];continue;}int v;do v=1+(int)(rnd()*26);while(fr[v]<0.0005);key[k]=v;u[v]++;}
    #define PK(x) 0
    double pr=0;for(int v=1;v<A;v++)for(int j=1;j<u[v];j++)pr-=pen*j*(0.05/(fr[v]+0.02));
    double cur=score()+pr,best=cur;int bk[64];memcpy(bk,key,sizeof key);
    for(long i=0;i<S;i++){double t=6.0*pow(0.35/6.0,(double)i/S);int ok[64];memcpy(ok,key,sizeof key);int k;do k=(int)(rnd()*K);while(fixd[k]);
      if(rnd()<0.6){int v;do v=1+(int)(rnd()*26);while(fr[v]<0.0005);key[k]=v;}else{int j;do j=(int)(rnd()*K);while(fixd[j]);int z=key[k];key[k]=key[j];key[j]=z;}
      memset(u,0,sizeof u);for(int q=0;q<K;q++)if(!fixd[q])u[key[q]]++;pr=0;for(int v=1;v<A;v++)for(int j=1;j<u[v];j++)pr-=pen*j*(0.05/(fr[v]+0.02));
      double nw=score()+pr;if(nw>=cur||rnd()<exp((nw-cur)/t)){cur=nw;if(nw>best){best=nw;memcpy(bk,key,sizeof key);}}else memcpy(key,ok,sizeof key);}
    memcpy(key,bk,sizeof key);printf("%.2f\t",best);for(int i=0;i<T;i++)putchar(txt[i]==-1?'_':txt[i]==-2?' ':'a'+key[txt[i]]-1);printf("\t");for(int k=0;k<K;k++)printf("%s=%c ",name[k],'a'+key[k]-1);printf("\n");fflush(stdout);}
}
