// Trois scenes festives dessinees image par image : draw(t), t en secondes. Meme t, meme image.
const W=1080,H=1920,N='#051F2F',I='#F7F7F2',J='#F6B93B',R='#F3A597',C=document.querySelector('canvas'),g=C.getContext('2d');
const calque=(w=W,h=H)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const graine=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),doux=x=>{x=clamp(x);return 1-Math.pow(1-x,4)};
const im=n=>document.getElementById(n),A=String(window.ANNEE);
function deg(c,x0,y0,x1,y1,s){const d=c.createLinearGradient(x0,y0,x1,y1);s.forEach(([p,k])=>d.addColorStop(p,k));return d}
const HS={};function halo(c,x,y,r,k,a=1){let q=HS[k];if(!q){q=HS[k]=calque(256,256);const e=q.getContext('2d'),d=e.createRadialGradient(128,128,0,128,128,128);d.addColorStop(0,k);d.addColorStop(1,k.slice(0,7)+'00');e.fillStyle=d;e.fillRect(0,0,256,256)}const v=c.globalAlpha;c.globalAlpha=clamp(a);c.drawImage(q,x-r,y-r,2*r,2*r);c.globalAlpha=v}
// un chiffre cale dans une boite : x centre, bas, largeur, hauteur
function chiffre(c,d,x,bas,l,h,mode='fillText'){c.save();c.font='800 400px A';c.fontStretch='condensed';const m=c.measureText(d),w=m.actualBoundingBoxLeft+m.actualBoundingBoxRight,a=m.actualBoundingBoxAscent;c.translate(x,bas);c.scale(l/w,h/a);c.textAlign='left';c[mode](d,-w/2+m.actualBoundingBoxLeft,0);c.restore()}
function etoiles(c,t,n,bas,s=5){const r=graine(s);for(let i=0;i<n;i++){const x=r()*W,y=r()*bas,k=r();c.globalAlpha=(.25+.55*k)*(1-y/bas)*(.7+.3*Math.sin(t*2+i));c.fillStyle='#fff';c.beginPath();c.arc(x,y,.7+k*1.5,0,7);c.fill()}c.globalAlpha=1}
// ---------- 1. feu d'artifice derriere le fort
const TIRS=[[540,560,-.75,J,330,150],[215,700,.35,R,250,120],[850,640,.9,'#FFE9B8',290,130],[380,545,1.7,'#7FD0E8',270,120],[760,430,2.4,R,320,140],[180,560,3.1,J,280,130],[900,760,3.6,'#7FD0E8',230,110],[560,520,4.2,J,360,160],[260,640,5.0,'#FFE9B8',260,120],[820,520,5.5,R,300,130]];
const feu=calque(),f=feu.getContext('2d');
function tir(c,[x,y,t0,k,R0,n],t,s){const a=t-t0;const r=graine(s*77+3);
 if(a<0&&a>-.7){const p=1+a/.7,yy=1150+(y-1150)*doux(p*.8+.0)/doux(.8);c.strokeStyle=deg(c,x,yy,x,yy+130,[[0,'#FFF3D0'],[1,k+'00']]);c.lineWidth=4;c.beginPath();c.moveTo(x,yy);c.lineTo(x+4,yy+130);c.stroke();return}
 if(a<0||a>2.6)return;const pos=b=>R0*(1-Math.exp(-3.1*Math.max(b,0))),fin=clamp(1.25-a/2.1);
 for(let i=0;i<n;i++){const u=r()*2-1,ph=r()*6.283,q=Math.sqrt(1-u*u),dx=q*Math.cos(ph),dy=u,v=.86+.14*r(),tw=r();const sc=a>1.1&&tw>.5?(Math.sin(a*34+i*3)>.1?1:.15):1;
  let X=x+dx*pos(a)*v,Y=y+dy*pos(a)*v+46*a*a;const b=a-(.1+.32*clamp(a)),X0=x+dx*pos(b)*v,Y0=y+dy*pos(b)*v+46*Math.max(b,0)**2;
  c.globalAlpha=fin*sc*(.55+.45*tw);const d=c.createLinearGradient(X0,Y0,X,Y);d.addColorStop(0,k+'00');d.addColorStop(1,k);c.strokeStyle=d;c.lineWidth=3.1;c.lineCap='round';c.beginPath();c.moveTo(X0,Y0);c.lineTo(X,Y);c.stroke();
  c.fillStyle='#FFFBEF';c.beginPath();c.arc(X,Y,2.3+1.5*tw,0,7);c.fill()}
 c.globalAlpha=1;if(a<.35)halo(c,x,y,R0*.6,k,(1-a/.35)*.45)}
