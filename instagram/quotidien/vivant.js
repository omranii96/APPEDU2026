/* Decoupe une story en calques pour vivant.py : masques des fonds, mascotte a part, textes qui arrivent un par un (images transparentes).
   node vivant.js PAGE.html DOSSIER SECONDES_D_ARRIVEE */
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const FPS=30,W=1080,H=1920;
const preparer=duree=>{
  const S=e=>getComputedStyle(e),R=e=>e.getBoundingClientRect(),tous=[...document.body.querySelectorAll('*')].filter(e=>!['STYLE','SCRIPT'].includes(e.tagName));
  const fonds=tous.filter(e=>/url\("?file:.*(cover)/.test(e.style.background||e.getAttribute('style')||'')&&/cover/.test(S(e).backgroundSize)&&R(e).width>=1000&&R(e).height>=1800);
  const masque=e=>{for(let x=e;x&&x!==document.body;x=x.parentElement){const m=S(x).webkitMaskImage;if(m&&m!=='none')return m}return''};
  window.__fonds=fonds;window.__mascottes=[...document.images].filter(i=>/\/mascotte\//.test(i.src));
  const infos=fonds.map(e=>({filtre:S(e).filter==='none'?'':S(e).filter,masque:masque(e),photo:decodeURIComponent((S(e).backgroundImage.match(/file:\/\/([^"')]+)/)||[])[1]||''),pos:S(e).backgroundPosition}));
  fonds.forEach(e=>e.style.background='transparent');document.documentElement.style.background=document.body.style.background='transparent';
  // unites de texte : on descend tant que des morceaux sont empiles de haut en bas
  const texte=e=>[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()),plein=e=>(e.textContent.trim()||e.querySelector('img,svg')||/^(IMG|svg)$/.test(e.tagName))&&R(e).height>2&&R(e).height<1700;
  const unites=(e,n)=>{const k=[...e.children].filter(x=>!['STYLE','BR'].includes(x.tagName)&&plein(x));if(n<5&&!texte(e)&&k.length&&(k.length===1?R(e).height>150:k.length>=6||k.every(x=>R(x).height>400)||k.every((x,i)=>!i||S(x).position==='absolute'||R(x).top>=R(k[i-1]).bottom-14)))return k.flatMap(x=>unites(x,n+1));return[e]};
  let U=[...document.body.children].filter(e=>e.tagName!=='STYLE'&&plein(e)&&!window.__mascottes.includes(e)).flatMap(e=>unites(e,0)).filter(e=>!window.__mascottes.includes(e));
  U.sort((a,b)=>R(a).top-R(b).top||R(a).left-R(b).left);
  const vite=duree<1.2,pas=Math.min(.16,(duree-.75)/Math.max(1,U.length)),anim=[];
  U.forEach((e,i)=>{const t0=.12+i*pas,nu=e.classList.contains('t')&&!e.children.length&&!vite;
    if(nu){const L=[...e.textContent].map(c=>{const s=document.createElement('span');s.textContent=c===' '?'\u00a0':c;s.style.display='inline-block';return s});e.textContent='';L.forEach(s=>e.append(s));L.forEach((s,k)=>anim.push({e:s,t0:t0+k*.03,d:.62,dy:70,r:9}))}
    else{const st=S(e);if(st.display==='inline')e.style.display='inline-block';anim.push({e,t0,d:vite?.4:.62,dy:vite?18:46,dx:0,base:st.transform==='none'?'':st.transform})}});
  // les grandes temperatures montent
  const N=vite?[]:tous.filter(e=>!e.children.length&&/^-?\d+°$/.test(e.textContent.trim())&&parseFloat(S(e).fontSize)>=60).map(e=>{e.style.display='inline-block';e.style.minWidth=R(e).width+'px';e.style.textAlign='right';e.style.fontVariantNumeric='tabular-nums';return{e,v:parseInt(e.textContent),t0:.7,d:1.3}});
  const ease=x=>x<=0?0:x>=1?1:1-Math.pow(2,-10*x)*(1-x);
  window.__t=t=>{anim.forEach(a=>{const p=ease((t-a.t0)/a.d);a.e.style.opacity=Math.min(1,Math.max(0,(t-a.t0)/(a.d*.5)));a.e.style.transform=p>=1?(a.base||'none'):`${a.base||''} translateY(${((1-p)*a.dy).toFixed(2)}px) rotate(${((1-p)*(a.r||0)).toFixed(2)}deg)`});N.forEach(n=>n.e.textContent=Math.round(n.v*ease((t-n.t0)/n.d))+'°')};
  return{fonds:infos,fin:Math.max(.5,...anim.map(a=>a.t0+a.d),...N.map(n=>n.t0+n.d)),unites:U.length}};
(async()=>{const[page,out,duree]=process.argv.slice(2),b=await chromium.launch(),url='file://'+path.resolve(page);
  const ouvrir=async()=>{const p=await b.newPage({viewport:{width:W,height:H}});await p.goto(url);await p.evaluate(()=>document.fonts.ready);const i=await p.evaluate(preparer,+duree);return[p,i]};
  const[p,infos]=await ouvrir(),photo=(p,f)=>p.screenshot({path:path.join(out,f),omitBackground:true});
  infos.mascotte=await p.evaluate(()=>{const m=window.__mascottes;if(!m.length)return null;const r=m[0].getBoundingClientRect();return{x:r.x,y:r.y,w:r.width,h:r.height,n:m.length}});
  const n=Math.ceil(infos.fin*FPS)+1,cadres=async(p,k,pas)=>{await p.evaluate(()=>window.__mascottes.forEach(m=>m.style.visibility='hidden'));for(let i=k;i<n;i+=pas){await p.evaluate(t=>window.__t(t),i/FPS);await photo(p,`t${String(i).padStart(3,'0')}.png`)}};
  const annexe=async()=>{const[q]=await ouvrir();
    await q.addStyleTag({content:'.__cache *{visibility:hidden!important}.__cache .__vu{visibility:visible!important}'});await q.evaluate(()=>{document.body.classList.add('__cache');window.__mascottes.forEach(m=>m.classList.add('__vu'))});if(infos.mascotte)await photo(q,'mascotte.png');
    for(let i=0;i<infos.fonds.length;i++)if(infos.fonds[i].masque){await q.setContent(`<body style="margin:0;background:#000"><div style='width:${W}px;height:${H}px;background:#fff;-webkit-mask-image:${infos.fonds[i].masque}'></div>`);await q.screenshot({path:path.join(out,`m${i}.png`)})}};
  const autres=await Promise.all([ouvrir(),ouvrir()]);
  await Promise.all([cadres(p,0,3),cadres(autres[0][0],1,3),cadres(autres[1][0],2,3),annexe()]);
  infos.images=n;fs.writeFileSync(path.join(out,'infos.json'),JSON.stringify(infos));await b.close()})().catch(e=>{console.error(e);process.exit(1)});
