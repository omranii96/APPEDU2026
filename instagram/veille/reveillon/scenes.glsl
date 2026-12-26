#version 300 es
precision highp float; out vec4 O; uniform int S; uniform vec2 R;
#define PI 3.14159265
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+1.),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<6;i++){s+=a*ns(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.3;a*=.5;}return s;}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
const vec3 N=vec3(.006,.022,.045),GO=vec3(1.,.60,.20),RO=vec3(1.,.36,.27),CY=vec3(.12,.50,.72),IV=vec3(1.,.90,.72);
float beam(vec2 p,vec2 o,float a,float w){vec2 d=rot(a)*(p-o);float y=-d.y;if(y<0.)return 0.;float r=w*y+.004;return exp(-pow(d.x/r,2.)*1.6)*.055/(.05+y*.75)*smoothstep(0.,.02,y);}
vec3 bokeh(vec2 p,float sc,float sd,vec3 a,vec3 b,float dens){vec3 c=vec3(0);vec2 g=p*sc;vec2 id=floor(g);for(int j=-1;j<2;j++)for(int i=-1;i<2;i++){vec2 k=id+vec2(i,j);float r=h1(k+sd);if(r>dens)continue;vec2 o=k+.5+.6*(vec2(h1(k+sd+3.),h1(k+sd+9.))-.5);float rad=.12+.24*h1(k+sd+5.);float d=length(g-o);float e=smoothstep(rad,rad-.035,d)*(.55+.55*smoothstep(rad*.55,rad,d));c+=e*mix(a,b,h1(k+sd+7.))*(.25+.75*h1(k+sd+2.));}return c;}
float heads(vec2 p,float base,float sc,float sd){float m=0.;float i0=floor(p.x*sc);for(int k=-2;k<3;k++){float i=i0+float(k);float x=(i+.5+.55*(h1(vec2(i,sd))-.5))/sc;float r=.27/sc*(.9+.25*h1(vec2(i,sd+4.)));float y=base+.045*(h1(vec2(i,sd+2.))-.5);vec2 q=p-vec2(x,y);float e=.0025+.0012*sd/7.;m=max(m,smoothstep(e,-e,length(q*vec2(1.18,.92))-r));m=max(m,smoothstep(e,-e,max(abs(q.x)-r*.45,abs(q.y+r*1.1)-r*.6)));vec2 s=q+vec2(0,r*3.2);m=max(m,smoothstep(e,-e,length(s*vec2(.72,1.))-r*1.75));}return max(m,smoothstep(.01,-.01,p.y-(base-.75/sc)));}
// 1 : la scene du concert, faisceaux dans la fumee
vec3 s1(vec2 p){float f=fb(p*2.6+vec2(0,1.));float f2=fb(p*6.+f*2.);vec3 c=N+vec3(.03,.02,.05)*smoothstep(1.,-.6,p.y);vec3 L=vec3(0);
 for(int i=0;i<9;i++){float t=float(i)-4.;vec2 o=vec2(t*.125,.80-.012*t*t*.4);float a=t*.115+.05*sin(t*4.);vec3 k=mod(float(i),3.)<1.?GO:(mod(float(i),3.)<2.?RO:mix(RO,vec3(.45,.2,.8),.55));L+=k*beam(p,o,a,.075)*2.6;float d=length(p-o);L+=k*.0009/(d*d+.0002)*.8+IV*smoothstep(.011,.006,d)*2.;}
 c+=L*(.35+1.1*f)*(.75+.5*f2);
 vec2 g=p-vec2(0.,-.36);c+=mix(RO,GO,.6)*exp(-dot(g*vec2(1.1,2.4),g*vec2(1.1,2.4))*7.)*(.55+.6*f)*1.1;
 // confettis
 for(int l=0;l<3;l++){float sc=9.+6.*float(l);vec2 q=p*sc+float(l)*11.;vec2 id=floor(q);vec2 u=fract(q)-.5;float r=h1(id+float(l));if(r>.72){u=rot(r*40.)*(u-.4*(vec2(h1(id+1.),h1(id+2.))-.5));float m=smoothstep(.02,0.,max(abs(u.x)-.075,abs(u.y)-.022-.03*h1(id+4.)));c+=m*mix(GO,IV,h1(id+8.))*(.25+.8*h1(id+6.))*smoothstep(-.6,.1,p.y);}}
 for(int k=0;k<4;k++){float kk=float(k);float a=heads(p,-.345-.052*kk,11.-1.9*kk,kk*7.+1.);c=mix(c,mix(vec3(.17,.045,.03),vec3(.004,.005,.010),pow(kk/3.,.55)),a);}return c;}