function soleilFeu(c,x,y,r0,t){const r=graine(41);halo(c,x,y,r0*1.9,J+'99',.75);for(let i=0;i<460;i++){const a=r()*6.283,v=r(),p=(r()+t*(.35+.4*v))%1,ra=r0*(.34+.68*Math.sqrt(p)),L=20+34*v,ca=Math.cos(a),sa=Math.sin(a);c.globalAlpha=(1-p*.45)*(.55+.45*Math.sin(t*9+i));c.strokeStyle=v>.7?'#FFF6DC':J;c.lineWidth=2.2+2.6*v;c.lineCap='round';c.beginPath();c.moveTo(x+ca*(ra-L*.6),y+sa*(ra-L*.6));c.lineTo(x+ca*Math.min(ra,r0),y+sa*Math.min(ra,r0));c.stroke()}
 c.globalAlpha=1;halo(c,x,y,r0*.5,'#FFF8E2',.7)}
function fort(t){g.fillStyle=deg(g,0,0,0,1200,[[0,'#030E1C'],[.45,'#0B2347'],[.78,'#3B2A5E'],[1,'#8E4660']]);g.fillRect(0,0,W,H);etoiles(g,t,170,1050);
 f.clearRect(0,0,W,H);f.globalCompositeOperation='lighter';let ec=0;TIRS.forEach((s,i)=>{tir(f,s,t,i+1);const a=t-s[2];if(a>0)ec=Math.max(ec,Math.exp(-a*2.2))});f.globalCompositeOperation='source-over';
 g.save();g.globalCompositeOperation='lighter';g.filter='blur(26px)';g.globalAlpha=.9;g.drawImage(feu,0,0);g.filter='none';g.globalAlpha=1;g.drawImage(feu,0,0);g.restore();
 const X=[166,418,672,914],bas=1150,h=420;
 [...A].forEach((d,i)=>{if(d==='0'){soleilFeu(g,X[i],bas-h/2-38,152,t);return}g.save();g.shadowColor='#F6B93B';g.shadowBlur=50+30*ec;g.fillStyle=deg(g,0,bas-h,0,bas,[[0,'#FFFFFF'],[.6,I],[1,'#F9CE74']]);chiffre(g,d,X[i],bas,212,h);g.restore()});
 g.drawImage(im('fort'),0,0);
 // la lumiere du feu tombe sur les paves
 g.save();g.beginPath();g.rect(0,1440,W,480);g.clip();g.globalCompositeOperation='multiply';g.fillStyle=deg(g,0,1440,0,H,[[0,'#8C7FA8'],[1,'#27304F']]);g.fillRect(0,1440,W,480);g.globalCompositeOperation='lighter';g.filter='blur(34px)';g.globalAlpha=.55;g.translate(0,2560);g.scale(1,-1);g.drawImage(feu,0,0);g.restore();
 g.save();g.globalCompositeOperation='lighter';halo(g,418,1490,430,J+'66',.6+.25*ec);g.restore()}
// ---------- 2. lanternes au-dessus de la mer
const M=window.MODE;
const LAN=(()=>{const r=graine(12),L=[];for(let i=0;i<34;i++){const z=Math.pow(r(),1.7);L.push({x:r()*W,y:r(),z,v:.018+.05*z,p:r()*6,b:r()})}return L.sort((a,b)=>a.z-b.z)})();
function lanterne(c,x,y,s,a,rot,vac){c.save();c.translate(x,y);c.rotate(rot);c.globalAlpha=a;c.globalCompositeOperation='lighter';halo(c,0,s*.2,s*2.1,'#FF9A3C66',a*.8);c.globalCompositeOperation='source-over';
 c.beginPath();c.moveTo(-s*.42,s*.62);c.bezierCurveTo(-s*.62,s*.1,-s*.66,-s*.72,0,-s*.78);c.bezierCurveTo(s*.66,-s*.72,s*.62,s*.1,s*.42,s*.62);c.quadraticCurveTo(0,s*.74,-s*.42,s*.62);
 const d=c.createRadialGradient(0,s*.5,s*.05,0,s*.1,s*1.05);d.addColorStop(0,'#FFFBE4');d.addColorStop(.28*vac,'#FFD873');d.addColorStop(.68,'#F58A35');d.addColorStop(1,'#A63A2A');c.fillStyle=d;c.fill();
 c.strokeStyle='#7A2A1E55';c.lineWidth=Math.max(1,s*.02);[-.22,.22].forEach(k=>{c.beginPath();c.moveTo(k*s*1.6,s*.64);c.bezierCurveTo(k*s*2.2,0,k*s*1.8,-s*.6,0,-s*.78);c.stroke()});c.restore()}
