// 모바일 소식 목록·상세와 위챗 기사 일괄 등록 화면을 제어합니다.
const main = document.querySelector("#main");
const labels = { notice: "공지", event: "행사", news: "상회 소식" };
const pages = document.documentElement.dataset.mode === "pages";
const homeUrl = new URL("./", document.currentScript.src);

function articleUrl(id) {
  return pages ? new URL(`articles/${id}.html`, homeUrl).href : `/articles/${id}`;
}

function publicAsset(path) {
  return pages && path.startsWith("/") && !path.startsWith("//")
    ? new URL(path.slice(1), homeUrl).href
    : path;
}

function node(tag, attributes = {}, content = "") {
  const result = document.createElement(tag);
  for (const [key, value] of Object.entries(attributes)) result.setAttribute(key, value);
  result.textContent = content;
  return result;
}

async function request(url, options = {}) {
  const response = await fetch(url, options);
  if (response.status === 204) return null;
  const data = await response.json().catch(() => null);
  if (!response.ok) throw new Error(data?.error ?? "요청을 처리하지 못했습니다. 입력 내용과 연결 상태를 확인해 주세요.");
  return data;
}

function label(category) {
  return node("span", { class: "tag", "data-kind": category }, labels[category]);
}

function chamberEventInfo(article) {
  if (article.category !== "event") return null;
  const date = article.event_date || "";
  const parsed = /^\d{4}-\d{2}-\d{2}$/u.test(date) ? new Date(`${date}T00:00:00Z`) : null;
  if (!parsed || !Number.isFinite(parsed.getTime()) || parsed.toISOString().slice(0, 10) !== date) {
    return { key: "unknown", label: "일정 미확인", date: "" };
  }
  const today = new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Shanghai", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date());
  return { key: date < today ? "past" : "upcoming", label: date < today ? "지난 행사" : date === today ? "오늘 행사" : "예정 행사", date };
}

function eventMeta(article) {
  const event = chamberEventInfo(article);
  const result = node("div", { class: "event-info" });
  result.append(node("span", { class: "event-state", "data-state": event.key }, event.label));
  if (event.date) result.append(node("time", { datetime: event.date }, `행사일 ${event.date.replaceAll("-", ".")}`));
  if (article.event_location) result.append(node("span", {}, `장소 ${article.event_location}`));
  return result;
}

function meta(article) {
  const result = node("div", { class: "article-meta" });
  result.append(label(article.category));
  if (article.published) result.append(node("time", { datetime: article.published }, `게시 ${article.published.replaceAll("-", ".")}`));
  return result;
}

function articleCard(article, match) {
  const item = node("article", { class: "list-card" });
  const link = node("a", { href: articleUrl(article.id), class: "article-link" });
  if (article.cover) {
    const img = node("img", { class: "thumb", src: publicAsset(article.cover), alt: "", loading: "lazy", referrerpolicy: "no-referrer" });
    img.addEventListener("error", () => img.remove());
    link.append(img);
  }
  const copy = node("div", { class: "list-copy" });
  copy.append(meta(article), node("h3", {}, article.title));
  if (article.category === "event") copy.append(eventMeta(article));
  if (article.summary) copy.append(node("p", {}, article.summary));
  if (match?.snippet) {
    const excerpt = node("p", { class: "search-excerpt" });
    window.chamberSearch.highlight(excerpt, match.snippet, match.words);
    copy.append(excerpt);
  }
  link.append(copy, node("span", { class: "list-arrow", "aria-hidden": "true" }, "↗"));
  item.append(link);
  return item;
}

