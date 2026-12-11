// 목록과 채팅에서 같은 공개 본문·장소 검색과 발췌·강조 표시를 제공합니다.
(() => {
  const base = new URL("./", document.currentScript.src);
  const pages = document.documentElement.dataset.mode === "pages";
  let pending = null, cached = null;
  const normalize = value => (value || "").trim().replace(/\s+/gu, " ").toLocaleLowerCase();
  function terms(question) {
    return [...new Set(normalize(question).replace(/공지사항/gu, "공지").replace(/선출|연임/gu, "회장").replace(/음악회|콘서트/gu, "오케스트라")
      .split(/[\s?!？。,.]+/u).map(word => word.replace(/(알려주세요|알려줘|궁금해요|있나요|뭐야|해주세요)$/u, ""))
      .filter(word => word.length >= 2 && !["알려", "언제", "어디", "최근", "소식", "행사", "공지"].includes(word)))];
  }
  async function json(url) {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 10000);
    try {
      const response = await fetch(url, { signal: controller.signal });
      if (!response.ok) throw new Error("소식을 불러오지 못했습니다. 연결 상태를 확인하고 다시 검색해 주세요.");
      return await response.json();
    } finally { clearTimeout(timer); }
  }
  function load(feed) {
    if (cached) return Promise.resolve(cached);
    if (pending) return pending;
    pending = (async () => {
      const articles = feed || await json(new URL(pages ? "articles.json" : "api/articles", base));
      let index = [];
      try { index = await json(new URL(pages ? "search-index.json" : "api/search-index", base)); } catch { /* 상세 자료로 복구합니다. */ }
      const texts = new Map((Array.isArray(index) ? index : []).filter(item => typeof item.text === "string").map(item => [item.id, item.text]));
      const missing = articles.filter(article => !texts.has(article.id));
      const details = await Promise.allSettled(missing.map(article => json(new URL(pages ? `article-data/${article.id}.json` : `api/articles/${article.id}`, base))));
      details.forEach((result, i) => {
        if (result.status !== "fulfilled" || typeof result.value.body !== "string") return;
        const doc = new DOMParser().parseFromString(result.value.body, "text/html");
        texts.set(missing[i].id, doc.body.textContent.replace(/\s+/gu, " ").trim());
      });
      const result = { articles: articles.map(article => ({ ...article, text: texts.get(article.id) || "" })), complete: articles.every(article => texts.has(article.id)) };
      if (result.complete) cached = result;
      window.dispatchEvent(new CustomEvent("chamber-search-ready", { detail: result }));
      return result;
    })().finally(() => { pending = null; });
    return pending;
  }
  function excerpt(article, words) {
    const location = article.event_location || "";
    const text = words.some(word => normalize(location).includes(word)) ? `장소 ${location}` : article.text || article.summary || "";
    const positions = words.map(word => text.toLocaleLowerCase().indexOf(word)).filter(index => index >= 0);
    const start = positions.length ? Math.max(0, Math.min(...positions) - 45) : 0;
    return (start ? "…" : "") + text.slice(start, start + 190) + (text.length > start + 190 ? "…" : "");
  }
  function rank(articles, question) {
    if (!normalize(question)) return articles.map(article => ({ article, score: 0, words: [], snippet: "" }));
    const words = terms(question);
    const category = /공지/u.test(question) ? "notice" : /행사/u.test(question) ? "event" : null;
    return articles.map(article => {
      const fields = [article.summary, article.publisher, article.text, article.event_location].map(normalize).join(" ");
      let score = words.reduce((sum, word) => sum + (normalize(article.title).includes(word) ? 5 : fields.includes(word) ? 1 : 0), 0);
      if (!words.length && category && article.category === category) score = 2;
      if (!words.length && /최근|소식/u.test(question) && !category) score = 1;
      return { article, score, words, snippet: excerpt(article, words) };
    }).filter(result => result.score > 0).sort((a, b) => b.score - a.score || (b.article.published || "").localeCompare(a.article.published || ""));
  }
  function highlight(target, text, words) {
    const lower = text.toLocaleLowerCase();
    let position = 0;
    while (position < text.length) {
      const matches = words.map(word => ({ word, index: lower.indexOf(word, position) })).filter(match => match.index >= 0)
        .sort((a, b) => a.index - b.index || b.word.length - a.word.length);
      if (!matches.length) { target.append(document.createTextNode(text.slice(position))); break; }
      const match = matches[0];
      target.append(document.createTextNode(text.slice(position, match.index)));
      const mark = document.createElement("mark");
      mark.textContent = text.slice(match.index, match.index + match.word.length);
      target.append(mark);
      position = match.index + match.word.length;
    }
  }
  window.chamberSearch = { load, rank, highlight };
})();