let FL=null;function floue(){if(FL)return FL;const a=calque(400,400);lanterne(a.getContext('2d'),200,200,70,1,0,1);FL=calque(400,400);const c=FL.getContext('2d');c.filter='blur(2.5px)';c.drawImage(a,0,0);return FL}
const flou=calque(),fl=flou.getContext('2d'),obj=calque(),o=obj.getContext('2d');
let pret=0;function fixe(){if(pret)return;pret=1;const hz=1478;
 const h=440,r0=212,cx=452,cy=hz-r0+6;halo(o,cx,cy,r0*2.5,'#FFB04A',.8);halo(o,cx,cy,r0*1.5,'#FFE08A',.8);
 const s=o.createRadialGradient(cx,cy-20,20,cx,cy,r0);s.addColorStop(0,'#FFF4C9');s.addColorStop(.55,'#FFD25E');s.addColorStop(1,J);o.fillStyle=s;o.beginPath();o.arc(cx,cy,r0,0,7);o.fill();
 const X=[134,cx,768,960],lv=[196,0,184,176];[...A].forEach((d,i)=>{if(d==='0'||M==='j2')return;o.save();o.shadowColor='#FFB45A';o.shadowBlur=36;o.fillStyle=deg(o,0,hz-h,0,hz,[[0,'#FFFFFF'],[.65,'#FFF3DC'],[1,'#FFC46B']]);chiffre(o,d,X[i],hz,lv[i],h);o.restore()});
 fl.clearRect(0,0,W,H);fl.filter='blur(5px)';fl.drawImage(obj,0,0);fl.globalCompositeOperation='source-atop';fl.filter='none';fl.fillStyle='#FFB26A88';fl.fillRect(0,0,W,H);fl.globalCompositeOperation='source-over';
}
function mer(t){g.drawImage(im('mer'),0,0,W,H);
 g.save();g.globalCompositeOperation='multiply';g.fillStyle=deg(g,0,0,0,1477,[[0,'#1B2B63'],[.38,'#5A4488'],[.7,'#E08A8A'],[1,'#FFD9B0']]);g.fillRect(0,0,W,1478);g.fillStyle=deg(g,0,1477,0,H,[[0,'#E9A48F'],[1,'#3B2F63']]);g.fillRect(0,1477,W,H);g.restore();etoiles(g,t,120,760,9);
 const hz=1478;fixe();
 g.save();g.beginPath();g.rect(0,0,W,hz);g.clip();g.drawImage(obj,0,0);g.restore();
 // reflet : bandes qui ondulent de plus en plus
 g.save();g.globalCompositeOperation='screen';for(let y=0;y<430;y+=4){const p=y/430,dx=Math.sin(y*.11+t*2.6)*(3+26*p)+Math.sin(y*.047-t*1.7)*14*p;g.globalAlpha=.42*Math.pow(1-p,1.3);g.drawImage(flou,0,hz-y-4,W,4,Math.round(dx),hz+y,W,4)}g.restore();
 LAN.forEach((l,i)=>{const y=1330-((l.y*1500+t*l.v*1500)%1500),s=11+66*l.z,x=l.x+Math.sin(t*.7+l.p)*16*l.z;let a=clamp((1330-y)/160)*clamp((y+150)/140);if(l.z>.25)a*=clamp((1000-y)/110);if(l.z>.2||x>800)a*=Math.max(clamp((y-600)/110),clamp((150-y)/90));if(M==='j2'&&x<980)a*=Math.max(clamp((y-1010)/60),clamp((330-y)/60));if(a<.01)return;const rot=Math.sin(t*.8+l.p)*.09,v=.85+.15*Math.sin(t*9+i*2);if(l.z>.8){g.save();g.translate(x,y);g.rotate(rot);g.globalAlpha=a*(.88+.12*v);const k=floue(),q=s/70;g.drawImage(k,-200*q,-200*q,400*q,400*q);g.restore()}else lanterne(g,x,y,s,a,rot,v)});
 g.drawImage(im('rameur'),0,0,W,H);
 if(M==='j2')lanterne(g,880,1010+12*Math.sin(t*.9),92,1,.07*Math.sin(t*.7),.9+.1*Math.sin(t*10));else lanterne(g,955,300+10*Math.sin(t*.9),104,1,.07*Math.sin(t*.7),.9+.1*Math.sin(t*10))}