function home(articles) {
  main.innerHTML = `
    <section class="hero" aria-labelledby="home-title">
      <div class="hero-scene">
        <img class="hero-image" src="${new URL("dalian-xinghai-bay.svg", homeUrl)}"
          srcset="${new URL("dalian-xinghai-mobile.svg", homeUrl)} 640w, ${new URL("dalian-xinghai-bay.svg", homeUrl)} 1280w"
          sizes="(max-width: 699px) calc(100vw - 36px), (max-width: 1184px) calc(100vw - 64px), 1120px"
          width="1280" height="960" alt="해 질 무렵의 다롄 싱하이만 대교" fetchpriority="high">
        <div class="hero-copy">
          <h1 id="home-title">대련 소식</h1>
          <p>상회의 공지와 행사 소식을 한곳에서 확인하세요.</p>
        </div>
        <div class="hero-credit">
          <a href="https://commons.wikimedia.org/wiki/File:Xinghai_Bay_Bridge_Dalian_China.jpg">사진 JesseW900</a>
          <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>
        </div>
      </div>
      <nav class="hero-links" aria-label="소식 분류">
        <a data-category="notice" href="${new URL("?category=notice#updates", homeUrl)}">공지</a>
        <a data-category="event" href="${new URL("?category=event#updates", homeUrl)}">행사</a>
        <a data-category="news" href="${new URL("?category=news#updates", homeUrl)}">상회 소식</a>
      </nav>
    </section>
    <details class="chamber-guide">
      <summary>상회 소개와 이용 안내</summary>
      <div class="guide-content">
        <h2>함께하는 교민 활동과 문화교류</h2>
        <p>대련한국인(상)회는 김치 나눔 축제 등 교민과 지역사회가 함께하는 문화교류 활동을 이어가고 있습니다.</p>
        <h3>가입·문의·방문 안내</h3>
        <p>가입 절차와 현재 사무국 연락처·주소는 상회 사무국에 확인해 주세요. 방문 전에는 주소와 운영 시간을 확인하는 것이 좋습니다.</p>
        <p class="subtle">이 페이지에서는 확인된 소식과 발행 원문을 안내합니다. 가입 신청이나 문의 접수 기능은 제공하지 않습니다.</p>
        <div id="guide-sources" class="guide-sources"></div>
      </div>
    </details>
    <section id="updates" class="updates" aria-labelledby="feed-title">
      <div class="feed-heading">
        <h2 id="feed-title">최신 소식</h2>
        <label class="search"><span class="sr-only">제목·본문·행사 장소 검색</span><input id="search" type="search" placeholder="제목·본문·장소 검색"></label>
      </div>
      <div class="filters" role="group" aria-label="소식 분류"></div>
      <div id="event-filters" class="filters event-filters" role="group" aria-label="행사 일정 구분" hidden></div>
      <p id="feed-status" class="subtle" role="status"></p>
      <div id="feed" class="feed"></div>
      <nav id="pagination" class="board-pagination" aria-label="게시판 페이지선택"></nav>
    </section>`;
  const filter = main.querySelector(".filters");
  const feed = main.querySelector("#feed");
  const search = main.querySelector("#search");
  const pagination = main.querySelector("#pagination");
  const pageSize = 6;
  let indexReady = false, indexComplete = false;
  const initial = new URLSearchParams(location.search);
  let eventFilter = ["upcoming", "past", "unknown"].includes(initial.get("event")) ? initial.get("event") : "all";
  let currentPage = Math.max(1, Number.parseInt(initial.get("page"), 10) || 1);
  search.value = initial.get("q") || "";
  const savedButton = node("button", { type: "button", class: "secondary saved-filter", "aria-label": "저장한 소식만 보기", "aria-pressed": initial.get("saved") === "1" }, "저장한 글");
  let savedOnly = initial.get("saved") === "1";
  main.querySelector(".feed-heading").append(savedButton);
  savedButton.onclick = () => { savedOnly = !savedOnly; currentPage = 1; render(); };
  const heroLinks = main.querySelectorAll(".hero-links a");
  for (const article of articles.filter(article => article.category === "notice" || article.source_url === "https://mp.weixin.qq.com/s/D0ltU8pifoYMQeEDfYB-1A").slice(0, 2)) {
    const title = article.category === "notice" ? "상회 발행 공지 원문 ↗" : "문화교류 활동 원문 ↗";
    main.querySelector("#guide-sources").append(node("a", { href: article.source_url, target: "_blank", rel: "noopener noreferrer" }, title));
  }
  const category = new URLSearchParams(location.search).get("category");
  let selected = Object.hasOwn(labels, category) ? category : "all";

  const categories = Object.entries({ all: "전체", ...labels });
  const buttons = categories.map(([value, title]) => {
    const button = node("button", { type: "button", "aria-pressed": value === selected }, title);
    button.addEventListener("click", () => {
      selected = value;
      eventFilter = "all";
      currentPage = 1;
      const url = new URL(location.href);
      if (value === "all") url.searchParams.delete("category");
      else url.searchParams.set("category", value);
      history.replaceState(null, "", url);
      render();
    });
    filter.append(button);
    return [value, button];
  });
  const eventFilters = main.querySelector("#event-filters");
  const eventButtons = Object.entries({ all: "모든 행사", upcoming: "예정·오늘", past: "지난 행사", unknown: "일정 미확인" }).map(([value, title]) => {
    const button = node("button", { type: "button", "aria-pressed": value === eventFilter }, title);
    button.onclick = () => { eventFilter = value; currentPage = 1; render(); };
    eventFilters.append(button);
    return [value, button];
  });

  function render() {
    eventFilters.hidden = selected !== "event";
    for (const [value, button] of eventButtons) button.setAttribute("aria-pressed", value === eventFilter);
    savedButton.setAttribute("aria-pressed", savedOnly);
    let saved = [];
    try { const value = JSON.parse(localStorage.getItem("chamber-saved") || "[]"); saved = Array.isArray(value) ? value : []; } catch { /* 저장 불가 환경에서는 빈 목록을 표시합니다. */ }
    for (const [value, button] of buttons) button.setAttribute("aria-pressed", value === selected);
    for (const link of heroLinks) {
      if (link.dataset.category === selected) link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
    }
    const phrase = search.value.trim().toLocaleLowerCase();
    const searchPending = Boolean(phrase) && !indexReady;
    const results = window.chamberSearch.rank(articles, search.value);
    const matches = new Map(results.map(result => [result.article.id, result]));
    const visible = results.map(result => result.article).filter((article) => (
      (selected === "all" || article.category === selected) &&
      (selected !== "event" || eventFilter === "all" || chamberEventInfo(article).key === eventFilter) &&
      (!savedOnly || saved.includes(article.source_url))
    ));
    if (visible.length) {
      const totalPages = Math.ceil(visible.length / pageSize);
      if (!searchPending) currentPage = Math.min(currentPage, totalPages);
      const displayPage = Math.min(currentPage, totalPages);
      feed.replaceChildren(...visible.slice((displayPage - 1) * pageSize, displayPage * pageSize).map(article => articleCard(article, matches.get(article.id))));
    } else {
      const state = node("div", { class: "empty" });
      const noUpcoming = selected === "event" && eventFilter === "upcoming" && !savedOnly && !phrase;
      state.append(node("strong", {}, phrase && !indexReady ? "본문과 장소를 검색하고 있습니다…" : noUpcoming ? "등록된 예정 행사가 없습니다." : articles.length ? "조건에 맞는 소식이 없습니다." : "아직 등록된 소식이 없습니다."));
      if (articles.length) {
        state.append(node("p", {}, savedOnly ? "이 브라우저에 저장한 소식이 없거나 검색 조건에 맞지 않습니다." : "다른 분류를 선택하거나 검색어를 지워 보세요."));
        const reset = node("button", { type: "button", class: "secondary" }, "전체 소식 보기");
        reset.onclick = () => {
          search.value = ""; selected = "all"; eventFilter = "all"; savedOnly = false; currentPage = 1;
          const url = new URL(location.href); url.searchParams.delete("category");
          history.replaceState(null, "", url); render(); search.focus();
        };
        state.append(reset);
      }
      feed.replaceChildren(state);
    }
    if (!visible.length && !searchPending) currentPage = 1;
    const status = main.querySelector("#feed-status");
    status.textContent = visible.length
      ? `${savedOnly ? "저장한 소식 · " : ""}${visible.length}건 · ${currentPage} / ${Math.ceil(visible.length / pageSize)}페이지`
      : "검색 결과 0건";
    if (phrase && !indexReady) status.textContent = "본문과 행사 장소를 불러오는 중입니다…";
    else if (!indexComplete && indexReady) status.textContent += " · 일부 본문을 불러오지 못해 검색 범위가 제한됩니다.";
    const stateUrl = new URL(location.href);
    for (const [key, value] of Object.entries({ q: search.value.trim(), page: currentPage > 1 ? String(currentPage) : "", saved: savedOnly ? "1" : "", event: selected === "event" && eventFilter !== "all" ? eventFilter : "" })) {
      if (value) stateUrl.searchParams.set(key, value); else stateUrl.searchParams.delete(key);
    }
    history.replaceState(null, "", stateUrl);
    try { sessionStorage.setItem("chamber-list-url", stateUrl.href); } catch { /* 목록 링크는 기본 홈으로 복원됩니다. */ }
    pagination.replaceChildren();
    if (visible.length && !searchPending) {
      const totalPages = Math.ceil(visible.length / pageSize);
      const addPage = (text, target, disabled, className, current = false, name = text) => {
        const button = node("button", { type: "button", class: className, "aria-label": name }, text);
        button.disabled = disabled;
        if (current) button.setAttribute("aria-current", "page");
        button.addEventListener("click", () => {
          currentPage = target;
          render();
          main.querySelector("#updates").scrollIntoView();
          pagination.querySelector('[aria-current="page"]').focus({ preventScroll: true });
        });
        pagination.append(button);
      };
      addPage("[처음]", 1, currentPage === 1, "page-edge", false, "처음으로");
      addPage("◁ 이전", currentPage - 1, currentPage === 1, "page-step");
      const start = Math.max(1, Math.min(currentPage - 2, totalPages - 4));
      for (let page = start; page <= Math.min(totalPages, start + 4); page++) {
        addPage(String(page), page, false, currentPage === page ? "page-number is-current" : "page-number", currentPage === page);
      }
      addPage("다음 ▷", currentPage + 1, currentPage === totalPages, "page-step");
      addPage("[마지막]", totalPages, currentPage === totalPages, "page-edge", false, "마지막으로");
    }
  }
  search.addEventListener("input", () => { currentPage = 1; render(); });
  render();
  window.chamberEffects.home();
  const applyIndex = result => {
    if (main.querySelector("#search") !== search || (indexReady && articles === result.articles)) return;
    articles = result.articles; indexReady = true; indexComplete = result.complete; render();
  };
  window.addEventListener("chamber-search-ready", event => applyIndex(event.detail));
  window.chamberSearch.load(articles).then(applyIndex).catch(() => { indexReady = true; render(); });
}

