// Re-expose the two raised enamel inlays from Blender geometry at 4x linear coverage.
// Usage: ./stamp camera.mesh <first> <step> <original frame directory> <new directory>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <string>
#include <cmath>
#include <cstdint>
#include <algorithm>
#include <cassert>
#include <jpeglib.h>
using namespace std;
constexpr int W=1920,H=1080,S=3;
struct Pt{float x,y,z;};
struct Mesh{int nv,nf,ink;vector<Pt>v,screen;vector<int>ids;};
struct Span{int x0,y0,x1,y1;};
struct Col{float r,g,b;};
vector<uint8_t>rgb(W*H*3);
void readpic(const string &file){
 FILE*fp=fopen(file.c_str(),"rb");assert(fp);
 jpeg_decompress_struct q; jpeg_error_mgr e;q.err=jpeg_std_error(&e);jpeg_create_decompress(&q);
 jpeg_stdio_src(&q,fp);jpeg_read_header(&q,true);q.out_color_space=JCS_RGB;jpeg_start_decompress(&q);assert(q.output_width==W&&q.output_height==H);
 while(q.output_scanline<H){auto ptr=&rgb[q.output_scanline*W*3];jpeg_read_scanlines(&q,&ptr,1);}
 jpeg_finish_decompress(&q);jpeg_destroy_decompress(&q);fclose(fp);
}
void writepic(const string &file){
 FILE*fp=fopen(file.c_str(),"wb");assert(fp);
 jpeg_compress_struct q; jpeg_error_mgr e;q.err=jpeg_std_error(&e);
 jpeg_create_compress(&q);jpeg_stdio_dest(&q,fp);q.image_width=W;q.image_height=H;q.input_components=3;q.in_color_space=JCS_RGB;jpeg_set_defaults(&q);
 q.comp_info[0].h_samp_factor=q.comp_info[0].v_samp_factor=1;jpeg_set_quality(&q,99,true);
 jpeg_start_compress(&q,true);
 while(q.next_scanline<H){auto ptr=&rgb[q.next_scanline*W*3];jpeg_write_scanlines(&q,&ptr,1);}
 jpeg_finish_compress(&q);jpeg_destroy_compress(&q);fclose(fp);
}
int main(int argc,char**argv){
 if(argc!=6 || atoi(argv[2])<0 || atoi(argv[2])>=240 || atoi(argv[3])<=0){fprintf(stderr,"usage: stamp <mesh> <first> <step> <frames> <new directory>\n");return 1;}
 FILE*fp=fopen(argv[1],"rb");if(!fp)return 2;
 auto load=[&](void*p,int size){if(fread(p,1,size,fp)!=size)abort();};
 int n;load(&n,4);if(n<1||n>500)return 3;vector<Mesh>objs(n);
 for(auto&m:objs){
  load(&m.nv,4);load(&m.nf,4);load(&m.ink,4);
  if(m.nv<0||m.nv>500000||m.nf<0||m.nf>1000000||m.ink<0||m.ink>6)return 3;
  m.v.resize(m.nv);m.screen.resize(m.nv);m.ids.resize(m.nf*3);load(m.v.data(),12*m.nv);load(m.ids.data(),12*m.nf);for(int i:m.ids)if(i<0||i>=m.nv)return 3;
 }
 vector<float>mats(n*16*240);load(mats.data(),mats.size()*4);fclose(fp);
 for(int frame=atoi(argv[2]);frame<240;frame+=atoi(argv[3])){
  int xlo=W*S,ylo=H*S,xhi=0,yhi=0;
  for(int j=0;j<n;j++){
   float*a=mats.data()+(frame*n+j)*16;auto&m=objs[j];
   for(int i=0;i<m.nv;i++){
    auto [x,y,z]=m.v[i];
    float u=x*a[0]+y*a[1]+z*a[2]+a[3],v=x*a[4]+y*a[5]+z*a[6]+a[7],w=x*a[12]+y*a[13]+z*a[14]+a[15];
    float X=(1+u/w)*(.5f*W*S)-.5f,Y=(1-v/w)*(.5f*H*S)-.5f;
    m.screen[i]={X,Y,1.f/w};
    if(m.ink){xlo=min(xlo,(int)floor(X));ylo=min(ylo,(int)floor(Y));xhi=max(xhi,(int)ceil(X));yhi=max(yhi,(int)ceil(Y));}
   }
  }
  xlo=clamp(xlo/S-2,0,W)*S;ylo=clamp(ylo/S-2,0,H)*S;
  xhi=clamp(xhi/S+3,0,W)*S;yhi=clamp(yhi/S+3,0,H)*S;
  int ww=xhi-xlo,hh=yhi-ylo;vector<float>depth(ww*hh);vector<unsigned char>ink(ww*hh);
  if(ww>0&&hh>0)for(int pass:{1,0})for(auto&m:objs){
   if((m.ink>0)!=pass)continue;
   for(int f=0;f<m.nf;f++){
    Pt A=m.screen[m.ids[f*3]],B=m.screen[m.ids[f*3+1]],C=m.screen[m.ids[f*3+2]];
    int left=max(xlo,(int)ceil(min({A.x,B.x,C.x}))),right=min(xhi-1,(int)floor(max({A.x,B.x,C.x})));
    int top=max(ylo,(int)ceil(min({A.y,B.y,C.y}))),btm=min(yhi-1,(int)floor(max({A.y,B.y,C.y})));
    if(right<left||btm<top)continue;
    float b=B.x-A.x,d=B.y-A.y,e=C.x-A.x,g=C.y-A.y,det=b*g-d*e;if(abs(det)<1e-7)continue;
    float ub=g/det,uc=-d/det,vb=-e/det,vc=b/det;
    for(int y=top;y<=btm;y++){
     int p=(y-ylo)*ww+left-xlo;
     for(int x=left;x<=right;x++,p++){
      if(!pass&&!ink[p])continue;
      float m1=(x-A.x)*ub+(y-A.y)*vb,m2=(x-A.x)*uc+(y-A.y)*vc;
      if(m1>=-.00002&&m2>=-.00002&&m1+m2<=1.00002){
        float z=A.z+m1*(B.z-A.z)+m2*(C.z-A.z);
        if(z>depth[p]){ink[p]=m.ink;depth[p]=z;}
      }
     }
    }
   }
  }
  char path[32];snprintf(path,sizeof(path),"/%04d.jpg",frame);
  for(int v=4;v+1<argc;v+=2){
  if(auto old=fopen((string(argv[v+1])+path).c_str(),"rb")){fclose(old);fprintf(stderr,"Output exists, stopping.\n");return 4;}
  readpic(string(argv[v])+path);
  struct Buf{int idx;uint8_t r,g,b;};
  vector<Buf> touched;
  int total=0,glyphs=0;
  for(int y=ylo/S;y<yhi/S;y++)for(int x=xlo/S;x<xhi/S;x++){
    int counts[7]={};
    for(int yy=0;yy<S;yy++){
     const unsigned char*line=ink.data()+(y*S-ylo+yy)*ww+x*S-xlo;
     for(int xx=0;xx<S;xx++)counts[line[xx]]++;
    }
    if(counts[0]==S*S)continue;
    total++;glyphs+=(counts[3]+counts[6]>0);
    auto dst=&rgb[3*(y*W+x)];
    float a=.5f+.5f*cos(x*.0069-y*.009+frame*.043);
    float b=.5f+.5f*sin(x*.021+y*.017+frame*.061);
    float L=(a*a*.75+b*.25);
    float sparkle=expf(-powf((x+0.6f*y-620.f-7.9f*(frame%161))*.023f,2.f));
    float grain=((((x*52377u)^(y*10781u))*749687123u)>>24)*.022f-2.8f;
    L=clamp(L*.76f+sparkle*.25f,0.f,1.f);
    Col palette[7]={{float(dst[0]),float(dst[1]),float(dst[2])},
      {135+110*L,139+110*L,141+109*L},{21+28*L,22+28*L,26+32*L},
      {231+19*L,225+18*L,205+22*L},{193+61*L,122+94*L,68+87*L},
      {10+16*L,25+25*L,48+43*L},{237+18*L,192+46*L,132+61*L}};
    float col[3]={};
    for(int k=0;k<7;k++)if(counts[k]){
     col[0]+=palette[k].r*counts[k];col[1]+=palette[k].g*counts[k];col[2]+=palette[k].b*counts[k];
    }
    for(int p=0;p<3;p++)dst[p]=(unsigned char)clamp(roundf(col[p]/(S*S)+grain+sparkle*8.f),0.f,255.f);
    if(y>0&&x>0&&y<H-1&&x<W-1)touched.push_back({3*(y*W+x),0,0,0});
  }
  for(auto&v:touched){
   auto a=&rgb[v.idx];float val=frame<60&&string(argv[1]).find("camera")!=string::npos?.146f:.113f;
   auto blur=[&](int k){return int(a[k]*(1-val*4)+(a[k-3]+a[k+3]+a[k-W*3]+a[k+W*3])*val+.5);};
   v.r=blur(0);v.g=blur(1);v.b=blur(2);
  }
  for(auto &v:touched){auto a=&rgb[v.idx];a[0]=v.r;a[1]=v.g;a[2]=v.b;}
  if(total)writepic(string(argv[v+1])+path);
  else {string in=string(argv[v])+path,out=string(argv[v+1])+path;FILE*a=fopen(in.c_str(),"rb"),*b=fopen(out.c_str(),"wb");assert(a&&b);unsigned char data[65536];size_t r;while((r=fread(data,1,sizeof(data),a)))fwrite(data,1,r,b);fclose(a);fclose(b);}
  if(v==4){printf("%d %d %d\n",frame,total,glyphs);fflush(stdout);}
  }
 }
}
