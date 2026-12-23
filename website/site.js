const menu=document.querySelector('#menu'),nav=document.querySelector('nav')
function show(open){menu.setAttribute('aria-expanded',String(open));nav.classList.toggle('open',open)}
menu.onclick=()=>show(!nav.classList.contains('open'))
document.addEventListener('click',e=>{if(!menu.contains(e.target))show(false)})
document.addEventListener('keydown',e=>{if(e.key==='Escape')show(false)})
const links=[...nav.querySelectorAll('a')]
function active(){
 const current=links.filter(a=>document.querySelector(a.hash).getBoundingClientRect().top<130).pop()
 links.forEach(a=>a.classList.toggle('on',a===current))
}
active();addEventListener('scroll',active,{passive:true})
const movie=document.querySelector('video')
document.querySelector('#watch').onclick=()=>{movie.scrollIntoView({block:'center'});movie.play().catch(()=>movie.focus())}
async function releases(repo){
 const url='https://api.github.com/repos/misakirere945-oss/'+repo+'/releases?per_page=6'
 const r=await fetch(url,{signal:AbortSignal.timeout(6000)})
 if(!r.ok)throw Error()
 return (await r.json()).filter(x=>x.published_at&&!x.draft&&x.html_url.startsWith('https://github.com/misakirere945-oss/'+repo+'/releases/tag/'))
}
if(location.protocol==='https:') Promise.all(['Nietono','CPYMO--NDS-port'].map(releases)).then(groups=>{
 if(groups.some(g=>!g.length))return
 const f=document.createDocumentFragment()
 for(const item of groups.flat().sort((a,b)=>Date.parse(b.published_at)-Date.parse(a.published_at)).slice(0,6)){
 const a=document.createElement('a'),d=document.createElement('time')
 a.href=item.html_url;d.dateTime=item.published_at
 d.textContent=new Date(item.published_at).toLocaleDateString('sv-SE',{timeZone:'Asia/Shanghai'})
 a.append(d,item.name||item.tag_name);f.append(a)
 }
 document.getElementById('feed').replaceChildren(f)
}).catch(()=>{})