function hydrateArticle(html, sourceUrl) {
  const fragment = document.createElement("template");
  fragment.innerHTML = html;
  for (const img of fragment.content.querySelectorAll("img")) {
    img.loading = "lazy";
    img.referrerPolicy = "no-referrer";
    if (img.hasAttribute("src")) img.src = publicAsset(img.getAttribute("src"));
    const source = img.dataset.src;
    if (source) {
      try {
        const url = new URL(source, sourceUrl);
        if (url.protocol === "https:") img.src = url.href;
      } catch { /* 잘못된 이미지 주소는 원본 src를 유지합니다. */ }
    }
  }
  for (const media of fragment.content.querySelectorAll("audio, video")) {
    media.controls = true;
    media.preload = "none";
  }
  for (const link of fragment.content.querySelectorAll("a[href]")) {
    link.target = "_blank";
    link.rel = "noopener noreferrer";
  }
  return fragment.content;
}

function showArticle(article) {
  document.title = `${article.title} | 대련한국인(상)회`;
  const page = node("article", { class: "detail" });
  const actions = node("div", { class: "detail-actions" });
  let listUrl = homeUrl.href;
  try {
    const previous = new URL(sessionStorage.getItem("chamber-list-url"));
    if (previous.origin === homeUrl.origin && previous.pathname === homeUrl.pathname) listUrl = previous.href;
  } catch { /* 첫 방문에서는 기본 목록으로 이동합니다. */ }
  const homeLink = node("a", { href: listUrl, class: "back-link" }, "← 소식 목록");
  const sourceLabel = new URL(article.source_url).hostname === "mp.weixin.qq.com" ? "위챗 원문 ↗" : "출처 기사 ↗";
  const original = node("a", { href: article.source_url, target: "_blank", rel: "noopener noreferrer", class: "secondary" }, sourceLabel);
  actions.append(homeLink, original);
  const share = node("button", { type: "button", class: "secondary" }, "공유");
  share.onclick = async () => {
    try {
      const url = new URL(articleUrl(article.id), homeUrl).href;
      if (navigator.share) await navigator.share({ title: article.title, url });
      else { await navigator.clipboard.writeText(url); share.textContent = "링크 복사됨 ✓"; }
    } catch (error) { if (error.name !== "AbortError") share.textContent = "주소창의 링크를 복사해 주세요."; }
  };
  actions.append(share);
  const title = node("h1", {}, article.title);
  const articleMeta = meta(article);
  if (article.publisher) articleMeta.append(node("span", {}, article.publisher));
  const body = node("div", { class: "article-body" });
  body.append(hydrateArticle(article.body, article.source_url));
  page.append(actions, articleMeta, title);
  if (article.category === "event") {
    page.append(eventMeta(article));
    page.append(node("p", { class: "event-note" }, "행사일과 장소는 원문을 기준으로 안내합니다. 일정 변경과 신청 가능 여부는 참가 전 원문에서 확인해 주세요."));
  }
  page.append(body);
  main.replaceChildren(page);
  window.chamberEffects.detail(article);
}

