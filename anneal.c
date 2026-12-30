#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 220
int n; int aps[MAXN*MAXN][3]; int nap;
int posap[MAXN][MAXN*2]; int poscnt[MAXN];
int x[MAXN];
int mono(int i){int a=aps[i][0],b=aps[i][1],c=aps[i][2];return x[a]==x[b]&&x[a]==x[c];}
int total(){int s=0;for(int i=0;i<nap;i++)s+=mono(i);return s;}
unsigned long long rngstate;
unsigned rnd(){rngstate^=rngstate<<13;rngstate^=rngstate>>7;rngstate^=rngstate<<17;return (unsigned)(rngstate>>32);}
int main(int argc,char**argv){
 int n0=atoi(argv[1]),n1=atoi(argv[2]); long iters=atol(argv[3]);
 int blocks[]={28,6,28,37,59,116,116,59,37,28,6,28};int cum[12],s=0;
 for(int i=0;i<12;i++){s+=blocks[i];cum[i]=s;}
 for(n=n0;n<=n1;n++){
  nap=0;memset(poscnt,0,sizeof(poscnt));
  for(int d=1;2*d<n;d++)for(int a=0;a+2*d<n;a++){aps[nap][0]=a;aps[nap][1]=a+d;aps[nap][2]=a+2*d;
    for(int k=0;k<3;k++){int p=aps[nap][k];posap[p][poscnt[p]++]=nap;}nap++;}
  int best=1e9;int bx[MAXN];
  for(int restart=0;restart<8;restart++){
   rngstate=88172645463325252ULL^(unsigned long long)(n*1000+restart*7919);
   int prev=0;
   for(int i=0;i<12;i++){int b=(cum[i]*n+274)/548;for(int j=prev;j<b;j++)x[j]=i%2;prev=b;}
   if(restart>0)for(int j=0;j<n;j++)if(rnd()%100<restart*3)x[j]^=1;
   int cur=total();
   for(long it=0;it<iters;it++){
     double T=1.2*pow(0.02/1.2,(double)it/iters);
     int p=rnd()%n;int before=0,after=0;
     for(int k=0;k<poscnt[p];k++)before+=mono(posap[p][k]);
     x[p]^=1;
     for(int k=0;k<poscnt[p];k++)after+=mono(posap[p][k]);
     int delta=after-before;
     if(delta<=0||(double)(rnd()%1000000)/1000000.0<exp(-delta/T)){cur+=delta;}
     else x[p]^=1;
   }
   // greedy polish
   int improved=1;
   while(improved){improved=0;for(int p=0;p<n;p++){int before=0,after=0;
     for(int k=0;k<poscnt[p];k++)before+=mono(posap[p][k]);x[p]^=1;
     for(int k=0;k<poscnt[p];k++)after+=mono(posap[p][k]);
     if(after<before){cur+=after-before;improved=1;}else x[p]^=1;}}
   if(cur<best){best=cur;memcpy(bx,x,sizeof(x));}
  }
  printf("%d %d ",n,best);for(int j=0;j<n;j++)printf("%d",bx[j]);printf("\n");fflush(stdout);
 }
 return 0;
}
