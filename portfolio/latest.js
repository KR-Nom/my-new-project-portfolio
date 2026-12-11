"use strict";

/**
 * 목적: 분야별 사례와 선택 상태·표시 개수를 함께 갱신합니다.
 * Args: category {string}, projects {HTMLElement[]}, buttons {HTMLButtonElement[]}, status {HTMLElement}.
 * Returns: {void} 없음.
 * Raises: 없음. 페이지에 등록된 분야만 사용합니다.
 * Side Effects: hidden, aria-pressed, 선택 클래스와 안내 문구를 변경합니다.
 */
function applyProjectFilter(category, projects, buttons, status) {
  let visibleCount = 0;
  for (const project of projects) {
    project.hidden = category !== "all" && project.dataset.category !== category;
    if (!project.hidden) visibleCount += 1;
  }
  for (const button of buttons) {
    const selected = button.dataset.filter === category;
    button.setAttribute("aria-pressed", String(selected));
    button.classList.toggle("is-active", selected);
  }
  status.textContent = `${visibleCount}개의 프로젝트`;
}

/**
 * 목적: 바로 연결한 사례의 필터와 접힘 상태를 해제합니다.
 * Args: id {string} 사례 ID, projects·buttons는 DOM 배열, status는 개수 안내 요소.
 * Returns: {HTMLElement|null} 연결한 사례. 대상이 없으면 null입니다.
 * Raises: 없음. 알려지지 않은 ID는 무시합니다.
 * Side Effects: 숨겨진 사례를 모두 표시하고 대상 details를 펼칩니다.
 */
function openProject(id, projects, buttons, status) {
  for (const project of projects) {
    if (project.id !== id) continue;
    if (project.hidden) applyProjectFilter("all", projects, buttons, status);
    const details = project.querySelector(".case-details");
    if (details) details.open = true;
    return project;
  }
  return null;
}

/**
 * 목적: URL로 연결한 사례를 표시한 뒤 그 위치로 이동합니다.
 * Args: projects·buttons는 DOM 배열, status는 개수 안내 요소.
 * Returns: {void} 없음.
 * Raises: 없음. 사례와 무관한 해시는 무시합니다.
 * Side Effects: 필요한 경우 필터·details를 바꾸고 화면을 이동합니다.
 */
function revealLinkedProject(projects, buttons, status) {
  const project = openProject(window.location.hash.slice(1), projects, buttons, status);
  if (project) project.scrollIntoView({ block: "start", behavior: "auto" });
}

/**
 * 목적: 현재 읽는 구간을 상단 메뉴의 접근성 상태로 표시합니다.
 * Args: links {HTMLAnchorElement[]} 주요 메뉴 링크, sections {HTMLElement[]} 읽기 구간.
 * Returns: {void} 없음.
 * Raises: 없음.
 * Side Effects: 메뉴의 aria-current 속성만 변경합니다.
 */