function admin() {
  document.title = "기사 등록 | 대련한국인(상)회";
  main.innerHTML = `
    <section class="admin-page" aria-labelledby="admin-title">
      <a href="/" class="back-link">← 소식 홈</a>
      <h1 id="admin-title">위챗 기사 등록</h1>
      <div class="admin-settings">
        <label>게시 분류<select id="category"><option value="notice">공지</option><option value="event">행사</option><option value="news" selected>상회 소식</option></select></label>
        <label>관리자 키 <span class="subtle">서버에 설정된 경우</span><input id="secret" type="password" autocomplete="off"></label>
      </div>
      <section class="panel">
        <h2>링크로 가져오기</h2>
        <form id="batch">
          <label for="links">위챗 기사 링크 · 한 줄에 하나씩, 최대 12개</label>
          <textarea id="links" rows="6" placeholder="https://mp.weixin.qq.com/s/…" required></textarea>
          <div class="form-actions"><button type="submit" class="primary">가져오기</button><button type="button" id="examples" class="secondary">제공된 링크 4개 채우기</button></div>
        </form>
        <p id="batch-status" role="status"></p>
        <ul id="results" class="results"></ul>
      </section>
      <section class="panel" id="saved-section">
        <h2>저장한 기사 등록</h2>
        <p class="subtle">위챗에서 기사를 열어 HTML로 저장해 올리거나, 제목과 본문을 복사해 등록하세요.</p>
        <form id="saved">
          <label>원본 링크<input id="source" type="url" placeholder="https://mp.weixin.qq.com/s/…" required></label>
          <label>기사 HTML 파일<input id="file" type="file" accept=".html,.htm,text/html"></label>
          <div id="manual">
            <label>제목<input id="title" maxlength="300"></label>
            <label>본문<textarea id="text" rows="6"></textarea></label>
            <label>발행일 <span class="subtle">선택 입력</span><input id="published" type="date"></label>
          </div>
          <div class="form-actions"><button type="submit" class="primary">소식에 게시</button></div>
        </form>
        <p id="saved-status" role="status"></p>
      </section>
      <section class="panel"><h2>등록한 소식 관리</h2>
        <p class="subtle">제목·요약·분류·발행일·행사일·장소를 수정하거나 공개에서 숨깁니다. 행사일은 원문에서 확인하고, 모르면 비워 두세요. 공개 사이트에는 Publish 실행 후 반영됩니다.</p>
        <button type="button" class="secondary" id="load-articles">소식 관리 목록 열기</button>
        <p id="manage-status" role="status"></p><div id="managed-articles"></div>
      </section>
    </section>`;
  const find = (id) => document.getElementById(id);
  const headers = () => ({ "Content-Type": "application/json", "X-Admin-Key": find("secret").value });
  const category = () => find("category").value;
  const batchStatus = find("batch-status");
  const savedStatus = find("saved-status");
  find("load-articles").onclick = async () => {
    const status = find("manage-status");
    try {
      const articles = await request("/api/admin/articles", { headers: headers() });
      find("managed-articles").replaceChildren(...articles.map(article => {
        const form = node("form", { class: "panel" });
        const fields = {};
        for (const [key, text, type] of [["title","제목","text"],["summary","요약","text"],["published","발행일","date"],["event_date","행사일 · 행사 글만 해당","date"],["event_location","행사 장소 · 행사 글만 해당","text"]]) {
          const label = node("label", {}, text);
          const input = node("input", { type, value: article[key] || "" });
          if (key === "event_location") input.maxLength = 200;
          fields[key] = input; label.append(input); form.append(label);
        }
        const selectLabel = node("label", {}, "분류");
        const select = node("select");
        for (const [value, text] of Object.entries(labels)) {
          const option = node("option", { value }, text); option.selected = article.category === value; select.append(option);
        }
        selectLabel.append(select);form.append(selectLabel);
        const hiddenLabel = node("label", {}, "공개에서 숨김");
        const hidden = node("input", { type: "checkbox" });hidden.checked = article.hidden;
        hiddenLabel.append(hidden);form.append(hiddenLabel);
        const button = node("button", { type: "submit", class: "primary" }, "변경 저장");
        const feedback = node("p", { role: "status" });form.append(button,feedback);
        form.onsubmit = async event => {
          event.preventDefault(); button.disabled = true;
          try {
            await request("/api/admin/articles/" + article.id, { method: "POST", headers: headers(),
              body: JSON.stringify({ title:fields.title.value,summary:fields.summary.value,published:fields.published.value,category:select.value,hidden:hidden.checked,event_date:fields.event_date.value,event_location:fields.event_location.value }) });
            feedback.textContent = "저장했습니다. 공개 사이트에 반영하려면 Publish를 실행하세요.";
          } catch (error) { feedback.textContent = error.message; } finally { button.disabled = false; }
        };
        return form;
      }));
      status.textContent = articles.length + "건";
    } catch (error) { status.textContent = error.message; }
  };

  find("examples").addEventListener("click", async () => {
    try {
      const links = await request("/api/admin/examples", { headers: headers() });
      find("links").value = links.join("\n");
      batchStatus.textContent = "제공된 링크 4개를 입력했습니다.";
    } catch (error) {
      batchStatus.textContent = error.message;
    }
  });

  find("batch").addEventListener("submit", async (event) => {
    event.preventDefault();
    const submit = event.submitter;
    submit.disabled = true;
    batchStatus.textContent = "위챗 기사에 연결하는 중입니다…";
    const results = find("results");
    results.replaceChildren();
    try {
      const links = [...new Set(find("links").value.split(/\s+/u).filter(Boolean))];
      const imported = await request("/api/admin/import", {
        method: "POST", headers: headers(), body: JSON.stringify({ links, category: category() }),
      });
      const success = imported.filter((item) => item.article_id).length;
      batchStatus.textContent = `게시 ${success}건 · 확인 필요 ${imported.length - success}건`;
      for (const item of imported) {
        const row = node("li");
        row.append(node("span", { class: "result-url" }, item.url));
        if (item.article_id) {
          row.append(node("a", { href: `/articles/${item.article_id}` }, "게시된 소식 보기 →"));
        } else {
          row.append(node("p", {}, item.error));
          const retry = node("button", { type: "button", class: "secondary" }, "이 링크 직접 등록");
          retry.addEventListener("click", () => { find("source").value = item.url; find("source").focus(); });
          row.append(retry);
        }
        results.append(row);
      }
    } catch (error) {
      batchStatus.textContent = error.message;
    } finally {
      submit.disabled = false;
    }
  });

  find("file").addEventListener("change", () => {
    find("manual").hidden = Boolean(find("file").files.length);
  });

  find("saved").addEventListener("submit", async (event) => {
    event.preventDefault();
    const submit = event.submitter;
    submit.disabled = true;
    savedStatus.textContent = "기사 등록 중입니다…";
    try {
      const file = find("file").files[0];
      if (file && file.size > 8 * 1024 * 1024) throw new Error("HTML 파일은 8MB 이하로 저장해 주세요.");
      const item = await request("/api/admin/saved", {
        method: "POST",
        headers: headers(),
        body: JSON.stringify({
          url: find("source").value, category: category(), html: file ? await file.text() : "",
          title: find("title").value, text: find("text").value, published: find("published").value,
        }),
      });
      event.target.reset();
      find("manual").hidden = false;
      savedStatus.replaceChildren("게시했습니다. ", node("a", { href: `/articles/${item.article_id}` }, "소식 보기 →"));
    } catch (error) {
      savedStatus.textContent = error.message;
    } finally {
      submit.disabled = false;
    }
  });
}

async function openPage() {
  try {
    if (pages) {
      const articlePath = location.pathname.slice(homeUrl.pathname.length).match(/^articles\/([1-9][0-9]*)\.html$/u);
      const article = articlePath ? articlePath[1] : new URLSearchParams(location.search).get("article");
      if (article === null) {
        home(await request(new URL("articles.json", homeUrl)));
        if (location.hash === "#updates") document.querySelector("#updates").scrollIntoView();
      } else if (/^[1-9][0-9]*$/u.test(article)) {
        showArticle(await request(new URL(`article-data/${article}.json`, homeUrl)));
      } else {
        throw new Error("해당 소식을 찾을 수 없습니다.");
      }
    } else if (location.pathname === "/admin") {
      admin();
    } else if (location.pathname.startsWith("/articles/")) {
      showArticle(await request(`/api${location.pathname}`));
    } else {
      home(await request("/api/articles"));
      if (location.hash === "#updates") document.querySelector("#updates").scrollIntoView();
    }
  } catch (error) {
    const state = node("section", { class: "empty page-error" });
    state.append(node("p", {}, error.message), node("a", { href: homeUrl, class: "back-link" }, "← 소식 홈"));
    main.replaceChildren(state);
  }
}

openPage();