// 2 : le micro, lance de rayons
vec2 mp(vec3 p){p.xy=rot(-.38)*p.xy;vec3 q=p-vec3(0,.33,0);float hd=length(q*vec3(1.,.93,1.))-.235;float ri=length(vec2(length(p.xz)-.232,p.y-.27))-.022;float y=clamp((p.y+1.1)/1.2,0.,1.);float bd=max(length(p.xz)-mix(.085,.165,y),abs(p.y+.49)-.61);bd=min(bd,max(length(p.xz)-mix(.165,.215,clamp((p.y-.12)/.13,0.,1.)),abs(p.y-.18)-.075))-.006;float r2=length(vec2(length(p.xz)-.166,p.y-.06))-.009;vec2 r=vec2(hd,1.);if(ri<r.x)r=vec2(ri,2.);if(bd<r.x)r=vec2(bd,3.);if(r2<r.x)r=vec2(r2,2.);r.x*=.85;return r;}
vec3 nm(vec3 p){vec2 e=vec2(.0008,0);return normalize(vec3(mp(p+e.xyy).x-mp(p-e.xyy).x,mp(p+e.yxy).x-mp(p-e.yxy).x,mp(p+e.yyx).x-mp(p-e.yyx).x));}
vec3 env(vec3 d){vec3 c=vec3(.012,.018,.035);c+=GO*2.6*smoothstep(.72,.95,dot(d,normalize(vec3(.75,.55,.35))));c+=RO*1.5*smoothstep(.7,.97,dot(d,normalize(vec3(-.9,.15,.2))));c+=IV*4.*smoothstep(.93,.98,dot(d,normalize(vec3(.1,.95,.35))));c+=GO*.18*smoothstep(-.4,.6,d.y);return c;}
vec3 s2(vec2 p){p.y+=.105;float f=fb(p*2.2+3.);vec3 c=N*.8+vec3(.10,.015,.02)*exp(-dot(p,p)*2.2);c+=bokeh(p+vec2(.1,.0),3.2,2.,GO,RO,.42)*.24*smoothstep(.95,.1,abs(p.y+.0));c+=bokeh(p,5.2,9.,GO,IV,.3)*.16;c+=GO*beam(p,vec2(.30,1.02),.33,.20)*(.5+f)*2.2;
 vec2 q=(p-vec2(.02,-.02))/.92;vec3 ro=vec3(q*1.0,3.),rd=vec3(0,0,-1);rd=normalize(vec3(q*.12,-1.));float t=0.;vec2 h;bool hit=false;for(int i=0;i<110;i++){h=mp(ro+rd*t);if(h.x<.0006){hit=true;break;}t+=h.x;if(t>5.)break;}
 if(hit){vec3 P=ro+rd*t,n=nm(P);vec3 l=P;l.xy=rot(-.38)*l.xy;float ao=1.;
  if(h.y<1.5){vec3 k=normalize(l-vec3(0,.33,0));float u=atan(k.z,k.x)*22.,v=asin(k.y)*22.;vec2 m=vec2(u+v,u-v)*.72;vec2 w=abs(fract(m)-.5);float wire=smoothstep(.30,.42,max(w.x,w.y));vec3 nn=normalize(n+.35*vec3(fract(m)-.5,0.));vec3 r=reflect(rd,nn);c=mix(vec3(.004,.004,.006),env(r)*vec3(1.,.86,.66)*.85+.012,wire);c+=pow(1.-max(dot(n,-rd),0.),3.)*GO*.5*wire;}
  else if(h.y<2.5){c=env(reflect(rd,n))*vec3(1.,.74,.42)*1.05+.02;}
  else{vec3 r=reflect(rd,n);float fr=pow(1.-max(dot(n,-rd),0.),4.);c=vec3(.008,.010,.016)+env(r)*(.16+.8*fr)*.6;}
 }
 c*=mix(1.,.25,smoothstep(-.45,-.9,p.y));return c;}
