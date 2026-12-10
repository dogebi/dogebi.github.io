// 소식 데이터에 연결한 진입·포인터·저장·이미지 확대 효과를 관리합니다.
(() => {
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const fine = matchMedia("(hover: hover) and (pointer: fine)");
  const topButton = document.createElement("button");
  topButton.type = "button";
  topButton.className = "back-to-top";
  topButton.textContent = "↑";
  topButton.setAttribute("aria-label", "위로 가기");
  topButton.hidden = true;
  topButton.addEventListener("click", () => window.scrollTo({ top: 0, behavior: reduced.matches ? "instant" : "smooth" }));
  document.body.append(topButton);
  window.addEventListener("scroll", () => { topButton.hidden = window.scrollY < 300; }, { passive: true });
  const savedKey = "chamber-saved";
  const readSaved = () => { try { const value = JSON.parse(localStorage.getItem(savedKey) || "[]"); return Array.isArray(value) ? value : []; } catch { return []; } };
  function animate(element, frames, options = {}) {
    if (!reduced.matches) return element.animate(frames, { duration: 400, easing: "cubic-bezier(.22,1.25,.36,1)", ...options });
  }
  function toast(message) {
    document.querySelector(".effect-toast")?.remove();
    const el = document.createElement("div");
    el.className = "effect-toast";
    el.setAttribute("role", "status");
    el.textContent = message;
    document.body.append(el);
    animate(el, [{ transform: "translateY(-30px)", opacity: 0 }, { transform: "none", opacity: 1 }]);
    setTimeout(() => el.remove(), 2400);
  }
  const enter = new IntersectionObserver(entries => entries.forEach(({ target, isIntersecting }) => {
    if (!isIntersecting) return;
    animate(target, [{ opacity: 0, transform: "translateY(18px) scale(.98)" }, { opacity: 1, transform: "none" }]);
    enter.unobserve(target);
  }), { threshold: .12 });
  function cards() {
    document.querySelectorAll(".list-card:not([data-effects])").forEach(card => {
      card.dataset.effects = "true";
      enter.observe(card);
      card.addEventListener("pointermove", event => {
        if (!fine.matches || reduced.matches) return;
        const box = card.getBoundingClientRect();
        const x = (event.clientX - box.left) / box.width - .5;
        const y = (event.clientY - box.top) / box.height - .5;
        card.style.transform = `perspective(1000px) rotateX(${-y * 5}deg) rotateY(${x * 5}deg) translateY(-3px)`;
      });
      card.addEventListener("pointerleave", () => card.style.removeProperty("transform"));
    });
  }
  new MutationObserver(cards).observe(document.getElementById("main"), { childList: true, subtree: true });
  if (fine.matches && !reduced.matches) {
    const cursor = document.createElement("span");
    cursor.className = "effect-cursor";
    cursor.setAttribute("aria-hidden", "true");
    document.body.append(cursor);
    document.addEventListener("pointermove", event => {
      cursor.style.transform = `translate(${event.clientX}px,${event.clientY}px) scale(${event.target.closest("a,button") ? 2.2 : 1})`;
      cursor.classList.add("visible");
    }, { passive: true });
    document.addEventListener("pointerleave", () => cursor.classList.remove("visible"));
  }
  document.addEventListener("click", event => {
    const link = event.target.closest("a.article-link");
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button) return;
    if (reduced.matches) return;
    event.preventDefault();
    animate(link.closest(".list-card"), [{ transform: "scale(1)" }, { transform: "scale(1.025)" }, { transform: "scale(.99)" }], { duration: 180 });
    const curtain = document.createElement("div");
    curtain.className = "effect-curtain";
    curtain.setAttribute("aria-hidden", "true");
    document.body.append(curtain);
    animate(curtain, [{ opacity: 0, transform: "translateY(22px)" }, { opacity: 1, transform: "none" }], { duration: 200, easing: "ease-in", fill: "forwards" });
    setTimeout(() => location.assign(link.href), 200);
  });
  function imageDialog(image) {
    const dialog = document.createElement("dialog");
    dialog.className = "image-dialog";
    const close = document.createElement("button");
    close.type = "button";
    close.textContent = "닫기 ×";
    const photo = image.cloneNode();
    photo.removeAttribute("width");
    photo.removeAttribute("height");
    photo.loading = "eager";
    dialog.append(close, photo);
    document.body.append(dialog);
    const finish = () => {
      const animation = animate(dialog, [{ opacity: 1 }, { opacity: 0 }], { duration: 160 });
      if (animation) animation.finished.then(() => dialog.close()); else dialog.close();
    };
    close.onclick = finish;
    dialog.addEventListener("click", event => { if (event.target === dialog) finish(); });
    dialog.addEventListener("cancel", event => { event.preventDefault(); finish(); });
    dialog.addEventListener("close", () => { dialog.remove(); image.focus(); });
    dialog.showModal();
    animate(dialog, [{ opacity: 0, transform: "scale(.86) translateY(18px)" }, { opacity: 1, transform: "none" }]);
  }
  window.chamberEffects = {
    home(articles) {
      const title = document.getElementById("home-title");
      if (!reduced.matches) {
        const letters = [...title.textContent];
        title.setAttribute("aria-label", title.textContent);
        title.replaceChildren(...letters.map((letter, index) => {
          const span = document.createElement("span");
          span.textContent = letter === " " ? "\u00a0" : letter;
          span.setAttribute("aria-hidden", "true");
          animate(span, [{ opacity: 0, filter: "blur(8px)", transform: "translateY(12px)" }, { opacity: 1, filter: "none", transform: "none" }], { delay: index * 65, fill: "backwards" });
          return span;
        }));
      }
      document.querySelectorAll(".hero-links a").forEach(link => {
        link.addEventListener("pointermove", event => {
          if (!fine.matches || reduced.matches) return;
          const box = link.getBoundingClientRect();
          link.style.transform = `translate(${(event.clientX-box.left-box.width/2)*.07}px,${(event.clientY-box.top-box.height/2)*.1}px)`;
        });
        link.addEventListener("pointerleave", () => link.style.removeProperty("transform"));
      });
      const heading = document.getElementById("feed-title");
      const original = heading.textContent;
      if (!reduced.matches) {
        let frame = 0;
        const timer = setInterval(() => {
          heading.textContent = [...original].map((char, i) => i < frame / 2 ? char : "가나다라"[Math.floor(Math.random()*4)]).join("");
          if (++frame > original.length * 2) { heading.textContent = original; clearInterval(timer); }
        }, 45);
      }
      const strip = document.createElement("div");
      strip.className = "news-marquee";
      strip.setAttribute("aria-label", "최근 소식 제목");
      const track = document.createElement("div");
      track.className = "news-marquee-track";
      for (let copy = 0; copy < 2; copy++) {
        const group = document.createElement("div");
        if (copy) group.setAttribute("aria-hidden", "true");
        for (const article of articles) {
          const text = document.createElement("span"); text.textContent = article.title; group.append(text);
        }
        track.append(group);
      }
      strip.append(track);
      document.querySelector(".hero").after(strip);
      const counts = document.createElement("div");
      counts.className = "news-counts";
      counts.setAttribute("aria-label", "분류별 등록 소식 수");
      for (const [key, name] of Object.entries({notice:"공지", event:"행사", news:"상회 소식"})) {
        const amount = articles.filter(article => article.category === key).length;
        const item = document.createElement("div");
        const text = document.createElement("span");
        text.textContent = name;
        const number = document.createElement("strong");
        number.textContent = amount + "건";
        item.append(text, number);
        const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
        svg.setAttribute("viewBox", "0 0 100 6");
        svg.setAttribute("aria-hidden", "true");
        const line = document.createElementNS(svg.namespaceURI, "path");
        line.setAttribute("d", "M 2 3 H " + (2 + 96 * amount / Math.max(1, articles.length)));
        line.setAttribute("pathLength", "100");
        svg.append(line); item.append(svg); counts.append(item);
        const observer = new IntersectionObserver(entries => {
          if (!entries.some(entry => entry.isIntersecting)) return;
          observer.disconnect();
          animate(line, [{strokeDashoffset:100},{strokeDashoffset:0}], {duration:1100,easing:"ease-out"});
          if (!reduced.matches) {
            const start = performance.now();
            const tick = now => {
              const fraction = Math.min(1, (now-start)/700);
              number.textContent = Math.round(amount*(1-(1-fraction)**3))+"건";
              if (fraction<1) requestAnimationFrame(tick);
            };
            requestAnimationFrame(tick);
          }
        });
        observer.observe(item);
      }
      strip.after(counts);
      cards();
    },
    detail(article) {
      animate(document.querySelector(".detail"), [{ opacity: 0, transform: "translateY(18px)" }, { opacity: 1, transform: "none" }]);
      document.querySelectorAll(".article-body img").forEach(image => {
        image.tabIndex = 0;
        image.setAttribute("role", "button");
        image.setAttribute("aria-label", (image.alt || "기사 사진") + " 크게 보기");
        image.addEventListener("click", () => imageDialog(image));
        image.addEventListener("keydown", event => { if (event.key === "Enter" || event.key === " ") { event.preventDefault(); imageDialog(image); } });
      });
      const button = document.createElement("button");
      button.className = "secondary save-news";
      let saved = readSaved().includes(article.source_url);
      const update = () => { button.textContent = saved ? "저장됨 ✓" : "소식 저장"; button.setAttribute("aria-pressed", saved); };
      update();
      button.onclick = () => {
        const values = readSaved().filter(url => url !== article.source_url);
        if (!saved) values.push(article.source_url);
        try { localStorage.setItem(savedKey, JSON.stringify(values)); } catch { toast("브라우저 저장 공간을 사용할 수 없습니다."); return; }
        saved = !saved; update();
        animate(button, [{ transform: "scale(1)" }, { transform: "scale(1.15)" }, { transform: "scale(1)" }]);
        toast(saved ? "이 브라우저에 소식을 저장했습니다." : "저장을 해제했습니다.");
        if (saved && !reduced.matches) {
          for (let i=0;i<18;i++) {
            const piece=document.createElement("i"); piece.className="effect-confetti";
            piece.style.background=["#175fca","#43bfb9","#f58a5b"][i%3];
            document.body.append(piece);
            const effect=piece.animate([{transform:"translate(0,0) rotate(0)",opacity:1},{transform:`translate(${(i-9)*20}px,${80+(i%5)*30}px) rotate(${i*40}deg)`,opacity:0}],{duration:900,delay:i*10,easing:"ease-out"});
            effect.finished.then(()=>piece.remove());
          }
        }
      };
      document.querySelector(".detail-actions").append(button);
    }
  };
})();
