// Relit une page de QCM rendue et renvoie, pour chaque question,
// la clé de question et les clés d'items, calculées exactement comme la page.
const {chromium}=require('playwright');
(async()=>{
const cid=process.argv[2];
const b=await chromium.launch();
const p=await b.newPage();
await p.goto('http://localhost:8125/q/'+cid+'.html',{waitUntil:'networkidle'});
await p.waitForTimeout(600);
const out=await p.evaluate(()=>{
  function N(s){return s.replace(/\s+/g,' ').trim()}
  function H(s){for(var h=2166136261,i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619);return (h>>>0).toString(36)}
  function own(e){var k=e.cloneNode(true);k.querySelectorAll('.corr,.L,input').forEach(x=>x.remove());return N(k.textContent)}
  const S='.card,.q,.step', g=new Map();
  document.querySelectorAll('.item').forEach(e=>{
    const q=e.parentElement.closest(S)||e.parentElement;
    if(!g.has(q))g.set(q,[]); g.get(q).push(e);
  });
  const res=[];
  g.forEach((I,q)=>{
    const hs=I.map(own).map(H);
    res.push({qkey:H(hs.slice().sort().join('')), items:I.map((e,j)=>({h:hs[j], t:own(e)}))});
  });
  return res;
});
console.log(JSON.stringify(out));
await b.close()})()
