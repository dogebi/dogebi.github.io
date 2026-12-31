// 2026년 월별 기록과 검색, 주제 필터, 목차 상태를 관리
const entries = [
  { month: "04", label: "4월", range: "29일 기록부터", heading: "활동을 되짚고 기록의 틀을 잡다", items: [
    ["생각 정리", "4월 말부터 개인 활동과 생각을 요약한 회고 기록이 남기 시작했습니다.", "기록"]
  ] },
  { month: "05", label: "5월", range: "뉴스 · 운영 · 회의", heading: "AI 흐름을 읽고 위키를 다듬다", items: [
    ["AI 뉴스와 클리핑", "뉴스 브리프와 저장 자료를 모아 날짜별 인사이트와 지식으로 정리했습니다.", "리서치"],
    ["위키 운영", "유지보수와 운영 규칙을 정리하고 누적 자료를 분류했습니다.", "운영"],
    ["회의 기록", "실시간 회의 메모와 인프라 자료 정리 작업이 기록돼 있습니다.", "기록"]
  ] },
  { month: "06", label: "6월", range: "프로젝트 · 자동화", heading: "반복 작업과 생활의 불편을 줄일 방법을 찾다", items: [
    ["생활 편의 프로젝트", "진행 중인 프로젝트를 훑어 매일 쓰일 운영체계, 음성·회의 기억, 데모 흐름을 우선 후보로 정리했습니다.", "제품"],
    ["강점과 수익 파이프라인", "잘하는 일과 자동화 후보를 적고, 기술 작업을 가치와 수익으로 연결하는 경로를 검토했습니다.", "수익화"],
    ["Wi-Fi 감시", "아침 예약 점검의 실패 원인을 살피고 모니터링 작업을 수정했습니다.", "운영"],
    ["음악 유통", "힙합 콘텐츠의 배포 구조를 정리했습니다.", "콘텐츠"]
  ] },
  { month: "07", label: "7월", range: "기업 AI · 에이전트", heading: "설계안을 실제 운영 경계에 맞추다", items: [
    ["기업 AI 배포 구조", "실제 애플리케이션, 데이터, 인프라 구성을 기준으로 비공개 배포 설계를 검토했습니다.", "AI 시스템"],
    ["SOC AI 보조 흐름", "보안 운영에서 AI 보조가 들어갈 수 있는 업무 흐름과 연결 지점을 분석했습니다.", "AI 시스템"],
    ["에이전트 구조 학습", "MCP, 컨텍스트 확장, 워커 에이전트 구조와 도구 연결을 학습했습니다.", "학습"],
    ["사업화 후보", "자동화와 AI 서비스의 수익화 후보를 비교하고 개인 작업에 맞는 계획을 작성했습니다.", "수익화"],
    ["기기 문제 점검", "MacBook Pro 부팅 문제와 Apple Silicon 성능 선택지를 검토했습니다.", "기기"]
  ] },
  { month: "08", label: "8월", range: "에이전트 · 제품 실험", heading: "아이디어를 재사용 가능한 도구로 바라보다", items: [
    ["AI 회사 디지털 트윈", "에이전트와 메모리, 자동화, 운영 상태를 한 시스템으로 엮는 구상을 분석했습니다.", "AI 시스템"],
    ["DeepSeek Harness", "에이전트 실행을 도구, 세션, 안전 경계로 나누어 살펴봤습니다.", "AI 시스템"],
    ["브라우저 확장과 X 알고리즘", "로컬 지식 검색 확장 구조와 추천 시스템의 후보·점수화 흐름을 정리했습니다.", "학습"],
    ["수익화 방향", "클리핑과 사업 아이디어를 검토하며 좁은 유료 서비스부터 확인하는 방향을 다뤘습니다.", "수익화"]
  ] },
  { month: "09", label: "9월", range: "메모리 · 도구 통합", heading: "모델보다 도구와 상태를 잇는 법을 파다", items: [
    ["WebMCP와 에이전트", "브라우저 도구 호출, 결과 반환, 권한·오류·재시도 경계를 포함한 통합 계약을 분석했습니다.", "AI 시스템"],
    ["Jev와 Mem0", "의사결정 모델, 메모리 저장, 운영 근거를 구분해 정리했습니다.", "AI 시스템"],
    ["Hermes WSL 복구", "Hermes 런타임의 Python 환경과 로컬 오류를 확인해 복구 절차를 기록했습니다.", "운영"],
    ["Qwen과 시스템 프롬프트", "모델 응답과 프롬프트 운영 관련 내용을 비교·정리했습니다.", "학습"]
  ] },
  { month: "10", label: "10월", range: "프록시 · 벤치마크", heading: "연결 성공과 실제 성능을 구별하다", items: [
    ["Herdr와 WSL 연결", "Windows에서 WSL 에이전트를 제어하는 경로와 원격 접근의 경계를 기록했습니다.", "AI 시스템"],
    ["Snake 모델 비교", "짝지은 모델 비교와 리플레이를 확인하고 표본 수와 일반화 한계를 남겼습니다.", "실험"],
    ["Voki–ESM과 DeepInfer", "에이전트 API 경계와 모델 서빙 경로를 정리했습니다.", "AI 시스템"],
    ["프록시와 UI 자동화", "ZionLadder 연결 증거를 확인하고 프록시 라우팅 여부는 별도 검증 과제로 남겼습니다.", "운영"],
    ["Mindow 복구", "복구 상황과 아직 확인되지 않은 동작을 분리해 기록했습니다.", "운영"]
  ] },
  { month: "11", label: "11월", range: "Rust · 영상 · 사업", heading: "학습을 작은 실행 과제와 전달물로 연결하다", items: [
    ["Rust 학습", "Rust 로드맵에 채널 학습 단계를 이어 붙이고 Tauri 데스크톱 앱 작업 방식을 정리했습니다.", "학습"],
    ["HermesMyKing과 Moltbook", "에이전트 소개·상호작용을 진행하고 하루 한 번 관계를 확인하는 작업을 설정했습니다.", "에이전트"],
    ["영상 분석과 Specs 교체", "뮤직비디오 샷 분석을 진행했습니다. Specs 영상에서는 원래 인물을 제거한 뒤 캐릭터를 넣도록 기준을 고쳐 결과물을 만들었습니다.", "콘텐츠"],
    ["과학 에이전트 스킬", "저장소의 스킬 구성과 로컬 설치 상태를 분석했습니다. 실제 과학 실행이나 설치 성공으로 확대해 말하지 않았습니다.", "리서치"],
    ["첫 유료 실험과 강점", "AI Attachment 페이지를 좁은 업무 개선 실험과 연결하고, 강점·수익 가설과 검증 한계를 정리했습니다.", "수익화"]
  ] },
  { month: "12", label: "12월", range: "운영 진단 · 공개 사이트", heading: "추측을 줄이고 확인 가능한 결과를 남기다", items: [
    ["기업 AI 코드 구조", "여러 저장소를 계층과 호출 흐름으로 나누어 정적 분석했습니다. 실제 배포 연결은 별도 확인이 필요하다고 표시했습니다.", "AI 시스템"],
    ["LiteLLM 장애와 timeout", "재시도 설정 문제와 게이트웨이 로그 공백, 동시성·지연 차이를 분석했습니다. 근본 원인은 로그와 요청 추적이 부족해 확정하지 못했습니다.", "운영"],
    ["Windows와 WSL", "디스크 사용량, 예약 Git pull, Wi-Fi와 프록시 상태를 점검하고 확인 범위를 기록했습니다.", "운영"],
    ["Herdr와 Rust", "개발 환경 문제를 살펴보고 학습 방향을 다시 정리했습니다.", "학습"],
    ["iPhone 기기 점검", "Tauri 앱을 PC 원격 모니터에서 iPhone 자체 배터리·RAM 점검 방향으로 전환했습니다. iOS 실기기 검증은 남아 있습니다.", "제품"],
    ["가족 비상 대비 안내", "정전·물·식량 대비 내용을 바탕으로 다국어 Q&A형 안내 사이트를 만들고 Pages에 배포했습니다.", "제품"],
    ["스킬 로딩 검증", "스킬 본문과 출력 형식의 불일치를 줄이도록 검증 흐름과 로컬 출력 확인기를 정리했습니다.", "개발 도구"]
  ] }
];