function updateActiveNavigation(links, sections) {
  // 앵커 도착 여백과 같은 CSS 값을 읽어 작은 화면에서도 구간 진입을 함께 표시합니다.
  const scrollPadding = parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 0;
  const headerBottom = document.querySelector(".site-header")?.getBoundingClientRect().bottom || 0;
  const activationLine = Math.max(scrollPadding, headerBottom) + 32;
  let activeId = "";
  for (const section of sections) {
    if (section.getBoundingClientRect().top <= activationLine) {
      activeId = section.id === "selected" ? "projects" : section.id === "experience-catalog" ? "experience-record" : section.id;
    }
  }
  // 마지막 구간이 짧아 활성 기준선에 닿지 못해도 문서 끝에서는 자료 메뉴를 표시합니다.
  const atBottom = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
  if (atBottom && sections.length > 0) activeId = sections[sections.length - 1].id;
  for (const link of links) {
    if (link.getAttribute("href") === `#${activeId}`) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
}

/**
 * 목적: 필터·바로가기·현재 위치·인쇄 복원을 연결합니다. 상세 접기는 HTML 자체 기능입니다.
 * Args: 없음.
 * Returns: {void} 없음.
 * Raises: 없음. 필수 필터 요소가 없으면 정적 페이지로 남깁니다.
 * Side Effects: DOM 상태를 갱신하고 클릭·스크롤·해시·인쇄 이벤트를 등록합니다.
 */
function initializePortfolio() {
  const toolbar = document.querySelector("[data-project-filters]");
  const status = document.querySelector("[data-filter-status]");
  const projects = Array.from(document.querySelectorAll(".project[data-category]"));
  const buttons = Array.from(document.querySelectorAll("[data-filter]"));
  const links = Array.from(document.querySelectorAll('.main-nav a[href^="#"]'));
  const sections = Array.from(document.querySelectorAll("#selected, #projects, #experience, #experience-record, #experience-catalog, #documents"));
  if (!toolbar || !status || projects.length === 0 || buttons.length === 0) return;
  let navigationFrame = 0;
  let printState = null;

  /**
   * 목적: 분야 버튼을 누르면 해당 사례만 표시합니다.
   * Args: event {MouseEvent} 클릭 이벤트.
   * Returns: {void} 없음.
   * Raises: 없음. 필터 밖 클릭은 무시합니다.
   * Side Effects: 사례·선택 버튼·개수 상태를 변경합니다.
   */
  function handleFilterClick(event) {
    if (!(event.target instanceof Element)) return;
    const button = event.target.closest("button[data-filter]");
    if (!button || !toolbar.contains(button)) return;
    applyProjectFilter(button.dataset.filter, projects, buttons, status);
  }

  /**
   * 목적: 같은 해시를 다시 누르는 경우에도 대표 작업을 펼칩니다.
   * Args: event {MouseEvent} 문서 클릭 이벤트.
   * Returns: {void} 없음.
   * Raises: 없음. 사례 바로가기 외 클릭은 무시합니다.
   * Side Effects: 대상 사례를 펼칩니다. 기본 앵커 이동과 키보드 동작은 유지합니다.
   */
  function handleProjectLinkClick(event) {
    if (!(event.target instanceof Element)) return;
    const link = event.target.closest("a[data-project-link]");
    if (link) openProject(link.hash.slice(1), projects, buttons, status);
  }

  /**
   * 목적: 주소 이동·뒤로가기에 맞춰 사례와 현재 메뉴를 갱신합니다.
   * Args: 없음.
   * Returns: {void} 없음.
   * Raises: 없음.
   * Side Effects: 사례를 펼치고 메뉴 상태·스크롤 위치를 변경할 수 있습니다.
   */
  function handleHashChange() {
    revealLinkedProject(projects, buttons, status);
    updateActiveNavigation(links, sections);
  }

  /**
   * 목적: 예약한 프레임에서 현재 메뉴만 갱신합니다.
   * Args: 없음.
   * Returns: {void} 없음.
   * Raises: 없음.
   * Side Effects: 프레임 예약 상태와 메뉴 aria-current를 변경합니다.
   */
  function renderNavigation() {
    navigationFrame = 0;
    updateActiveNavigation(links, sections);
  }

  /**
   * 목적: 스크롤 이벤트를 화면 프레임당 한 번으로 묶습니다.
   * Args: 없음.
   * Returns: {void} 없음.
   * Raises: 없음.
   * Side Effects: 브라우저의 다음 프레임 콜백을 예약합니다.
   */
  function handleNavigationScroll() {
    if (!navigationFrame) navigationFrame = window.requestAnimationFrame(renderNavigation);
  }

  /**
   * 목적: 인쇄 시 필터나 접힘으로 누락되는 사례가 없게 합니다.
   * Args: 없음.
   * Returns: {void} 없음.
   * Raises: 없음. 중복 인쇄 준비 이벤트는 무시합니다.
   * Side Effects: 표시·접힘 상태를 메모리에 보관한 뒤 모든 사례를 펼칩니다.
   */
  function preparePrint() {
    if (printState) return;
    printState = [];
    for (const project of projects) {
      const details = project.querySelector(".case-details");
      printState.push({ project, hidden: project.hidden, details, open: details?.open });
      project.hidden = false;
      if (details) details.open = true;
    }
  }

  /**
   * 목적: 인쇄 완료·취소 후 사용자가 보던 상태를 복원합니다.
   * Args: 없음.
   * Returns: {void} 없음.
   * Raises: 없음. 보관 상태가 없으면 종료합니다.
   * Side Effects: 사례 표시·접힘 상태를 복원하고 임시 메모리를 비웁니다.
   */
  function restoreAfterPrint() {
    if (!printState) return;
    for (const item of printState) {
      item.project.hidden = item.hidden;
      if (item.details) item.details.open = item.open;
    }
    printState = null;
    updateActiveNavigation(links, sections);
  }

  toolbar.addEventListener("click", handleFilterClick);
  document.addEventListener("click", handleProjectLinkClick);
  window.addEventListener("hashchange", handleHashChange);
  window.addEventListener("scroll", handleNavigationScroll, { passive: true });
  window.addEventListener("resize", handleNavigationScroll);
  window.addEventListener("beforeprint", preparePrint);
  window.addEventListener("afterprint", restoreAfterPrint);
  toolbar.hidden = false;
  handleHashChange();
}

initializePortfolio();