// 3 : la table de gala, bougies
vec3 candle(vec2 p,vec2 o,float s,float sd,inout float occ){vec2 q=(p-o)/s;vec3 c=vec3(0);float body=smoothstep(.006,-.004,max(abs(q.x)-.042-.004*q.y*0.,abs(q.y+.36)-.36));float melt=smoothstep(.006,-.004,length((q-vec2(0,.0))*vec2(1.,2.8))-.042);
 float st=smoothstep(.006,-.004,max(abs(q.x)-(.012+.05*exp(-pow((q.y+.80)*16.,2.))+.10*smoothstep(-1.10,-1.20,q.y)+.028*exp(-pow((q.y+.98)*22.,2.))),abs(q.y+.96)-.25));
 vec3 wax=mix(vec3(.42,.16,.07),vec3(1.,.72,.38)*1.25,smoothstep(-.55,.02,q.y))*(1.-.55*pow(abs(q.x)/.044,2.));
 vec3 met=vec3(.30,.16,.05)*(.35+2.6*exp(-pow((q.x+.008)/.007,2.))+.9*exp(-pow((q.x-.02)/.01,2.)));
 c=mix(c,met,st);c=mix(c,wax,max(body,melt));occ=max(st,max(body,melt));
 vec2 fl=q-vec2(.004*sin(sd*9.),.085);fl.x+=.02*fl.y*sin(sd*5.);float yy=(fl.y+.07)/.19;float w=.030*sqrt(max(yy,0.))*pow(max(1.-yy,0.),.75)*2.1;float fm=smoothstep(.006,-.008,abs(fl.x)-w)*step(0.,yy)*step(yy,1.);
 c+=fm*mix(vec3(1.3,.55,.12),vec3(2.4,1.9,1.15),smoothstep(.75,.2,yy))*(.35+.8*smoothstep(0.,.28,yy));float d=length(fl*vec2(1.,.8));c+=GO*(.010/(d*d+.012)+.05*exp(-d*3.))*.75;return c;}
vec3 s3(vec2 p){p.y+=.075;vec3 c=N*.7+vec3(.09,.035,.012)*exp(-pow(p.y+.1,2.)*3.);c+=bokeh(p+vec2(0,.1),3.6,21.,GO,IV,.62)*.30*smoothstep(-.42,-.2,p.y)*smoothstep(.95,.0,p.y);c+=bokeh(p,6.5,31.,GO,RO,.4)*.20*smoothstep(-.36,-.2,p.y)*smoothstep(.7,.0,p.y);
 float ty=-.44;float tb=smoothstep(ty+.02,ty-.02,p.y);vec3 cloth=vec3(.045,.018,.012)*(.7+.6*fb(vec2(p.x*3.,p.y*16.)));cloth+=GO*.42*exp(-dot((p-vec2(0,-.50))*vec2(1.3,4.),(p-vec2(0,-.50))*vec2(1.3,4.))*2.);c=mix(c,cloth,tb);
 float o;vec3 k;vec2 P[5]=vec2[5](vec2(-.36,.02),vec2(.38,.06),vec2(-.19,.13),vec2(.20,.16),vec2(0.,.27));float Z[5]=float[5](.42,.44,.52,.54,.66);
 for(int i=0;i<5;i++){vec2 q=P[i]-vec2(0,.10);if(p.y<ty+.03){vec2 r=vec2(p.x+.0025*sin(p.y*130.+3.*sin(p.y*47.)),2.*(q.y-Z[i]*1.2)-p.y);float oo;vec3 z=candle(r,q,Z[i],float(i),oo);c+=z*.13*smoothstep(-.95,-.4,p.y);}k=candle(p,q,Z[i],float(i)+1.,o);c=mix(c,vec3(0),o)+k;}
 // verres
 for(int i=0;i<2;i++){float s=i==0?-1.:1.;vec2 q=(p-vec2(s*.285,-.475))/.36;float y=q.y;float w=y>.0?.155*sqrt(clamp(y*2.6,0.,1.))*(1.-.30*smoothstep(.3,.62,y)):0.;float bowl=step(0.,y)*step(y,.62);float ed=exp(-pow((abs(q.x)-w)/.007,2.))*bowl;float in_=step(abs(q.x),w)*bowl;float wine=in_*step(y,.30);float stm=step(y,0.)*step(-.46,y)*exp(-pow(q.x/.011,2.));float ft=exp(-pow((y+.47)/.012,2.))*step(abs(q.x),.13);c=mix(c,vec3(.75,.40,.09)*(.35+.9*exp(-pow((q.x+s*.05)/.05,2.))),wine*.75);c+=(ed*.75+stm*.6+ft*.5)*vec3(1.,.72,.42)*.75;c+=in_*GO*.035+in_*IV*.55*exp(-pow((q.x+s*w*.62)/.010,2.))*smoothstep(.12,.3,y)*smoothstep(.6,.4,y);
  for(int b=0;b<14;b++){vec2 z=vec2((h1(vec2(b,i))-.5)*.2,h1(vec2(b,i+7))*.28);c+=wine*IV*.5*smoothstep(.008,.003,length(q-z));}}
 return c;}
