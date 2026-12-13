// Tidal dawn. Analytical sphere, inclined ring plane, fractal mountain ridges and a wind-driven reflection.
// clang++ -std=c++17 -O3 -ffast-math -pthread tide.cpp -o tide
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <algorithm>
#include <cmath>
#include <vector>
#include <thread>
using namespace std;
struct RGB{
 float r,g,b;
 RGB operator+(RGB a)const{return {r+a.r,g+a.g,b+a.b};}
 RGB operator*(float a)const{return {r*a,g*a,b*a};}
};
float sat(float x){return max(0.f,min(1.f,x));}
float sm(float x){x=sat(x);return x*x*(3-2*x);}
RGB lerp(RGB a,RGB b,float x){x=sat(x);return a*(1-x)+b*x;}
float hash2(int ix,int iy){
 uint32_t n=uint32_t(ix)*43185721u+uint32_t(iy)*3290477u;
 n=(n^(n>>16))*0x7feb352du;n=(n^(n>>15))*0x846ca68bu;return float(n^(n>>16))/4294967296.f;
}
float noise(float a,float b){
 int x=int(floorf(a)),y=int(floorf(b));float tx=sm(a-x),ty=sm(b-y);
 return ((1-tx)*hash2(x,y)+tx*hash2(x+1,y))*(1-ty)+((1-tx)*hash2(x,y+1)+tx*hash2(x+1,y+1))*ty;
}
float fb(float x,float y,int oct=5,float h=.51){
 float p=0,f=.5;
 for(int j=0;j<oct;j++){
  p+=f*noise(x,y);float a=x;x=1.77f*x+1.03f*y+27;y=-1.03f*a+1.77f*y+7;f*=h;
 }
 return p;
}
int W,H,skyw,skyh;float unit;
vector<RGB> back,land;
vector<uint8_t> img;
template<class F>void rows(int n,F f){
 vector<thread>pool;
 for(int j=0;j<6;j++)pool.emplace_back([=,&f](){for(int i=j;i<n;i+=6)f(i);});
 for(auto &th:pool)th.join();
}
const RGB sun={255,128,58},ice={61,205,246},star={245,249,252};
RGB cosmos(float x,float y){
 float ny=(y-100)*.0014f;
 RGB c=lerp({2,6,19},{30,57,95},powf(sat(ny),1.35));
 float dust=fb(.0038*x,.0055*y,7);
 c=c+RGB{21,53,82}*(powf(sat(1.6*dust),3)*.53);
 float l=powf(sat(1-abs(y-720)*.00179f),3.3f);
 c=lerp(c,{245,113,80},l*.7f);
 for(int k=0;k<3;k++){
  float step=(k==0?10:k==1?33:112);
  int i=floorf(x/step),j=floorf(y/step);float z=hash2(i+37*k,j-43);
  if(z>.79){
   float a=x-(i+.1f+.8f*hash2(i-462,j))*step,b=y-(j+.1f+.8f*hash2(i,j+621))*step;
   float r2=a*a+b*b;
   float f=(z-.79f)*4.8f*(expf(-r2/(.37f+k*.63f))+.055f*expf(-r2/27));
   if(k==2)f+=.29f*expf(-abs(a*b)*1.6f-r2*.085f);
   c=c+lerp({225,236,255},{255,200,170},hash2(i,j))*f*(.72f+k*.23f)*(1-l);
  }
 }
 // The ring plane crosses the projected sphere, with the far half occluded.
 float X=(x-1318)/350,Y=(y-338)/350;
 float U=.9578f*X-.28745f*Y,V=.28745f*X+.9578f*Y;
 float d=sqrtf(X*X+Y*Y),z=sqrtf(max(0.f,1-d*d));
 float rho=sqrtf(U*U+V*V*32.f);
 if(d>1)c=c+RGB{67,156,253}*(.33*expf(-(d-1)*19.f)+.53f*expf(-(d-1)*180.f))*(.9f-.39f*X);
 else{
  float val=V+.165f*z,warp=fb(U*4.6f,V*22,5);
  float bands=.47+(.16f*noise(1,val*118+warp*2)+.38f*fb(U,val*21+warp*.84f,6)+.16f*noise(5,val*385));
  float m=sm((-X*.69f+Y*.33f+z*.21f+.12f)*.9f);
  RGB atm=lerp({63,98,162},{113,200,224},bands*1.92f-1.05f);
  atm=lerp(atm,{255,169,119},sat(.48f-.41f*val+.32f*sin(val*19.f+warp)));
  c=lerp({6,14,36},atm,(.065f+m)*bands);
  c=c+lerp({66,142,255},{250,164,122},(-X+Y+.4f)*.67f)*((.8f-.46f*X)*(.42f*powf(d,9)+.72f*powf(d,135)));
  c=lerp(c,{255,136,96},l*.48f);
 }
 if(rho>1.18f&&rho<2.41f&&!(d<1&&V<0)){
  float al=.68f*noise(rho*230,2)+.26f*noise(rho*87,4)+.31f*noise(rho*12,3);
  if((rho>1.77f&&rho<1.85f)||(rho>2.19f&&rho<2.205f))al*=.08f;
  al*=sm((rho-1.18f)*11)*sm((2.41f-rho)*9);if(rho>2.23f||rho<1.32f)al*=.45f;
  if(U>.57f&&V<0)al*=.5f;
  c=lerp(c,lerp({255,190,132},{136,171,210},.35f+U*.32f),al*.92f);
 }
 float dist=hypotf((x-735)/1.13f,y-596);
 c=c+sun*(.63f*expf(-dist*.0038f)+.97f*expf(-dist*.012f))+star*(.88f*sm((62-dist)/3.f));
 c=c+RGB{235,101,64}*(sat(.87f-abs(y-607)*.009f)*fb(x*.005f,y*.035f,6));
 return c;
}
int main(int argc,char**argv){
 if(argc<5)return 1;
 W=atoi(argv[1]);H=W*9/16;unit=1920.f/W;skyw=ceilf(2650/unit);skyh=ceilf(1080/unit);
 back.resize(skyh*skyw);land.resize(skyh*W);img.resize(3*H*W);
 rows(skyh,[](int j){for(int i=0;i<skyw;i++)back[j*skyw+i]=cosmos(i*unit,j*unit-175);});
 for(int frame=atoi(argv[2]);frame<atoi(argv[3]);frame+=atoi(argv[4])){
  float t=frame/24.f,shift=t*24.f,level=645;
  rows(W,[=](int i){
   float x=i*unit;
   for(int j=0;j<skyh;j++){
    int b=j*skyw+int((x+shift)/unit);
    float f=(x+shift)/unit-int((x+shift)/unit);
    land[j*W+i]=lerp(back[b],back[b+1],f);
   }
   for(int n=0;n<6;n++){
    float far=level+3+n*2.4,move=shift+t*(2+n*n*1.69),xx=x+move,rx=xx-730-160*n;
    float range=powf(sat(abs(rx)*.00102f),1.74f);
    float rough=fb(xx*.0064f,n*131.f,9,.55f);
    float amount=powf(sat(rough-.17f),1.55f);
    float ht=(1-n*.143f)*93.f+(range+.058f)*((175+42*n)*amount*2.07f);
    if(n>=4)ht=sm((abs(rx)-490)*.002f)*(ht+52.f);
    if(n==5)ht*=sm((abs(rx)-827)*.0038f);
    float ridge=far-ht;
    RGB haz=lerp({109,93,132},{4,13,29},n*.222f);
    for(int j=max(0,int((ridge+175)/unit));j<skyh&&(j*unit-175)<far;j++){
     float y=j*unit-175,depth=(y-ridge)/max(ht,1.f);
     float tex=fb(.033f*(xx+y*.49f),y*.009f,4);
     float haze=expf(-abs(x+shift-735)*.0029f);
     RGB col=haz*(.58f+.56f*tex)+RGB{37,56,76}*(tex*.39f)+sun*((1-n*.145f)*haze*(.68f+.26f*depth));
     if(n<3)col=col+RGB{159,157,171}*(sm((tex-.49f)*5)*sat(.95f-2*depth)*.47f);
     col=col+RGB{40,61,99}*(depth*depth*.31f);
     land[j*W+i]=col;
    }
   }
  });
  rows(H,[=](int j){
   float y=j*unit+67.f*cosf(t*.284f)-36.f;
   for(int i=0;i<W;i++){
    float x=i*unit,xx=x,yy=y,v=sat((y-645.f)*.0022f),bright=0;
    if(y>645){
     float freq=1.f/(v+.13f),a=fb((x+.5f*shift)*.0033f*freq,108.f*freq+t*2.22f,3)-.45f;
     float b=noise(x*.021f*freq-t*2,210.f*freq+t*2.1f)-.5f;
     yy=1290-y+(a*191+b*28+8*sinf(155*freq+t*4))*(v+.11f);
     xx=x+(a*82+b*31)*(v+.19f);
     bright=sat((a+b*.24f-.171f)*4.f);
    }
    int ix=min(W-1,max(0,int(xx/unit))),jy=min(skyh-1,max(0,int((yy+175)/unit)));
    RGB c=land[jy*W+ix];
    float lx=x+shift-735;
    if(y>645){
     c=lerp(c,{5,18,40},.19f+.53f*v);
     float hot=expf(-abs(lx)*(.006f+.016f*(1-v)));
     c=c+sun*(hot*(.12f+bright*1.24f))+ice*(bright*.061f);
    }else{
     c=c+sun*(.44f*expf(-abs(lx)*.006f-fabs(y-601)*.011f));
     float flow=(t-2.15f)*425;
     float lead=flow-(x-212),trail=abs((y-26)-(x-212)*.44f);
     if(lead>=0&&lead<350&&t<5.5f)c=c+star*(sm((t-2.1f)*2)*sm(5.5f-t)*expf(-lead*.015f)*(.96f*expf(-trail*.63f)+.19f*expf(-trail*.11f)));
    }
    float grain=(hash2(i,j)*2-1)*1.89f;
    float X=(x-960)/960,Y=(y-510)/540,b=1.085f-.107f*(X*X+Y*Y);
    int pos=(j*W+i)*3;auto out=[=](float a){return uint8_t(255*sat((a*b+grain)/255.f));};
    img[pos]=out(c.r);img[pos+1]=out(c.g);img[pos+2]=out(c.b);
   }
  });
  fwrite(img.data(),1,img.size(),stdout);
 }
}
