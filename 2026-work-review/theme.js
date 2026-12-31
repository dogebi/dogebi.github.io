// 종이색 회고 페이지의 다크 모드와 기기 테마 전환을 관리
(function () {
  const root = document.documentElement;
  const button = document.querySelector("[data-theme-toggle]");
  const key = "2026-work-review-theme";
  const media = window.matchMedia("(prefers-color-scheme: dark)");

  function currentTheme() {
    return root.dataset.theme || (media.matches ? "dark" : "light");
  }

  function syncButton() {
    const dark = currentTheme() === "dark";
    button.setAttribute("aria-label", dark ? "라이트 모드로 전환" : "다크 모드로 전환");
    button.setAttribute("aria-pressed", String(dark));
    button.title = root.dataset.theme ? "선택한 테마를 사용 중입니다. Shift 클릭으로 기기 설정을 따릅니다." : "기기 설정을 따릅니다.";
    document.querySelectorAll('meta[name="theme-color"]').forEach((meta, index) => {
      if (root.dataset.theme) {
        meta.content = dark ? "#111b22" : "#ebf0ed";
        meta.removeAttribute("media");
      } else {
        meta.content = index === 0 ? "#ebf0ed" : "#111b22";
        meta.media = index === 0 ? "(prefers-color-scheme: light)" : "(prefers-color-scheme: dark)";
      }
    });
  }

  button.addEventListener("click", event => {
    if (event.shiftKey) {
      root.removeAttribute("data-theme");
      try { localStorage.removeItem(key); } catch {}
    } else {
      const next = currentTheme() === "dark" ? "light" : "dark";
      root.dataset.theme = next;
      try { localStorage.setItem(key, next); } catch {}
    }
    syncButton();
  });

  media.addEventListener?.("change", () => {
    if (!root.dataset.theme) syncButton();
  });
  syncButton();
})();
