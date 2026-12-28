const fs=require('fs');const {JSDOM,VirtualConsole}=require('jsdom');
const html=fs.readFileSync(process.argv[2],'utf8');const script=html.match(/<script type="module">([\s\S]*)<\/script>/)[1];
const errors=[];const vc=new VirtualConsole();vc.on('jsdomError',e=>errors.push(String(e.message||e)));vc.on('error',(...a)=>errors.push(a.join(' ')));
const dom=new JSDOM(html.replace(/<script type="module">[\s\S]*<\/script>/,''),{runScripts:'outside-only',pretendToBeVisual:true,virtualConsole:vc,url:'https://example.github.io/'});
const w=dom.window; w.addEventListener('error',e=>errors.push(e.error?.stack||e.message));
w.eval(script);
setTimeout(()=>{const d=w.document;
 d.getElementById('pTitle').value='Demo test listing';d.getElementById('pPrice').value='600';d.getElementById('pContact').value='demo@example.com';d.getElementById('pAddress').value='1 Test road';
 d.getElementById('pSave').click();
 const again=()=>{};
 console.log(JSON.stringify({status:d.getElementById('pStatus').textContent,cards:d.querySelectorAll('#results .listing').length,
  footer:d.getElementById('fContact').textContent.trim().slice(0,60),
  notice:d.getElementById('notice').hidden?'':d.getElementById('noticeMsg').textContent,
  ownerTabVisible:!d.getElementById('ownerTab').hidden,
  errors},null,1));setTimeout(()=>process.exit(0),200);},900);

