const data=window.PROJECT_DATA;
const main=document.querySelector('main');
document.querySelector('.skip').addEventListener('click',e=>{e.preventDefault();main.focus();main.scrollIntoView()});
const categories=[
 {id:'combat',en:'COMBAT DESIGN',desc:'读招、闪避、追击。让每一次交锋都有回应。',image:'core-battle-hq.jpg'},
 {id:'levels',en:'LEVEL DESIGN',desc:'一个白盒，一个地编。走通两段走廊战斗。',image:'scene-concept-01-hq.jpg'},
 {id:'systems',en:'SYSTEM DESIGN',desc:'从基础移动到时间能力，连接完整体验。',image:'scene-concept-04-hq.jpg'},
 {id:'story',en:'STORY & ART',desc:'一个人的救援，与被改写的未来。',image:'character-concept-fighter-hq.jpg'}
];
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const rich=esc;
const flat=c=>c.items.map(([kind,args])=>args.flat(5).join(' ')).join(' ');
const imageFor=id=>id==='reviews'?'core-battle-hq.jpg':categories.find(c=>c.id===id)?.image||'cover-hero-hq.jpg';
let observer;
function milestone(){return `<section class="milestone" id="milestone"><div><span class="eyebrow">NEXT MILESTONE / 2026</span><h2>12.15<span>中期毕设汇报</span></h2><p>先把基础体验连接起来。当前交付以可操作、可播放、可走通为准。</p><a class="text-link" href="#/milestone">查看交付与验收要求</a></div><div class="milestone-list"><a class="milestone-item" href="#/systems/systems-1"><div><h3>基础 Locomotion</h3><p>完善移动、起停、转向与碰撞。</p></div><span class="pill">当前交付</span></a><a class="milestone-item" href="#/combat/combat-11"><div><h3>战斗动画 · 第一版</h3><p>先对齐基础攻击与最高优先级闪避。</p></div><span class="pill">当前交付</span></a><a class="milestone-item" href="#/levels/levels-1"><div><h3>两个可走通关卡</h3><p>一关白盒、一关地编，主要展示走廊横版战斗。</p></div><span class="pill">当前交付</span></a></div></section>`}
function home(){return `<section class="hero"><img src="assets/cover-hero-hq.jpg" alt="THELOOPMAN 概念图：红色竞技空间中，主角面对戴面具的敌群" fetchpriority="high"><div class="hero-content wrap"><span class="eyebrow">A FIGHT AGAINST TIME</span><h1>THELOOPMAN</h1><h2>回到过去，改变未来</h2><p>回到过去，穿过敌群，寻找救回爱人的可能。<br>这里记录我们如何把这个故事，变成可以游玩的世界。</p><div class="actions"><a class="button primary" href="#/categories">浏览项目需求</a><a class="button" href="#/milestone">12.15 中期交付</a></div></div><div class="hero-meta">PROJECT DESIGN ARCHIVE<strong>工作草案 / v0.8</strong></div></section><div class="wrap"><section class="intro"><div class="intro-word">THE<em>LOOP</em>MAN<small>PROJECT DESIGN ARCHIVE</small></div><div><p>单人第三人称近战动作游戏。以闪避与完美闪避为防御核心，以圆环、追击和处决连接战斗；时间的改变则推动人物与世界的变化。</p><a class="text-link" href="#/overview">阅读项目总纲与制作计划</a><a class="text-link review-entry" href="#/reviews">会议评审与执行清单</a></div></section><section id="categories"><div class="section-heading"><div><span class="eyebrow">EXPLORE THE PROJECT</span><h2>策划案</h2></div></div><div class="cards">${categories.map(c=>`<a class="category-card" href="#/${c.id}" aria-label="查看${data[c.id].label}"><img src="assets/${c.image}" alt="" loading="lazy"><span class="card-type">${c.en}</span><h3>${data[c.id].label}</h3><span class="button">查看${data[c.id].label}</span></a>`).join('')}</div></section>${milestone()}</div>`}
function renderItem([kind,args]){
 if(kind==='p')return `<p>${rich(args[0])}</p>`;
 if(kind==='h')return `<h3>${rich(args[0])}</h3>`;
 if(kind==='table')return `<div class="table-scroll" tabindex="0" role="region" aria-label="${esc(args[0].join('、'))}，可横向滚动"><table><thead><tr>${args[0].map(x=>`<th scope="col">${rich(x)}</th>`).join('')}</tr></thead><tbody>${args[1].map(row=>`<tr>${row.map(x=>`<td>${rich(x)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
 if(kind==='link'&&/^https:\/\//.test(args[1]))return `<p><a class="source-link" href="${esc(args[1])}" target="_blank" rel="noopener">${esc(args[0])}</a></p>`;
 return '';
}
function chapter(c,id){return `<article class="chapter" id="${c.id}"><div class="chapter-heading"><h2>${rich(c.title)}</h2><button class="chapter-link" data-copy="${id}/${c.id}" aria-label="复制${esc(c.title)}的链接">复制链接</button></div>${c.items.map(renderItem).join('')}${c.gallery?`<div class="gallery">${c.gallery.map(([img,label])=>`<figure><a href="assets/${img}" target="_blank" rel="noopener" aria-label="查看${label}原图"><img src="assets/${img}" alt="${label}" loading="lazy"></a><figcaption>${label}</figcaption></figure>`).join('')}</div>`:''}</article>`}
function titleBlock(title,desc,img,crumb){return `<section class="reader-title"><img src="assets/${img}" alt="THELOOPMAN 项目概念图"><div class="wrap"><div class="breadcrumbs"><a href="#/">项目档案</a><span>/</span><a href="#/">THELOOPMAN</a><span>/</span>${crumb||title}</div><h1>${title}</h1><p class="article-date">2026年12月8日 <span>内容基线 v0.8</span></p><p class="article-lead">${desc}</p></div></section>`}
function reader(id){const p=data[id];return `${titleBlock(p.label,p.desc,imageFor(id))}<div class="wrap reader-layout"><div class="document"><nav class="doc-tabs" aria-label="策划分册">${[...categories,{id:'overview'},{id:'reviews'}].map(c=>`<a href="#/${c.id}" class="${c.id===id?'current':''}" ${c.id===id?'aria-current="page"':''}>${data[c.id].label.replace('与制作计划','')}</a>`).join('')}</nav><div class="doc-toolbar"><p>设定状态以文中标注为准</p><div class="reader-tools">${id==='reviews'?'<button id="deck-start">演示模式</button>':''}<button id="within-search">搜索本册</button></div></div><details class="chapter-index"><summary>本册目录 <span>${p.chapters.length} 个章节</span></summary><nav class="toc" aria-label="章节目录">${p.chapters.map(c=>`<a href="#/${id}/${c.id}" data-chapter="${c.id}">${esc(c.title)}</a>`).join('')}</nav></details>${p.chapters.map(c=>chapter(c,id)).join('')}</div></div>`}
let activePage='';
function route(){if(location.hash==='#/levels/levels-2'){location.replace('#/combat/combat-camera');return}const [id='',target]=location.hash.replace(/^#\/?/,'').split('/');const isHome=['','categories'].includes(id);const page=isHome?'home':id;
 if(page!==activePage){observer?.disconnect();document.body.classList.toggle('reader',!isHome);main.className='';
 if(isHome){main.innerHTML=home();document.title='THELOOPMAN — 项目需求档案'}
 else if(data[id]){main.innerHTML=reader(id);document.title=`${data[id].label} — THELOOPMAN`}
 else if(id==='milestone'){main.className='milestone-page';main.innerHTML=titleBlock('12.15 中期交付','2026 年 12 月 15 日 · 聚焦基础移动、首版战斗动画与两个可走通关卡。','level-blockout-hq.jpg')+`<div class="wrap">${milestone()}${chapter(data.overview.chapters[3],'overview')}${chapter(data.levels.chapters[0],'levels')}</div>`;document.title='中期交付 — THELOOPMAN'}
 else {main.innerHTML='<div class="wrap error-page"><h1>没有找到这个档案。</h1><a class="button" href="#/">返回项目首页</a></div>';document.title='档案未找到 — THELOOPMAN'}
 activePage=page;main.querySelector('#deck-start')?.addEventListener('click',openDeck);window.scrollTo({top:0,behavior:'instant'});main.querySelector('.mobile-toc')?.addEventListener('change',e=>{if(e.target.value)location.hash='/'+e.target.value});main.querySelector('#within-search')?.addEventListener('click',()=>openSearch(id));
 if(data[id]){observer=new IntersectionObserver(entries=>{for(const e of entries)if(e.isIntersecting){document.querySelectorAll('.toc a').forEach(a=>a.classList.toggle('selected',a.dataset.chapter===e.target.id))}},{rootMargin:'-110px 0px -65% 0px',threshold:0});document.querySelectorAll('.chapter').forEach(c=>observer.observe(c))}
 }
 document.querySelectorAll('[data-nav]').forEach(a=>a.classList.toggle('active',a.dataset.nav===page));
 if(target||id==='categories'){requestAnimationFrame(()=>document.getElementById(target||'categories')?.scrollIntoView({behavior:'smooth'}))}
 else if(page===activePage&&isHome&&id==='')window.scrollTo({top:0,behavior:'smooth'});
}
window.addEventListener('hashchange',route);route();
function toast(text){const el=document.querySelector('#toast');el.textContent=text;el.classList.add('show');setTimeout(()=>el.classList.remove('show'),2200)}
main.addEventListener('click',async e=>{const b=e.target.closest('[data-copy]');if(!b)return;const url=new URL(location.href);url.hash='/'+b.dataset.copy;try{await navigator.clipboard.writeText(url.href);toast('章节链接已复制')}catch{location.hash='/'+b.dataset.copy;toast('已定位章节，可复制地址栏链接')}});
const dialog=document.querySelector('dialog'),searchInput=document.querySelector('#search-input');let searchScope='',returnFocus;
const searchEntries=Object.entries(data).flatMap(([id,p])=>p.chapters.map(c=>({id,chapter:c,label:p.label,text:c.title+' '+flat(c)})));
function openSearch(scope=''){returnFocus=document.activeElement;searchScope=scope;searchInput.value='';document.querySelector('#search-title').textContent=scope?'搜索'+data[scope].label:'搜索项目需求';dialog.showModal();search();searchInput.focus()}
function closeSearch(){dialog.close();returnFocus?.focus()}
document.querySelector('#search-open').addEventListener('click',()=>openSearch());document.querySelector('#search-close').addEventListener('click',closeSearch);
dialog.addEventListener('click',e=>{if(e.target===dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)closeSearch()}});
document.addEventListener('keydown',e=>{if((e.key==='/'||((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'))&&!/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)){e.preventDefault();if(!dialog.open)openSearch()}});
function highlight(s,q){if(!q)return esc(s);return esc(s).replace(new RegExp(esc(q).replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'ig'),m=>`<mark>${m}</mark>`)}
function search(){const q=searchInput.value.trim().toLowerCase();let results=searchEntries.filter(e=>(!searchScope||e.id===searchScope)&&(!q||e.text.toLowerCase().includes(q)));
 document.querySelector('#search-count').textContent=`${results.length} 个匹配章节`;
 document.querySelector('#search-results').innerHTML=results.length?results.map(e=>{let at=q?e.text.toLowerCase().indexOf(q):0;let start=Math.max(0,at-38);let snippet=e.text.slice(start,start+150);return `<button class="result" data-destination="${e.id}/${e.chapter.id}"><span>${esc(e.label)}</span><h3>${highlight(e.chapter.title,q)}</h3><p>${start?'…':''}${highlight(snippet,q)}${e.text.length>start+150?'…':''}</p></button>`}).join(''):'<p class="empty">没有找到匹配内容，试试更短的关键词。</p>'}
searchInput.addEventListener('input',search);document.querySelector('#search-results').addEventListener('click',e=>{const b=e.target.closest('[data-destination]');if(b){closeSearch();location.hash='/'+b.dataset.destination;route()}});

// Presentation view of the curated review, using the same chapter content.
let deckIndex=0,deckReturnFocus;
function openDeck(){
 deckReturnFocus=document.activeElement;deckIndex=0;
 const el=document.createElement('dialog');el.id='review-deck';el.setAttribute('aria-label','会议评审演示');
 el.innerHTML='<div class="deck-toolbar"><span>THELOOPMAN · 会议评审</span><div><span id="deck-count" aria-live="polite"></span><button id="deck-exit" aria-label="退出演示">退出演示</button></div></div><div class="deck-content" tabindex="0"></div><div class="deck-controls"><button id="deck-prev">上一页</button><p>方向键翻页 · Esc 退出</p><button id="deck-next">下一页</button></div>';
 document.body.append(el);el.showModal();
 el.querySelector('#deck-prev').onclick=()=>deckStep(-1);el.querySelector('#deck-next').onclick=()=>deckStep(1);el.querySelector('#deck-exit').onclick=()=>el.close();
 el.addEventListener('close',()=>{el.remove();deckReturnFocus?.focus()});
 el.addEventListener('keydown',e=>{if(['ArrowRight','PageDown','ArrowLeft','PageUp','Home','End'].includes(e.key)){e.preventDefault();if(e.key==='Home')deckIndex=0;else if(e.key==='End')deckIndex=data.reviews.chapters.length-1;else deckIndex+=['ArrowRight','PageDown'].includes(e.key)?1:-1;renderDeck()}});
 renderDeck();
}
function deckStep(delta){deckIndex+=delta;renderDeck()}
function renderDeck(){
 const chapters=data.reviews.chapters;deckIndex=Math.max(0,Math.min(chapters.length-1,deckIndex));
 const el=document.querySelector('#review-deck');if(!el)return;
 el.querySelector('#deck-count').textContent=(deckIndex+1)+' / '+chapters.length;
 el.querySelector('.deck-content').innerHTML=chapter(chapters[deckIndex],'reviews');
 el.querySelector('.deck-content').scrollTop=0;
 el.querySelector('#deck-prev').disabled=deckIndex===0;el.querySelector('#deck-next').disabled=deckIndex===chapters.length-1;
}
