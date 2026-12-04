// 공식 텐서 데이터와 실시간 Hub 조회를 연결해 모델 분석 화면을 구성합니다.
(() => {
'use strict';
const {tr,locale}=window.QwenI18n;
const D = window.QWEN_SNAPSHOT;
if (!D) { document.querySelector('#status').textContent=tr('스냅샷 파일을 불러오지 못했습니다. data/snapshot.js를 확인하세요.'); return; }
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const esc = x => String(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const gb = n => (n/1e9).toLocaleString('en-US',{maximumFractionDigits:2})+' GB';
const bn = n => (n/1e9).toFixed(3)+'B';
const num = n => Number(n||0).toLocaleString('en-US');
const sum = (arr,fn) => arr.reduce((n,t)=>n+fn(t),0);
const cfg = D.config.text_config;
const source = 'https://huggingface.co/'+D.repo;
const pinned = source+'/blob/'+D.revision;
const colors = {linear:'#6f9aff',sparse:'#54d9c2',ngram:'#e9b969',mtp:'#b595f0',vision:'#ed94bc',vocab:'#a7bddc',other:'#8198ac',experts:'#6f9aff',shared:'#7dc6dc',attention:'#54d9c2'};
const categoryNames={experts:'Routed experts',shared:'Shared expert',attention:'Attention',vocab:'Embedding / output',ngram:'n-gram / PLE',mtp:'Multi-token prediction',vision:'Vision encoder',other:'Norm / routing / residual'};
const state={mode:'native',layout:'split',selected:null,tensor:null,panel:'inspect',tab:'architecture',playing:!matchMedia('(prefers-reduced-motion: reduce)').matches,progress:0,speed:1,orbit:false,yaw:-.32,pitch:.22,distance:25,pan:[0,0,0],live:null,activity:'inference',phase:1,phaseTime:0,loopPhase:true,detailLayout:'column',expertView:false,expert:null,showLabels:true,showLinks:true,kvBytes:0};
const bytes=(t,mode=state.mode)=>t.dtype==='BF16'?t.parameters*({native:2,fp8:1,int4:.5}[mode]):t.bytes;
const total=(mode=state.mode)=>sum(D.tensors,t=>bytes(t,mode));
function groupKey(t){
 if(t.category==='ngram')return 'ngram';
 if(t.category==='vision')return 'vision';
 if(t.category==='mtp')return 'mtp';
 const match=t.name.match(/language_model\.layers\.(\d+)\./);
 if(match)return 'L'+match[1];
 return t.name.includes('embed_tokens')?'input':t.name.includes('lm_head')?'output':'other';
}
const groups=new Map();
for(const t of D.tensors){const key=groupKey(t);if(!groups.has(key))groups.set(key,[]);groups.get(key).push(t);}
const groupLabel=key=>key?.startsWith('L')?'Layer '+key.slice(1).padStart(2,'0') : ({ngram:'n-gram / PLE',vision:'Vision encoder',mtp:'MTP · 1 layer',input:'Token embedding',output:'Output head',other:'Other tensors',all:'전체 구조'}[key]||key);
function colorFor(key){return key.startsWith('L')?colors[cfg.layer_types[Number(key.slice(1))]==='full_attention'?'sparse':'linear']:colors[key]||colors.vocab;}
function statsRows(rows){return '<dl>'+rows.map(([k,v])=>`<div><dt>${esc(k)}</dt><dd>${v}</dd></div>`).join('')+'</dl>';}
function activate(selector,value,attr){$$(selector).forEach(b=>b.classList.toggle('active',b.dataset[attr]===value));}
function selectGroup(key){state.selected=key==='all'?null:key;state.tensor=null;state.expert=null;state.expertView=false;state.panel='inspect';state.yaw=-.32;state.pitch=.22;state.distance=state.selected?14:25;state.pan=[0,0,0];renderPanel();updateRail();buildScene();}
function updateRail(){
 const order=['all','output','mtp',...Array.from({length:40},(_,i)=>'L'+(39-i)),'ngram','vision','input','other'];
 $('#rail').innerHTML=tr(order.filter(k=>k==='all'||groups.has(k)).map(k=>`<button data-group="${k}" title="${groupLabel(k)}" class="${(state.selected||'all')===k?'active':''}">${k==='all'?'ALL':k.startsWith('L')?k.slice(1).padStart(2,'0'):({output:'OUT',input:'IN',ngram:'N',vision:'V',mtp:'M',other:'+'}[k])}<i style="background:${colorFor(k)}"></i></button>`).join(''));
 $$('#rail button').forEach(b=>b.onclick=()=>{selectGroup(b.dataset.group);switchTab('architecture');});
}
function renderInspector(){
 const key=state.selected, ts=key?groups.get(key)||[]:D.tensors;
 const selected=state.tensor&&D.tensors.find(t=>t.name===state.tensor);
 let html=`<small>${key?'TENSOR INSPECTOR':'ONE CHECKPOINT / VERIFIED HEADERS'}</small><h2>${key?esc(groupLabel(key)):'이름 너머의<br><em>실제 가중치.</em>'}</h2>`;
 if(key)html+='<button id="overview">← 전체 구조로</button>';
 if(selected){html+=`<h3>선택한 텐서</h3><div class="tensor-name">${esc(selected.name)}</div>`+statsRows([['Shape',selected.shape.map(num).join(' × ')],['Dtype',selected.dtype],['Parameters',num(selected.parameters)],['Native bytes',num(selected.bytes)],['현재 표시',gb(bytes(selected))],['Shard',esc(selected.file)]])+`<a class="source-link" href="${source}/blob/${D.revision}/${selected.file}" target="_blank" rel="noopener">해당 파일의 공식 정보 ↗</a>`;}
 else if(key){const i=key.startsWith('L')?Number(key.slice(1)):null;html+=statsRows([['저장량',gb(sum(ts,bytes))],['Parameters',bn(sum(ts,t=>t.parameters))],['Tensor count',num(ts.length)],...(i!==null?[['Attention',esc(cfg.layer_types[i])],['MoE','256 routed / top 8 + 1 shared']]:[])]);}
 else{html+=`<p class="lead">40개의 하이브리드 레이어.<br>30 linear + 10 sparse attention.</p>`+statsRows([['실제 전체 매개변수',bn(D.summary.parameters)],['네이티브 payload',gb(D.summary.payload_bytes)],['언어 모델 / 활성 · 공식 표기','35B / 3B'],['추가 모듈 · 공식 표기','20B n-gram + 2B MTP'],['최대 문맥',num(cfg.max_position_embeddings)],['전문가 선택','8 / 256 + shared'],['검증한 파일 / 텐서',D.summary.shards+' / '+num(D.summary.tensors)]]);html+='<div class="callout"><p>3B 활성은 전체 모델을 3B 크기로 저장한다는 뜻이 아닙니다. 실제 GPU 메모리는 배치, KV, 실행 엔진, n-gram 오프로딩에 따라 달라집니다.</p></div>';}
 html+=`<h3>${key?'모듈 내 텐서':'전체 텐서 검색'}</h3><label for="tensor-search"><small>NAME / SHAPE / DTYPE</small></label><input id="tensor-search" class="tensor-search" type="search" placeholder="experts, layers.3, ngram…" autocomplete="off"><div id="tensor-count"></div><div id="tensor-list"></div>`;
 $('#panel').innerHTML=tr(html);
 if($('#overview'))$('#overview').onclick=()=>selectGroup('all');
 function results(){const q=$('#tensor-search').value.toLowerCase();const found=ts.filter(t=>t.name.toLowerCase().includes(q));$('#tensor-count').innerHTML=tr(`<small>${num(found.length)} tensors · 최대 80개 표시</small>`);$('#tensor-list').innerHTML=tr(found.slice(0,80).map(t=>`<button class="tensor-item" data-name="${esc(t.name)}">${esc(t.name)}<span>${esc(t.dtype)} · [${t.shape.join(', ')}] · ${gb(bytes(t))}</span></button>`).join(''));$$('.tensor-item').forEach(b=>b.onclick=()=>{state.tensor=b.dataset.name;renderPanel();buildScene();});}
 $('#tensor-search').oninput=results;results();
}
function renderPanel(){
 activate('[data-panel]',state.panel,'panel');
 if(state.panel==='inspect'){renderInspector();return;}
 if(state.panel==='guide')$('#panel').innerHTML=tr(`<small>HOW TO READ THIS ATLAS</small><h2>부피는 저장량.<br><em>빛은 순서.</em></h2><p>블록의 3D 부피는 텐서 payload의 십진 GB에 비례합니다. 모양은 읽기 편하게 배치했으며 실제 칩, 파일 오프셋이나 물리 메모리 위치를 나타내지 않습니다.</p><h3>왼쪽 숫자를 선택하세요</h3><p>레이어를 누르면 해당 레이어의 텐서를 개별 블록으로 펼칩니다. 검사기에서 이름·shape·dtype·바이트와 원본 shard를 확인할 수 있습니다. ALL을 누르면 전체 구조로 돌아옵니다.</p><h3>Qwen의 한 바퀴</h3><p>입력 임베딩 → Layer 00…39 → 출력 head 순서입니다. 3개의 GatedDeltaNet 다음 1개의 sparse attention이 반복됩니다. 20 + 20은 화면 배치이며 encoder/decoder 구분이 아닙니다.</p><h3>n-gram과 MTP</h3><p>공식 카드의 20B n-gram은 두 번째 레이어에 연결됩니다. 텐서 이름의 인덱스는 0부터 시작합니다. MTP와 vision은 주 경로 옆에 따로 표시했습니다. 모든 요청에서 모든 부가 모듈이 실행된다고 가정하지 않습니다.</p><h3>정밀도와 메모리</h3><p>BF16은 헤더로 확인한 저장량입니다. FP8·INT4 버튼은 BF16 텐서만 일괄 변환한 payload 가정입니다. 실제 양자화 체크포인트나 GPU 적합성 보증이 아닙니다. 스케일, 패킹, workspace, KV 메모리는 포함하지 않습니다.</p><h3>키보드와 낮은 사양</h3><p>모든 레이어와 텐서는 버튼으로 선택할 수 있습니다. WebGL2를 지원하지 않으면 Canvas 렌더러로 전환됩니다. 운영체제의 모션 감소 설정은 초기 애니메이션에 반영됩니다.</p>`);
 if(state.panel==='bench'){
 const scores=[['DeepSWE v1.1',61.8],['Terminal Bench 4.1',21.2],['FrontierCode-AA 2.0',16.1],['NL2Repo',51.7],['Work360',42.9],['APEX Agents v1.1',59.0],['AA-Briefcase v1.1 (Elo)',1486],['AutomationBench-AA',57.9],['HealthBench Professional',47.4],['GPQA',86.9],['Chartography',27.8],['VideoIndex',52.9]];
 $('#panel').innerHTML=tr(`<small>MODEL CARD / REPORTED SCORES</small><h2>공식 카드의<br><em>벤치마크.</em></h2><p>Qwen이 공개한 비교 이미지의 Qwen4-35B-A3B 열을 전사했습니다. 이 사이트에서 직접 수행한 평가가 아닙니다. Elo와 다른 점수를 합산하거나 평균 내지 않습니다.</p>${scores.map(([k,v])=>`<div class="bench-row"><span>${k}</span><strong>${v}</strong></div>`).join('')}<div class="callout"><p>프롬프트·에이전트·추론 예산에 따라 결과가 달라집니다. 처리량(tokens/s), TTFT, 실제 GPU 벤치마크는 이 카드에서 확인되지 않아 제시하지 않습니다.</p></div><a class="source-link" href="https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png" target="_blank" rel="noopener">공식 비교 이미지 원본 ↗</a><a class="source-link" href="${pinned}/README.md" target="_blank" rel="noopener">평가 조건·각주 확인 ↗</a><p class="fineprint">TerminalBench / FrontierCode / Briefcase / AutomationBench는 Artificial Analysis, APEX는 Mercor 표기를 따릅니다. Work360은 내부 평가이며 Chartography는 카드의 해상도 조건을 확인하세요.</p>`);
 }
 if(state.panel==='sources')$('#panel').innerHTML=tr(`<small>PROVENANCE / NO REMOTE MODEL CODE</small><h2>데이터가<br><em>온 곳.</em></h2><p>공식 config, Hub API, 파일 트리와 33개 Safetensors 헤더를 사용합니다. 모델 코드를 실행하거나 전체 가중치를 다운로드하지 않습니다.</p>${statsRows([['Revision',esc(D.revision.slice(0,12))],['수집 시각 UTC',esc(new Date(D.fetched_at).toISOString().slice(0,19))],['전송 경로',esc(D.transport_endpoint)],['헤더 검증',num(D.summary.shards)+' shards'],['Payload',num(D.summary.payload_bytes)+' bytes'],['Checkpoint 파일',num(D.summary.checkpoint_file_bytes)+' bytes'],['Likes / downloads',num(state.live?.likes??D.hub.likes)+' / '+num(state.live?.downloads??D.hub.downloads)]])}<a class="source-link" href="${source}" target="_blank" rel="noopener">Qwen 공식 모델 저장소 ↗</a><a class="source-link" href="https://hf-mirror.com/${D.repo}" target="_blank" rel="noopener">중국 접속용 HF mirror ↗</a><a class="source-link" href="${pinned}/config.json" target="_blank" rel="noopener">분석에 사용한 config.json ↗</a><a class="source-link" href="${pinned}/model.safetensors.index.json" target="_blank" rel="noopener">Safetensors 파일 인덱스 ↗</a><a class="source-link" href="data/snapshot.json" download>검증된 전체 텐서 JSON ↓</a><a class="source-link" href="LICENSE-RENDERER">3D 렌더러 MIT 라이선스 · netsin ↗</a><h3>최신 확인의 범위</h3><p>최신 확인은 선택한 Hub에서 현재 revision·config·파일 트리를 다시 읽습니다. 조회 성공과 헤더 스냅샷의 일치 여부를 별도로 표시합니다. 새 revision이면 3D 지도는 검증된 이전 스냅샷을 유지합니다. 새 헤더 감사는 수집 스크립트로 수행합니다.</p><h3>검증 과정</h3><p>각 shape × dtype 바이트 수, 파일 경계, 오프셋 겹침, 인덱스의 텐서명·파일 일치, 총 payload와 index.total_size 일치를 확인했습니다. Hub 집계와의 비교도 테스트합니다.</p>`);
}
function renderStorage(){
 const categories=Object.keys(categoryNames).map(key=>({key,ts:D.tensors.filter(t=>t.category===key)})).filter(c=>c.ts.length);
 $('#storage').innerHTML=tr(`<div class="content-view"><small>02 / STORAGE IS NOT ACTIVE COMPUTE</small><h2>작동하는 3B.<br><em>저장하는 ${bn(D.summary.parameters)}.</em></h2><p>35B LM + 20B n-gram + 2B MTP는 모델 카드의 반올림된 표기입니다. 아래 값은 vision 등 실제 체크포인트 구성요소를 포함한 헤더 집계입니다. I64 보조 텐서도 포함합니다.</p><div class="stats"><div><strong>${gb(total('native'))}</strong><span>BF16 · 검증된 payload</span></div><div><strong>${gb(total('fp8'))}</strong><span>FP8 · 단순 변환 가정</span></div><div><strong>${gb(total('int4'))}</strong><span>INT4 · 단순 변환 가정</span></div></div><small>현재 표시 · ${state.mode.toUpperCase()}</small>${categories.sort((a,b)=>sum(b.ts,bytes)-sum(a.ts,bytes)).map(c=>{const n=sum(c.ts,bytes);return `<div class="bar-row"><div class="bar-caption"><span>${categoryNames[c.key]}</span><span>${gb(n)} · ${(n/total()*100).toFixed(1)}%</span></div><div class="bar-track"><div class="bar-fill" style="width:${n/total()*100}%;background:${colors[c.key]}"></div></div></div>`;}).join('')}<p class="fineprint">GB = 10⁹ bytes. native payload ${num(D.summary.payload_bytes)} bytes (${(D.summary.payload_bytes/2**30).toFixed(2)} GiB). 파일 헤더 ${num(D.summary.header_bytes)} bytes는 막대에서 제외합니다. 양자화 가정에는 scale·zero point·padding이 없으며, 전 모듈을 같은 정밀도로 바꾼 경우입니다.</p><div class="callout"><p>이 수치를 GPU VRAM 요구량으로 사용하지 마세요. CPU n-gram 오프로딩, 실제 quant 지원, KV, 임시 버퍼와 엔진의 메모리 배치를 별도로 확인해야 합니다. 활성 3B만으로 prefill/decode 속도를 계산할 수 없습니다.</p></div></div>`);
}
function renderKV(){
 $('#kv').innerHTML=tr(`<div class="content-view"><small>03 / KV LAB · PARTIAL REFERENCE ONLY</small><h2>문맥이 길어지면.<br><em>KV를 따로 계산합니다.</em></h2><p>10개 full_attention 레이어의 압축하지 않은 dense K/V 분기만 계산하는 기준선입니다. Qwen sparse indexer의 실제 캐시 레이아웃은 서빙 엔진에 따라 달라집니다. 이 결과는 실제 전체 캐시나 VRAM 추정치가 아닙니다.</p><div class="form-row"><label>문맥 길이 · tokens<input id="context-length" type="number" min="1" max="1048576" step="1" value="32768"></label><label>동시 시퀀스 · batch<input id="batch-size" type="number" min="1" max="1024" step="1" value="1"></label><label>KV dtype<select id="kv-dtype"><option value="2">BF16 / FP16 · 2 bytes</option><option value="1">FP8 · 1 byte 가정</option><option value="4">FP32 · 4 bytes</option></select></label><label>계산 범위<select disabled><option>10 sparse-attention layers · dense branch</option></select></label></div><div class="result" aria-live="polite"><small>DENSE K/V BRANCH REFERENCE</small><p><strong id="kv-result"></strong></p><p id="kv-gib"></p></div><div class="formula">tokens × batch × 10 layers × 2 (K,V)<br>× 2 KV heads × 256 head_dim × dtype bytes</div><p id="kv-error" role="alert"></p><div class="callout"><p>선형 레이어 30개의 recurrent state, sparse indexer / 압축 상태, MTP, vision, allocator 및 workspace는 제외합니다. indexer_budget=2048은 모든 캐시가 2048 tokens로 제한된다는 뜻이 아닙니다. FP8 KV의 실제 지원 여부도 엔진별로 확인해야 합니다.</p></div><p class="fineprint">전체 모델을 실행하거나 속도를 측정하지 않습니다. GPU 선택에는 실제 엔진에서 동일한 batch·문맥으로 측정한 결과가 필요합니다.</p></div>`);
 function calc(){const n=Number($('#context-length').value),b=Number($('#batch-size').value),dtype=Number($('#kv-dtype').value);const valid=Number.isInteger(n)&&n>=1&&n<=cfg.max_position_embeddings&&Number.isInteger(b)&&b>=1&&b<=1024;$('#kv-result').textContent=tr(valid?gb(n*b*10*2*cfg.num_key_value_heads*cfg.head_dim*dtype):'—');$('#kv-gib').textContent=tr(valid?(n*b*10*2*cfg.num_key_value_heads*cfg.head_dim*dtype/2**30).toFixed(3)+' GiB · 이 계산 범위에 한정':'');$('#kv-error').textContent=tr(valid?'':'문맥은 1–1,048,576, batch는 1–1,024의 정수로 입력하세요.');state.kvBytes=valid?n*b*10*2*cfg.num_key_value_heads*cfg.head_dim*dtype:0;if(engine)engine.sync(false);}
 ['#context-length','#batch-size','#kv-dtype'].forEach(s=>$(s).oninput=calc);calc();
}
function switchTab(tab){state.tab=tab;activate('[data-tab]',tab,'tab');['architecture','storage','kv'].forEach(id=>$('#'+id).hidden=id!==tab);if(tab==='storage')renderStorage();if(tab==='kv')renderKV();mountStage();buildScene();resize();}
$$('[data-tab]').forEach(b=>b.onclick=()=>switchTab(b.dataset.tab));
$$('[data-panel]').forEach(b=>b.onclick=()=>{state.panel=b.dataset.panel;renderPanel();});
$$('[data-mode]').forEach(b=>b.onclick=()=>{state.mode=b.dataset.mode;activate('[data-mode]',state.mode,'mode');if(state.tab==='storage')renderStorage();buildScene();renderPanel();});
$('#native-size').textContent=tr(gb(total('native')));$('#fp8-size').textContent=tr(gb(total('fp8')));$('#int4-size').textContent=tr(gb(total('int4')));$('#payload-title').textContent=tr(gb(D.summary.payload_bytes));
$('#config-open').onclick=()=>$('#config-dialog').showModal();$('#config-close').onclick=()=>$('#config-dialog').close();$('#config-content').textContent=tr(JSON.stringify(D.config,null,2));$('#config-revision').textContent=tr(D.revision);$('#config-link').href=pinned+'/config.json';
let engine=null;
const stage=$('#stage');
function mountStage(){
 const tab=state.tab;
 if(tab==='architecture')$('#architecture').insertBefore(stage,$('.playback'));else $('#'+tab).prepend(stage);
 stage.classList.toggle('analysis-stage',tab!=='architecture');
 $('.stage-title').hidden=tab!=='architecture'||!!state.selected;
 $('#scene-context').textContent=tr(tab==='kv'?'Dense K/V branch only. Dots illustrate the indexer budget, not measured selections.':tab==='storage'?'Stored tensor payload / one cubic unit = 1 GB':state.selected?'Visual slices preserve the original tensor byte total.':'');
}
function updateSceneControls(){
 const selected=state.tab==='architecture'&&state.selected;
 const ts=groups.get(state.selected)||[],hasExperts=ts.some(t=>t.category==='experts'&&t.shape[0]===cfg.num_experts);
 $('#scene-controls').innerHTML=tr(`<button id="scene-fit">Fit view</button><button id="scene-labels" aria-pressed="${state.showLabels}">Labels</button><button id="scene-links" aria-pressed="${state.showLinks}">Flow</button>${selected?`<button data-detail="column" aria-pressed="${state.detailLayout==='column'}">Columns</button><button data-detail="floor" aria-pressed="${state.detailLayout==='floor'}">Floor</button>${hasExperts?`<button id="expert-view" aria-pressed="${state.expertView}">${cfg.num_experts} experts</button>${state.expertView?`<label>Expert <select id="expert-index"><option value="">All</option>${Array.from({length:cfg.num_experts},(_,i)=>`<option value="${i}" ${state.expert===i?'selected':''}>${i}</option>`).join('')}</select></label>`:''}`:''}<button id="close-detail">Close</button>`:''}`);
 $('#scene-fit').onclick=()=>engine.fit();$('#scene-labels').onclick=()=>{state.showLabels=!state.showLabels;updateSceneControls();};$('#scene-links').onclick=()=>{state.showLinks=!state.showLinks;updateSceneControls();};
 $$('[data-detail]').forEach(b=>b.onclick=()=>{state.detailLayout=b.dataset.detail;buildScene();});
 if($('#expert-view'))$('#expert-view').onclick=()=>{state.expertView=!state.expertView;state.expert=null;buildScene();};
 if($('#expert-index'))$('#expert-index').onchange=e=>{state.expert=e.target.value===''?null:Number(e.target.value);state.tensor=null;buildScene();};
 if($('#close-detail'))$('#close-detail').onclick=()=>selectGroup('all');
}
function buildScene(){if(!engine)return;mountStage();updateSceneControls();engine.sync();}
function resize(){if(engine)engine.resize();}
function inspectTensor(name){state.tensor=name;state.panel='inspect';renderPanel();}
const phaseNames=()=>state.activity==='training'?['Forward','Loss','Backward','Update']:['Prefill','Decode','MTP'];
function renderPhases(){
 $('#phase-buttons').innerHTML=phaseNames().map((name,i)=>`<button data-phase="${i}" class="${i===state.phase?'active':''}">${name}</button>`).join('');
 $$('[data-phase]').forEach(b=>b.onclick=()=>{state.phase=Number(b.dataset.phase);state.phaseTime=0;renderPhases();});
 $('#inference').classList.toggle('active',state.activity==='inference');$('#training').classList.toggle('active',state.activity==='training');
}
function advance(dt){
 if(state.playing){state.phaseTime+=dt*state.speed;if(state.phaseTime>=6){state.phaseTime%=6;if(!state.loopPhase){state.phase=(state.phase+1)%phaseNames().length;renderPhases();}}
  const t=state.phaseTime/6;state.progress=state.activity==='training'?(state.phase===0?t*39:state.phase===2?(1-t)*39:39):(state.phase===2?39:t*39);
 }
 $('#progress').value=Math.floor(state.progress);
 $('#phase').textContent=tr(phaseNames()[state.phase]+' · Layer '+String(Math.floor(state.progress)).padStart(2,'0')+' · schematic');
}
engine=new window.QwenScene($('#atlas'),{state,data:D,groups,cfg,bytes,colorFor,colors,categoryNames,groupLabel,gb,tr,advance,selectGroup,inspectTensor,
 selectExpert:(i,tensor)=>{state.expert=i;if(tensor)inspectTensor(tensor);buildScene();},
 inspectCategory:category=>{state.panel='inspect';renderPanel();$('#tensor-search').value=category==='experts'?'experts':category==='ngram'?'ngram':category==='vision'?'visual':category;$('#tensor-search').dispatchEvent(new Event('input'));}
});
$('#render-status').textContent=engine.renderer.software?'Canvas / compatibility':'WebGL2 / instanced';
$('#reset-camera').onclick=()=>engine.fit();$('#zoom-out').onclick=()=>engine.goal.distance=Math.min(160,engine.goal.distance*1.15);$('#zoom-in').onclick=()=>engine.goal.distance=Math.max(2,engine.goal.distance/1.15);
$('#split').onclick=()=>{state.layout='split';selectGroup('all');$('#split').classList.add('active');$('#tower').classList.remove('active');};$('#tower').onclick=()=>{state.layout='tower';selectGroup('all');$('#tower').classList.add('active');$('#split').classList.remove('active');};
function updatePlay(){$('#play').textContent=state.playing?'Ⅱ':'▶';$('#play').setAttribute('aria-label',tr(state.playing?'애니메이션 일시정지':'애니메이션 재생'));}
$('#play').onclick=()=>{state.playing=!state.playing;updatePlay();};$('#progress').oninput=e=>{state.progress=Number(e.target.value);state.phaseTime=state.progress/39*6;state.playing=false;updatePlay();};$('#speed').onchange=e=>state.speed=Number(e.target.value);$('#orbit').onclick=()=>{state.orbit=!state.orbit;$('#orbit').setAttribute('aria-pressed',String(state.orbit));$('#orbit').classList.toggle('active',state.orbit);};
$('#inference').onclick=()=>{state.activity='inference';state.phase=1;state.phaseTime=0;renderPhases();};$('#training').onclick=()=>{state.activity='training';state.phase=0;state.phaseTime=0;renderPhases();};
$('#phase-loop').onclick=()=>{state.loopPhase=!state.loopPhase;$('#phase-loop').setAttribute('aria-pressed',String(state.loopPhase));$('#phase-loop').textContent=tr(state.loopPhase?'Loop phase':'All phases');};
$('#capture').onclick=()=>{const a=document.createElement('a');a.href=engine.canvas.toDataURL('image/png');a.download='qwen4-atlas.png';a.click();};
$('#toggle-inspector').onclick=()=>{const hidden=document.querySelector('main').classList.toggle('inspector-hidden');$('#toggle-inspector').setAttribute('aria-expanded',String(!hidden));};
$('#toggle-timeline').onclick=()=>{const hidden=$('#timeline-controls').hidden=!$('#timeline-controls').hidden;$('#toggle-timeline').setAttribute('aria-expanded',String(!hidden));};
let fontScale=1;function changeFont(value){fontScale=Math.max(.85,Math.min(1.4,value));document.documentElement.style.setProperty('--font-scale',fontScale);$('#font-reset').textContent=Math.round(fontScale*100)+'%';}$('#font-smaller').onclick=()=>changeFont(fontScale-.1);$('#font-larger').onclick=()=>changeFont(fontScale+.1);$('#font-reset').onclick=()=>changeFont(1);
document.addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey||e.target.closest('input,select,textarea,button')||$('#config-dialog').open)return;const k=e.key.toLowerCase(),click=id=>{e.preventDefault();$('#'+id)?.click();};if(k===' ')click('play');if(k==='v')click(state.layout==='split'?'tower':'split');if(k==='b')click('toggle-inspector');if(k==='t')click('toggle-timeline');if(k==='r')engine.fit();if(k==='l')click('scene-labels');if(k==='k')click('scene-links');if(k==='f'&&state.selected){state.detailLayout=state.detailLayout==='floor'?'column':'floor';buildScene();}if(k==='x'&&$('#expert-view'))click('expert-view');if(k==='+'||k==='=')changeFont(fontScale+.1);if(k==='-')changeFont(fontScale-.1);if(['1','2','3'].includes(k))switchTab(['architecture','storage','kv'][Number(k)-1]);if(k==='escape')selectGroup('all');if(k==='arrowup'||k==='arrowdown'){e.preventDefault();const i=state.selected?.startsWith('L')?Number(state.selected.slice(1)):0;selectGroup('L'+Math.max(0,Math.min(39,i+(k==='arrowup'?1:-1))));switchTab('architecture');}if(k==='['||k===']'){const ts=groups.get(state.selected)||[];if(ts.length){const i=ts.findIndex(t=>t.name===state.tensor);inspectTensor(ts[(i+(k===']'?1:-1)+ts.length)%ts.length].name);}}});
renderPhases();