// 4 : quatre faisceaux, quatre artistes
vec3 s4(vec2 p){float f=fb(p*2.4+9.),f2=fb(p*7.);vec3 c=N*.8;float fl=-.42;vec3 K[4]=vec3[4](GO,RO,vec3(.20,.62,.85),IV);
 for(int i=0;i<4;i++){float x=(float(i)-1.5)*.205;vec2 o=vec2(x*.75,1.04);float a=atan(x*.25,1.46);float b=0.;vec2 d=rot(a)*(p-o);float y=-d.y;float w=.010+.058*y;b=smoothstep(w,w*.55,abs(d.x))*(.35+.65*exp(-pow(d.x/w,2.)*2.))*exp(-y*.35);if(p.y>fl)c+=K[i]*b*(.16+.8*f*f2*1.8);vec2 e=(p-vec2(x,fl-.035))*vec2(1.,4.2);float r=length(e);c+=K[i]*smoothstep(.095,.065,r)*step(p.y,fl+.02)*.95;c+=K[i]*.10*exp(-r*5.)*step(p.y,fl+.02);
  // pied de micro
  vec2 q=p-vec2(x,fl-.03);float m=smoothstep(.0035,.0015,abs(q.x))*step(0.,q.y)*step(q.y,.285);m=max(m,smoothstep(.003,0.,length(q*vec2(1.,4.))-.045));vec2 h=rot(-.6)*(q-vec2(.004,.298));m=max(m,smoothstep(.003,0.,max(abs(h.x)-.009,abs(h.y)-.032)));m=max(m,smoothstep(.003,0.,length(h-vec2(0,.036))-.0165));c=mix(c,vec3(.004,.006,.012)+K[i]*.55*exp(-pow((q.x+.004)/.0016,2.))*step(.0,q.y),m);}
 if(p.y<fl)c+=vec3(.012,.016,.028)*(1.+.6*ns(vec2(p.x*9.,p.y*90.)));c+=CY*.06*exp(-pow((p.y-fl)*9.,2.));
 vec2 cu=vec2(p.x,p.y);float edge=.44+.035*sin(p.y*5.)-.05*p.y;float cur=smoothstep(edge,edge+.012,abs(p.x));float fo=.5+.5*sin((abs(p.x)-edge)*210./(1.+.5*sin(p.y*2.)));c=mix(c,vec3(.16,.018,.022)*(.12+pow(fo,1.7))*(.5+.8*smoothstep(-.9,.5,p.y)),cur);return c;}