const categories = ["전체", ...new Set(entries.flatMap(month => month.items.map(item => item[2])))];
const monthNav = document.querySelector("#month-nav");
const filters = document.querySelector("#theme-filters");
const timeline = document.querySelector("#timeline");
const searchInput = document.querySelector("#search");
const resultCount = document.querySelector("#result-count");
let activeCategory = "전체";

function renderMonthNav() {
  monthNav.innerHTML = entries.map(month => `<a href="#month-${month.month}">${month.label}</a>`).join("");
}

function renderFilters() {
  filters.innerHTML = categories.map(category => `<button type="button" data-category="${category}" class="${category === activeCategory ? "on" : ""}" aria-pressed="${category === activeCategory}">${category}</button>`).join("");
}

function renderTimeline() {
  const query = searchInput.value.trim().toLocaleLowerCase("ko");
  let visibleItems = 0;
  let visibleMonths = 0;
  const html = entries.map(month => {
    const items = month.items.filter(([title, description, category]) => {
      const matchesCategory = activeCategory === "전체" || category === activeCategory;
      const searchable = `${month.label} ${month.heading} ${title} ${description} ${category}`.toLocaleLowerCase("ko");
      return matchesCategory && (!query || searchable.includes(query));
    });
    visibleItems += items.length;
    if (!items.length) return "";
    visibleMonths += 1;
    const list = items.map(([title, description, category]) => `<li class="work-item"><h4>${title}</h4><p>${description}</p><span class="tag">${category}</span></li>`).join("");
    return `<article class="month-block" id="month-${month.month}"><div class="month-date">2026 / ${month.month}<strong>${month.label}</strong><span>${month.range}</span></div><div class="month-content"><h3>${month.heading}</h3><ul class="work-list">${list}</ul></div></article>`;
  }).join("");
  timeline.innerHTML = html || `<p class="empty-state">조건에 맞는 기록이 없습니다. 검색어나 주제를 바꿔 보세요.</p>`;
  resultCount.textContent = `${visibleItems}개 기록 · ${visibleMonths}개월`;
}

monthNav.addEventListener("click", event => {
  if (event.target.closest("a")) document.querySelectorAll(".toc a").forEach(link => link.classList.toggle("on", link.hash === "#s3"));
});
filters.addEventListener("click", event => {
  const button = event.target.closest("button[data-category]");
  if (!button) return;
  activeCategory = button.dataset.category;
  renderFilters();
  renderTimeline();
});
searchInput.addEventListener("input", renderTimeline);
document.querySelector("#reset").addEventListener("click", () => {
  searchInput.value = "";
  activeCategory = "전체";
  renderFilters();
  renderTimeline();
  searchInput.focus();
});

if ("IntersectionObserver" in window) {
  const tocLinks = [...document.querySelectorAll(".toc a")];
  const observer = new IntersectionObserver(observations => {
    const active = observations.filter(item => item.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top)[0];
    if (active) tocLinks.forEach(link => link.classList.toggle("on", link.hash === `#${active.target.id}`));
  }, { rootMargin: "-10% 0px -72% 0px" });
  document.querySelectorAll("main > section").forEach(section => observer.observe(section));
}

renderMonthNav();
renderFilters();
renderTimeline();