// ---------- 3. la rue en fete
let AMP=null;function ampoules(h,l,mot){const k=calque(l+40,h+40),c=k.getContext('2d',{willReadFrequently:true});return[...mot].map(d=>{c.clearRect(0,0,k.width,k.height);c.fillStyle='#000';chiffre(c,d,k.width/2,h+20,l,h);const D=c.getImageData(0,0,k.width,k.height).data,q=(x,y)=>D[(Math.round(y)*k.width+Math.round(x))*4+3]>128,P=[];for(let y=20;y<h+20;y+=26)for(let x=20+(Math.round(y/26)%2?0:13);x<l+20;x+=26){let ok=true;for(let a=0;a<8;a++)ok=ok&&q(x+13*Math.cos(a*.785),y+13*Math.sin(a*.785));if(ok)P.push([x-k.width/2,y-h-20])}return P})}
const CONF=(()=>{const r=graine(8);return[...Array(150)].map(()=>({x:r()*W,y:r(),z:r(),k:[J,R,I,'#2FA6C4','#D9503F'][Math.floor(r()*5)],p:r()*6.3,v:.09+.1*r()}))})();
function guirlande(c,x0,y0,x1,y1,fl,n,t,s){const P=u=>[x0+(x1-x0)*u,y0+(y1-y0)*u+fl*4*u*(1-u)+3*Math.sin(t+u*5+s)];c.strokeStyle='#0A1420';c.lineWidth=3;c.beginPath();for(let i=0;i<=40;i++){const p=P(i/40);i?c.lineTo(...p):c.moveTo(...p)}c.stroke();
 for(let i=1;i<n;i++){const[x,y]=P(i/n),k=['#FFD98A','#FFC25A','#F9A38F','#FFF1CF'][(i+s)%4],a=.78+.22*Math.sin(t*4+i*1.9+s);c.save();c.globalCompositeOperation='lighter';halo(c,x,y+17,62,k+'AA',a);c.restore();c.fillStyle='#16202B';c.fillRect(x-4,y-1,8,9);c.fillStyle=k;c.beginPath();c.ellipse(x,y+19,10,13,0,0,7);c.fill();c.fillStyle='#FFFDF4';c.beginPath();c.ellipse(x,y+20,5,8,0,0,7);c.fill()}}
const FC={};function mou(k){if(!FC[k]){const c=FC[k]=calque(80,80),e=c.getContext('2d');e.filter='blur(5px)';e.fillStyle=k;e.fillRect(18,26,44,28)}return FC[k]}
function confettis(t){const haut=M?660:440;CONF.forEach((c,i)=>{const y=((c.y+t*c.v)%1)*2100-90,s=9+20*c.z*c.z,x=c.x+34*Math.sin(t*1.3+c.p),vis=x<830||M?Math.max(clamp((240-y)/50),clamp((y-haut+20)/50)):1;if(vis<.01)return;g.save();g.translate(x,y);g.rotate(c.p+t*1.6*(i%2?1:-1));g.scale(1,Math.cos(t*3.1+c.p));g.globalAlpha=.95*vis;if(c.z>.93)g.drawImage(mou(c.k),-40,-40);else{g.fillStyle=c.k;g.fillRect(-s/2,-s*.3,s,s*.6)}g.restore()})}
function rue(t){const G=M==='reveillon'?{mot:'31',h:520,l:330,X:[330,752],K:[J,R],y:1400,g:130}:{mot:A,h:400,l:208,X:[156,412,668,924],K:[R,J,I,'#EE7F6B'],y:1120,g:0};g.drawImage(im('rue'),0,0,W,H);g.save();g.globalCompositeOperation='multiply';g.fillStyle=deg(g,0,0,0,H,[[0,'#3A3F86'],[.3,'#A587A0'],[.62,'#E2B69C'],[1,'#7A5F7E']]);g.fillRect(0,0,W,H);g.restore();if(M==='reveillon'){g.fillStyle=deg(g,0,0,0,820,[[0,N+'66'],[.55,N+'B0'],[1,N+'00']]);g.fillRect(0,0,W,820)}etoiles(g,t,90,420,3);
 g.save();g.globalCompositeOperation='lighter';halo(g,540,900,760,'#FF9F4577',.55);halo(g,540,1560,620,'#FFB45A66',.5);g.restore();
 guirlande(g,-30,560+G.g,1110,470+G.g,120,17,t,1);guirlande(g,-30,30,1110,190,70,16,t,2);guirlande(g,1110,20,560,-40,150,8,t,0);
 const{h,l,X,K}=G;AMP=AMP||ampoules(h,l,G.mot);
 [...G.mot].forEach((d,i)=>{const b=.02*Math.sin(t*1.1+i*1.7),y=G.y+(i%2?26:0);g.save();g.translate(X[i],560+G.g);g.rotate(b);g.translate(0,y-560-G.g);g.strokeStyle='#0A1420';g.lineWidth=3;[-60,60].forEach(k=>{const u=(X[i]+k+30)/1140,yg=560+G.g-90*u+480*u*(1-u);g.beginPath();g.moveTo(k,yg-y);g.lineTo(k,-h+12);g.stroke()});
  g.save();g.shadowColor='#000A';g.shadowBlur=40;g.shadowOffsetY=26;g.fillStyle='#3A1420';chiffre(g,d,10,12,l,h);g.restore();for(let k=9;k>0;k--){g.fillStyle='#5A2130';chiffre(g,d,k,k*1.1,l,h)}g.fillStyle=K[i];chiffre(g,d,0,0,l,h);
  AMP[i].forEach(([x,yy],n)=>{const a=.72+.28*Math.sin(t*6-n*.35-i);g.save();g.globalCompositeOperation='lighter';halo(g,x,yy,21,'#FFD27AAA',a*.8);g.restore();g.fillStyle='#00000030';g.beginPath();g.arc(x+1,yy+2,7.4,0,7);g.fill();g.fillStyle=a>.62?'#FFFDF2':'#FFE2A0';g.beginPath();g.arc(x,yy,6.4,0,7);g.fill()});g.restore()});
 confettis(t)}
