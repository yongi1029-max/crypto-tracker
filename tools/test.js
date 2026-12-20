// 用法：JSDOM=/tmp/jsd/node_modules/jsdom node tools/test.js <網站資料夾>　輸出不能有 PAGE ERROR 或 WIN ERROR
const {JSDOM}=require(process.env.JSDOM||'jsdom');const fs=require('fs');
let html=fs.readFileSync((process.argv[2]||'.')+'/index.html','utf8').replace('<script src="lwc.js"></script>','<script>window.__stub=1</script>');
const data=fs.readFileSync((process.argv[2]||'.')+'/data.json');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'https://x.test/',beforeParse(w){
 const P=()=>new Proxy(function(){},{get:(t,k)=>k==='then'?undefined:P(),apply:()=>P()});
 let calls=0;const series=()=>({setData(d){calls++;if(!Array.isArray(d))throw Error('bad');for(let i=1;i<d.length;i++){if(typeof d[i].time==='string'?d[i].time<=d[i-1].time:d[i].time<=d[i-1].time)throw Error('time order '+JSON.stringify(d[i-1])+JSON.stringify(d[i]));if(d[i].value!==undefined&&!isFinite(d[i].value))throw Error('nan value');}},createPriceLine(){},priceScale(){return{applyOptions(){}}},applyOptions(){}});
 w.LightweightCharts={createChart:()=>({addCandlestickSeries:series,addLineSeries:series,addHistogramSeries:series,timeScale:()=>({fitContent(){},subscribeVisibleLogicalRangeChange(){},setVisibleLogicalRange(){}}),remove(){},applyOptions(){}})};
 w.ResizeObserver=class{observe(){}};w.matchMedia=()=>({matches:false,addEventListener(){}});w.scrollTo=()=>{};w.HTMLElement.prototype.scrollIntoView=function(){};
 w.fetch=async()=>({body:{getReader(){let d=false;return{read:async()=>d?{done:true}:(d=true,{done:false,value:new Uint8Array(data)})}}}});
 w.TextDecoder=TextDecoder;
 w.console.error=(...a)=>{console.log('PAGE ERROR',...a.map(x=>x&&x.stack||x))};
 w.addEventListener('error',e=>console.log('WIN ERROR',e.message));
}});
const w=dom.window;
setTimeout(async()=>{
 for(const h of ['overview','deriv','news','market','coin-eth','coin-link','compare','cycle','heatmap','portfolio','tools','about']){
  w.location.hash=h;await new Promise(r=>setTimeout(r,60));
  const sec=[...w.document.querySelectorAll('main>section')].find(s=>!s.hidden);
  console.log(h,'->',sec&&sec.id,sec&&sec.textContent.replace(/\s+/g,' ').slice(0,160));
 }
 // interactions
 w.document.querySelector('#curSeg button[data-v=TWD]').click();await new Promise(r=>setTimeout(r,30));
 w.location.hash='coin-btc';await new Promise(r=>setTimeout(r,60));
 for(const r of ['全部','1M','3Y']){w.document.querySelector(`#cRange [data-r="${r}"]`).click()}
 w.document.querySelector('#cOpt [data-o=BB]').click();w.document.querySelector('#cOpt [data-o=LOG]').click();
 console.log('coin', w.document.querySelector('#cPrice').textContent, w.document.querySelector('#cSig').textContent.slice(0,200));
 w.location.hash='market';await new Promise(r=>setTimeout(r,60));
 w.document.querySelector('#mkTable th[data-k=m]').click();w.document.querySelector('[data-w=SOL]').click();
 w.document.querySelector('#mkShow').value='watch';w.document.querySelector('#mkShow').dispatchEvent(new w.Event('change'));
 console.log('watch rows',w.document.querySelectorAll('#mkTable tbody tr').length);
 w.location.hash='portfolio';await new Promise(r=>setTimeout(r,60));
 w.document.querySelector('#pfQty').value='0.5';w.document.querySelector('#pfCost').value='2000000';w.document.querySelector('#pfForm').dispatchEvent(new w.Event('submit',{cancelable:true}));
 console.log('pf',w.document.querySelector('#pfSum').textContent);
 w.location.hash='tools';await new Promise(r=>setTimeout(r,60));
 w.document.querySelector('#dcFreq').value='w';w.document.querySelector('#dcFreq').dispatchEvent(new w.Event('change'));
 console.log('dca',w.document.querySelector('#dcOut').textContent,'|',w.document.querySelector('#cvBack').textContent);
 w.location.hash='cycle';await new Promise(r=>setTimeout(r,60));
 console.log('cy',w.document.querySelector('#cyKpi').textContent,'|',w.document.querySelector('#cyTable').textContent);
 w.location.hash='overview';await new Promise(r=>setTimeout(r,60));
 console.log('ov',w.document.querySelector('#ovTitle').textContent,'|',w.document.querySelector('#ovKpi').textContent);
 // derivatives & news interactions
 w.location.hash='deriv';await new Promise(r=>setTimeout(r,60));
 const D=w.document;
 console.log('dvKpi',D.querySelector('#dvKpi').textContent.replace(/\s+/g,' '));
 console.log('perp rows',D.querySelectorAll('#dvPerp tbody tr').length,'first',D.querySelector('#dvPerp tbody tr').textContent.replace(/\s+/g,' '));
 D.querySelector('#dvSort [data-k=fr]').click();await new Promise(r=>setTimeout(r,20));
 console.log('sort fr first',D.querySelector('#dvPerp tbody tr td').textContent);
 D.querySelector('#dvLiqW [data-lw="0"]').click();await new Promise(r=>setTimeout(r,20));
 console.log('liq 1h BTC',D.querySelector('#dvLiq tbody tr').textContent.replace(/\s+/g,' '),'watch',w.localStorage.getItem('watch'));
 console.log('oi bars',D.querySelectorAll('#dvOi .bar').length,'etf bars',D.querySelectorAll('#dvEtf .bar').length,'etf note',D.querySelector('#dvEtfNote').textContent.slice(0,80));
 w.document.querySelector('#curSeg button[data-v=TWD]').click();await new Promise(r=>setTimeout(r,30));
 console.log('TWD kpi',D.querySelector('#dvKpi').textContent.replace(/\s+/g,' ').slice(0,120));
 w.document.querySelector('#curSeg button[data-v=USD]').click();await new Promise(r=>setTimeout(r,30));
 w.location.hash='news';await new Promise(r=>setTimeout(r,60));
 console.log('news items',D.querySelectorAll('#nwList .nitem').length);
 {const cb=[...D.querySelectorAll('#nwCats [data-c]')];const c=cb[cb.length-1];c.click();await new Promise(r=>setTimeout(r,20));
 console.log('category',c.dataset.c,'items',D.querySelectorAll('#nwList .nitem').length);}
 w.location.hash='overview';await new Promise(r=>setTimeout(r,60));
 console.log('ov der',D.querySelector('#ovDer').textContent.replace(/\s+/g,' ').slice(0,140),'ov news',D.querySelectorAll('#ovNews .nitem').length);
 w.location.hash='about';await new Promise(r=>setTimeout(r,60));
 console.log('src rows',D.querySelectorAll('#srcTable tbody tr').length);
 process.exit(0)},300);
