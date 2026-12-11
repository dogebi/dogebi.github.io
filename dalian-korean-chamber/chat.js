// 공개 상회 소식의 질문 검색과 브라우저별 질문·도움 반응을 관리합니다.
(() => {
  const base = new URL("./", document.currentScript.src);
  const pages = document.documentElement.dataset.mode === "pages";
  const read = key => { try { const value = JSON.parse(localStorage.getItem(key) || "{}"); return value && typeof value === "object" && !Array.isArray(value) ? value : {}; } catch { return {}; } };
  const store = (key,value) => { try { localStorage.setItem(key,JSON.stringify(value)); return true; } catch { return false; } };
  const element = (tag,text,className) => {
    const el=document.createElement(tag); if(text)el.textContent=text;if(className)el.className=className;return el;
  };
  const toggle=element("button","소식 물어보기","chat-toggle");toggle.type="button";
  toggle.setAttribute("aria-label","소식 물어보기");
  toggle.setAttribute("aria-expanded","false");toggle.setAttribute("aria-controls","chamber-chat");
  const panel=element("section","","chamber-chat");panel.id="chamber-chat";panel.hidden=true;panel.setAttribute("aria-label","상회 소식 문의");
  const header=element("header");
  const name=element("div");name.append(element("strong","상회 소식 찾기"),element("small","등록된 글과 원문 링크를 안내합니다."));
  const reset=element("button","새 대화");reset.type="button";
  const close=element("button","×");close.type="button";close.setAttribute("aria-label","채팅 닫기");
  header.append(name,reset,close);
  const messages=element("div","","chat-messages");messages.setAttribute("role","log");messages.setAttribute("aria-live","polite");
  const suggestions=element("div","","chat-suggestions");suggestions.setAttribute("aria-label","빠른 질문");
  const form=element("form","","chat-form");
  const input=element("input");input.maxLength=300;input.placeholder="궁금한 소식을 입력하세요";input.setAttribute("aria-label","질문 입력");
  const send=element("button","검색");send.type="submit";send.disabled=true;
  form.append(input,send);panel.append(header,messages,suggestions,form);document.body.append(panel,toggle);
  let generation=0,busy=false;
  function setOpen(open) {
    panel.hidden=!open;toggle.setAttribute("aria-expanded",String(open));
    if(open)input.focus();else toggle.focus();
  }
  toggle.onclick=()=>setOpen(panel.hidden);close.onclick=()=>setOpen(false);
  document.addEventListener("keydown",e=>{if(e.key==="Escape"&&!panel.hidden&&!e.defaultPrevented)setOpen(false)});
  function intro() {
    messages.replaceChildren(element("p","공지, 행사, 임원회의 등 상회 소식을 질문해 주세요.","chat-bubble assistant"));
    const topics=Object.entries(read("chamber-chat-topics")).sort((a,b)=>b[1]-a[1]).slice(0,4);
    if(topics.length){
      const group=element("div","","chat-suggestions");
      group.append(element("small","이 브라우저에서 자주 찾은 질문"));
      for(const [topic]of topics){const button=element("button",topic);button.type="button";button.onclick=()=>ask(topic);group.append(button)}
      messages.append(group);
    }
  }
  const examples=["최근 공지","회장 선출","오케스트라 행사","임원회의"];
  for(const text of examples){const b=element("button",text);b.type="button";b.onclick=()=>ask(text);suggestions.append(b)}
  function setBusy(value){busy=value;send.disabled=value||input.value.trim().length<2;for(const b of suggestions.querySelectorAll("button"))b.disabled=value}
  input.oninput=()=>setBusy(busy);
  reset.onclick=()=>{generation++;input.value="";setBusy(false);intro();input.focus()};
  const normalize=text=>text.trim().replace(/\s+/gu," ").toLocaleLowerCase();
  async function ask(value){
    const question=value.trim();if(question.length<2||busy)return;
    const id=++generation;input.value="";setBusy(true);
    messages.append(element("p",question,"chat-bubble user"));
    const pending=element("p","관련 소식을 찾고 있습니다…","chat-bubble assistant");messages.append(pending);messages.scrollTop=messages.scrollHeight;
    try{
      const data=await window.chamberSearch.load();if(id!==generation)return;
      const results=window.chamberSearch.rank(data.articles,question).slice(0,3);
      pending.textContent=results.length?"관련 글의 게시일과 원문을 확인해 주세요.":"관련 소식을 찾지 못했습니다. ‘회장’이나 ‘임원회의’처럼 핵심 단어로 검색해 주세요.";
      if(!data.complete)pending.textContent+=" 일부 본문을 불러오지 못해 검색 범위가 제한됩니다.";
      const topics=read("chamber-chat-topics");topics[normalize(question)]=(topics[normalize(question)]||0)+1;store("chamber-chat-topics",topics);
      for(const {article:a,words,snippet}of results){
        const card=element("div","","chat-result");
        const link=element("a");link.href=pages?new URL("articles/"+a.id+".html",base):new URL("articles/"+a.id,base);
        const excerpt=element("span");window.chamberSearch.highlight(excerpt,snippet,words);
        link.append(element("strong",a.title),excerpt,element("small",(a.published?"게시 "+a.published:"게시일 미상")+" · 글 보기 ↗"));
        const event=window.chamberEventInfo(a);
        if(event)link.append(element("small",event.label+(event.date?" · 행사일 "+event.date:"")+(a.event_location?" · "+a.event_location:"")));
        const original=element("a","위챗 원문 ↗");original.href=a.source_url;original.target="_blank";original.rel="noopener noreferrer";
        if(new URL(a.source_url).hostname!=="mp.weixin.qq.com")original.textContent="출처 원문 ↗";
        const like=element("button","도움됐어요");like.type="button";
        const key=normalize(question)+"|"+a.source_url;
        like.setAttribute("aria-pressed",String(Boolean(read("chamber-chat-votes")[key])));
        like.onclick=()=>{
          const votes=read("chamber-chat-votes");votes[key]=!votes[key];
          if(!store("chamber-chat-votes",votes)){pending.textContent="브라우저에 반응을 저장하지 못했습니다.";return}
          like.setAttribute("aria-pressed",String(votes[key]));
        };
        card.append(link,original,like);messages.append(card);
      }
      pending.scrollIntoView({block:"nearest"});
    }catch(e){if(id===generation)pending.textContent=e.message}
    finally{if(id===generation)setBusy(false)}
  }
  form.onsubmit=e=>{e.preventDefault();ask(input.value)};
  intro();
})();