async function fetchJSON(url){const response=await fetch(url,{signal:AbortSignal.timeout(20000)});if(!response.ok)throw Error('HTTP '+response.status);return {data:await response.json(),link:response.headers.get('Link')};}
let refreshing=false;
async function refresh(){
 if(refreshing)return;refreshing=true;$('#refresh').disabled=true;$('#endpoint').disabled=true;const endpoint=$('#endpoint').value;$('#status').className='';$('#status').textContent=tr('Hub API · 현재 revision과 설정을 확인하는 중…');
 try{const {data:meta}=await fetchJSON(endpoint+'/api/models/'+D.repo);if(!/^[a-f0-9]{40}$/.test(meta.sha||''))throw Error('유효하지 않은 revision');const revision=meta.sha;const {data:config}=await fetchJSON(endpoint+'/'+D.repo+'/resolve/'+revision+'/config.json');if(config.model_type!=='qwen4_moe'||config.text_config?.num_hidden_layers!==40)throw Error('예상과 다른 모델 설정');let count=0,url=endpoint+'/api/models/'+D.repo+'/tree/'+revision+'?recursive=true&limit=1000',pages=0;while(url){const result=await fetchJSON(url);if(!Array.isArray(result.data))throw Error('유효하지 않은 파일 트리');count+=result.data.filter(f=>f.type==='file').length;const next=result.link?.match(/<([^>]+)>;\s*rel="next"/);url=next?next[1]:null;if(url){const parsed=new URL(url);if(parsed.origin!==endpoint||!parsed.pathname.startsWith('/api/'))throw Error('페이지 출처 불일치');}if(++pages>10)throw Error('파일 목록 페이지 한도 초과');}
 state.live=meta;const same=revision===D.revision;$('#status').className=same?'live':'error';$('#status').textContent=tr(`${same?'● LIVE 조회 성공 · 헤더 revision 일치':'▲ 새 revision 감지 · 3D는 이전 헤더 스냅샷'} · ${revision.slice(0,8)} · ${num(count)} files · ↓ ${num(meta.downloads)} · ♥ ${num(meta.likes)} · ${new Date().toLocaleTimeString(locale)}`);if(state.panel==='sources')renderPanel();
 }catch(error){$('#status').className='error';$('#status').textContent=tr(`● 스냅샷 모드 · ${endpoint.replace('https://','')} 조회 실패 (${error.name==='TimeoutError'?'시간 초과':error.message}) · 헤더 기준 ${D.revision.slice(0,8)} / ${new Date(D.fetched_at).toISOString().slice(0,10)}`);}
 finally{refreshing=false;$('#refresh').disabled=false;$('#endpoint').disabled=false;}
}
$('#refresh').onclick=refresh;$('#endpoint').onchange=refresh;
updateRail();renderPanel();mountStage();buildScene();resize();updatePlay();
$('#status').textContent=tr(`● 검증된 헤더 스냅샷 · ${D.revision.slice(0,8)} · ${new Date(D.fetched_at).toISOString().slice(0,10)} · 최신 조회 전`);
if(location.protocol!=='file:')refresh();
window.QwenAtlas={data:D,groups,state,total,bytes,selectGroup,refresh,engine};
})();