// ---------- 4. trois lanternes portent les reponses
function cabane(t){g.fillStyle=N;g.fillRect(0,0,W,H);g.drawImage(im('cabane'),0,0);g.save();g.globalCompositeOperation='multiply';g.fillStyle=deg(g,0,0,0,1110,[[0,'#16245A'],[.45,'#6A4F96'],[.75,'#D98A86'],[1,'#7A5A8A']]);g.fillRect(0,0,W,1110);g.restore();
 g.fillStyle=deg(g,0,760,0,1110,[[0,N+'00'],[1,N]]);g.fillRect(0,760,W,360);etoiles(g,t,110,460,4);
 LAN.forEach((l,i)=>{const y=1100-((l.y*1300+t*l.v*1300)%1300),s=10+44*l.z,x=l.x+Math.sin(t*.7+l.p)*14*l.z;const a=clamp((1060-y)/160)*clamp((y+150)/140)*Math.max(clamp((y-500)/90),clamp((170-y)/90));if(a>.01)lanterne(g,x,y,s,a,Math.sin(t*.8+l.p)*.09,.85+.15*Math.sin(t*9+i*2))});
 'ABC'.split('').forEach((k,i)=>{const y=1010+i*188+7*Math.sin(t*1.1+i*1.9),x=158;lanterne(g,x,y,98,1,.05*Math.sin(t*.8+i*2),.92+.08*Math.sin(t*9+i));g.save();g.translate(x,y+4);g.rotate(.05*Math.sin(t*.8+i*2));g.font='600 92px G';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#4A1512';g.fillText(k,0,10);g.restore()})}
// ---------- 5. la barque au lever du jour
const ECL=(()=>{const r=graine(23);return[...Array(90)].map(()=>[r()*W,1500+r()*380,r()*6.3,r()])})();
function barque(t){g.drawImage(im('barque'),0,0);g.fillStyle=deg(g,0,0,0,900,[[0,N],[.55,N+'C8'],[1,N+'00']]);g.fillRect(0,0,W,900);g.fillStyle=deg(g,0,1280,0,H,[[0,N+'00'],[.4,N+'A0'],[1,N+'D0']]);g.fillRect(0,1280,W,640);etoiles(g,t,70,420,6);
 g.save();g.globalCompositeOperation='lighter';ECL.forEach(([x,y,p,z])=>{const a=Math.pow(Math.max(0,Math.sin(t*2.4+p)),6);if(a>.05){halo(g,x,y,10+12*z,'#FFE9A888',a);g.fillStyle='#FFF8DE';g.globalAlpha=a;g.fillRect(x-9-9*z,y-1,18+18*z,2.4);g.globalAlpha=1}});g.restore();
 guirlande(g,-30,30,1110,150,80,16,t,2);guirlande(g,1110,20,520,-40,150,8,t,0);confettis(t)}
const SC={fort,mer,rue,cabane,barque}[window.SCENE];
window.draw=t=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.filter='none';SC(t)};