// 5 : la cour, arches, lanternes, etoiles
float arch(vec2 p,float w,float h){float d=max(abs(p.x)-w,-p.y);vec2 q=vec2(abs(p.x)+w*.22,p.y-h);float top=length(q)-w*1.22;return p.y>h?top:max(abs(p.x)-w,-p.y);}
vec3 stars(vec2 p){vec3 c=vec3(0);for(int l=0;l<4;l++){float sc=16.+15.*float(l);vec2 q=rot(.4*float(l))*p*sc,id=floor(q),u=fract(q)-.5;float r=h1(id+float(l)*17.);if(r>.90){vec2 o=.55*(vec2(h1(id+2.),h1(id+3.))-.5);float d=length(u-o)/sc;float b=pow(h1(id+5.),9.);c+=mix(vec3(.7,.84,1.),IV,h1(id+6.))*(.0000008*(.3+8.*b)/(d*d+.0000009))*smoothstep(.22,.03,length(u-o));}}return min(c,vec3(3.));}
vec3 s5(vec2 p){vec3 c=mix(vec3(.030,.085,.17),vec3(.004,.014,.038),smoothstep(-.2,.95,p.y));vec2 m=rot(-.75)*p;float mw=exp(-pow((m.y-.12+.08*fb(m*3.))/.17,2.));float d=fb(m*vec2(3.,6.)+2.);c+=mw*(vec3(.13,.13,.22)*d*1.5+vec3(.20,.09,.07)*pow(d,3.)*2.);c-=mw*.16*smoothstep(.5,.78,fb(m*7.+5.))*vec3(.5,.5,.6);c=max(c,vec3(0));c+=stars(p)*(1.+mw)*1.4;
 p.y-=.135;
 float top=.03+.0*p.x;float wall=smoothstep(.002,-.002,p.y-top);float g=fb(p*9.),g2=fb(p*38.);vec3 st=vec3(.52,.40,.30)*(.62+.45*g+.18*g2);vec3 lum=vec3(.035,.055,.09);
 vec2 L[3]=vec2[3](vec2(-.375,-.17),vec2(0.,-.17),vec2(.375,-.17));for(int i=0;i<3;i++){float r=length((p-L[i])*vec2(1.,.85));lum+=GO*.0085/(r*r+.012)*.62;}
 vec3 w=st*lum;w*=1.-.45*exp(-pow((p.y-top+.035)/.006,2.));w*=1.-.35*exp(-pow((p.y-top+.055)/.004,2.));
 float a=1e3;for(int i=0;i<3;i++){vec2 q=p-vec2((float(i)-1.)*.375,-.66);a=min(a,arch(q,.128,.36));}
 float frame=smoothstep(.0,.004,a)*smoothstep(.034,.030,a);w=mix(w,st*1.35*lum,frame);w*=1.-.6*smoothstep(.006,.0,abs(a-.032));
 vec3 inn=vec3(.035,.012,.006)*(.6+.8*exp(-pow((p.y+.35)*3.,2.)));float ix=mod(p.x+.1875,.375)-.1875;inn+=GO*.10*exp(-dot(vec2(ix,p.y+.38)*vec2(5.,2.8),vec2(ix,p.y+.38)*vec2(5.,2.8)));float a2=arch(vec2(ix,p.y+.60),.070,.20);inn=mix(inn*.55*(.7+.6*g),inn*1.2+vec3(1.,.36,.12)*(.20-.12*smoothstep(-.35,-.6,p.y))*(.5+.6*g),smoothstep(.003,-.003,a2));
 w=mix(w,inn,smoothstep(.002,-.002,a));
 float fy=-.66;if(p.y<fy){float z=.18/(fy-p.y+.10);vec2 t=vec2(p.x*z*3.2,z*5.);vec2 e=abs(fract(t)-.5);float jo=smoothstep(.5,.455,max(e.x,e.y));w=vec3(.30,.20,.14)*(.5+.5*h1(floor(t)))*mix(.35,1.,jo)*(.10+.9*exp(-pow(ix*4.5,2.))*exp((p.y-fy)*3.5))*(GO*.9+.1);}
 c=mix(c,w,wall);
 for(int i=0;i<3;i++){vec2 q=p-L[i];float ch=smoothstep(.0022,.0008,abs(q.x))*step(.05,q.y)*step(q.y,.20-0.)*step(p.y,top-.02);c=mix(c,vec3(.01),ch);float bw=.030*(1.-.35*smoothstep(-.01,.05,abs(q.y)));float bd=smoothstep(.002,-.001,max(abs(q.x)-bw,abs(q.y)-.045));float cap=smoothstep(.002,-.001,max(abs(q.x)-(.026-(q.y-.045)*1.1),abs(q.y-.056)-.012));vec2 pt=vec2(q.x/bw*3.,q.y*62.);float la=smoothstep(.30,.42,max(abs(fract(pt.x)-.5),abs(fract(pt.y)-.5)));vec3 gl=mix(vec3(2.3,1.45,.62),vec3(.05,.025,.01),la);c=mix(c,gl,bd);c=mix(c,vec3(.03,.018,.01),cap);float r=length(q);c+=GO*(.0016/(r*r+.004))*.55;}
 return c;}
// 6 : la mer sous la lune
float wv(vec2 p){float a=1.,s=0.;for(int i=0;i<7;i++){p=rot(.9)*p;s+=a*(1.-abs(sin(p.x+ns(p)*2.6)));p*=1.75;a*=.52;}return s;}
vec3 sky(vec2 p){vec2 M=vec2(.17,.125);vec3 c=mix(vec3(.055,.14,.23),vec3(.005,.018,.045),smoothstep(-.1,.9,p.y));float d=length(p-M);c+=vec3(.55,.62,.62)*.018/(d*d+.03)*.6;c+=stars(p)*.45*smoothstep(.15,.45,d);float cl=smoothstep(.45,.85,fb(vec2(p.x*1.7,p.y*6.)+vec2(3.,1.)));c=mix(c,vec3(.10,.15,.20)+vec3(.55,.50,.40)*exp(-d*4.5),cl*.62*smoothstep(-.12,.1,p.y));
 float disc=smoothstep(.1015,.099,d);vec2 q=(p-M)/.1;float sh=.80+.32*fb(q*2.+4.)-.45*smoothstep(.45,.75,fb(q*1.6+1.7));c=mix(c,vec3(1.35,1.20,.92)*sh*(1.-.18*dot(q,q)),disc*(1.-.35*cl));return c;}
vec3 s6(vec2 p){float hz=-.13;if(p.y>hz){vec3 c=sky(p);c+=vec3(.10,.16,.19)*exp(-(p.y-hz)*22.);return c;}
 float y=hz-p.y;float z=.13/(y+.0035);vec2 w=vec2(p.x*z*9.,z*13.);float e=.02+.0018*z;float a=wv(w),nx=(wv(w+vec2(e,0))-a)/e,ny=(wv(w+vec2(0,e))-a)/e;float at=1./(1.+.055*z);vec2 n=vec2(nx,ny)*.034*at;float fr=mix(.18,.85,exp(-y*3.6));vec3 r=sky(vec2(p.x+n.x*.55,hz+abs(y*.55+n.y*.75+.02)));vec3 c=mix(vec3(.003,.016,.028),r,fr*.55);
 float x=p.x-.17;float wd=.035+.30*y;float path=exp(-pow(x/wd,2.));float gl=pow(clamp(.5+n.y*3.2-abs(n.x)*1.1,0.,1.),4.5)*8.;c+=vec3(1.,.80,.50)*path*(gl*(.30+.5*exp(-y*3.))+.10*exp(-y*12.));
 // voilier
 return mix(c,vec3(.10,.17,.21),.6*exp(-y*60.));}
vec3 boat(vec2 p,vec3 c){vec2 q=(p-vec2(-.235,-.158))/.62;float h=max(-(q.y+.035),q.y-.012-.12*q.x*q.x*3.);h=max(h,abs(q.x)-.125-.5*q.y);float m=smoothstep(.003,-.002,h);m=max(m,smoothstep(.0032,.001,abs(q.x+.01))*step(0.,q.y)*step(q.y,.33));vec2 a=vec2(-.10,.06),b=vec2(.13,.40);vec2 k=q;float t=(k.y-.045)/.32;float s=max(max(-t,t-1.),max(-.012-k.x-.0+.02*sin(t*3.),k.x-(.135*(1.-t)+.02*sin(t*PI))));float sa=smoothstep(.003,-.002,s);c=mix(c,vec3(.30,.27,.22)*(.35+.9*smoothstep(0.,.14,k.x)),sa);c=mix(c,vec3(.006,.012,.018),m);float r=length(q-vec2(-.085,.055));c+=GO*(.00022/(r*r+.0002))*.8;if(p.y<-.18)c+=GO*.16*exp(-pow((p.x+.288)/.012,2.))*exp((p.y+.18)*16.)*(.4+.9*ns(vec2(p.x*60.,p.y*210.)));return c;}
vec3 sc(vec2 p){if(S==1)return s1(p);if(S==2)return s2(p);if(S==3)return s3(p);if(S==4)return s4(p);if(S==5)return s5(p);return boat(p,s6(p));}
void main(){vec3 c=vec3(0);for(int j=0;j<2;j++)for(int i=0;i<2;i++){vec2 p=(gl_FragCoord.xy+vec2(i,j)*.5-.25-.5*R)/R.x;c+=max(sc(p),0.);}c/=4.;c*=.62;c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);c=mix(vec3(dot(c,vec3(.3,.59,.11))),c,1.22);c=pow(clamp(c,0.,1.),vec3(1./1.95));vec2 v=(gl_FragCoord.xy-.5*R)/R;c*=1.-.55*dot(v,v);c+=(h1(gl_FragCoord.xy*.37)-.5)*.022;O=vec4(c,1);}
