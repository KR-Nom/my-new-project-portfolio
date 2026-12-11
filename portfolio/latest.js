"use strict";

/**
 * 목적: 선택한 분야에 맞는 프로젝트를 표시하고 필터의 선택 상태를 동기화합니다.
 * Args: category {string} 표시할 분야 또는 "all", projects {HTMLElement[]} 사례 요소,
 * buttons {HTMLButtonElement[]} 필터 버튼, status {HTMLElement} 결과 안내 요소.
 * Returns: {void} 반환값이 없습니다.
 * Raises: 없음. 등록된 버튼의 분야 값만 호출자가 전달합니다.
 * Side Effects: DOM의 hidden, aria-pressed, CSS 클래스와 결과 안내 문구를 변경합니다.
 */
function applyProjectFilter(category, projects, buttons, status) {
  let visibleCount = 0;
  for (const project of projects) {
    const visible = category === "all" || project.dataset.category === category;
    project.hidden = !visible;
    if (visible) visibleCount += 1;
  }
  for (const button of buttons) {
    const selected = button.dataset.filter === category;
    button.setAttribute("aria-pressed", String(selected));
    button.classList.toggle("is-active", selected);
  }
  status.textContent = `${visibleCount}개의 프로젝트`;
}

/**
 * 목적: 해시로 직접 연결된 프로젝트가 필터에 가려진 경우 전체 사례를 다시 표시합니다.
 * Args: projects {HTMLElement[]} 사례 요소, buttons {HTMLButtonElement[]} 필터 버튼,
 * status {HTMLElement} 결과 안내 요소.
 * Returns: {void} 반환값이 없습니다.
 * Raises: 없음. 일치하는 사례가 없는 해시는 무시합니다.
 * Side Effects: 해당 사례가 숨겨져 있을 때 프로젝트 필터와 결과 안내를 초기화합니다.
 */
function revealLinkedProject(projects, buttons, status) {
  const fragment = window.location.hash.slice(1);
  for (const project of projects) {
    if (project.id !== fragment || !project.hidden) continue;
    applyProjectFilter("all", projects, buttons, status);
    project.scrollIntoView({ block: "start", behavior: "auto" });
    break;
  }
}

/**
 * 목적: 정적 HTML에 분야별 필터를 추가하며, 스크립트 없이도 전체 내용을 읽을 수 있게 합니다.
 * Args: 없음.
 * Returns: {void} 반환값이 없습니다.
 * Raises: 없음. 필수 요소가 없으면 필터를 노출하지 않고 종료합니다.
 * Side Effects: 필터 도구 모음을 표시하고 클릭·해시 변경 이벤트를 등록합니다.
 */
function initializePortfolio() {
  const toolbar = document.querySelector("[data-project-filters]");
  const status = document.querySelector("[data-filter-status]");
  const projects = Array.from(document.querySelectorAll(".project[data-category]"));
  const buttons = Array.from(document.querySelectorAll("[data-filter]"));
  if (!toolbar || !status || projects.length === 0 || buttons.length === 0) return;

  /**
   * 목적: 클릭된 필터 버튼이 요청한 분야를 표시합니다.
   * Args: event {MouseEvent} 도구 모음에서 발생한 클릭 이벤트.
   * Returns: {void} 반환값이 없습니다.
   * Raises: 없음. 필터 버튼 외 요소의 클릭은 무시합니다.
   * Side Effects: 프로젝트 표시 여부와 버튼·안내 문구를 갱신합니다.
   */
  function handleFilterClick(event) {
    if (!(event.target instanceof Element)) return;
    const button = event.target.closest("button[data-filter]");
    if (!button || !toolbar.contains(button)) return;
    applyProjectFilter(button.dataset.filter, projects, buttons, status);
  }

  /**
   * 목적: URL 해시 변경 시 직접 연결된 프로젝트가 표시되도록 보장합니다.
   * Args: 없음.
   * Returns: {void} 반환값이 없습니다.
   * Raises: 없음.
   * Side Effects: 숨겨진 프로젝트로 이동하면 필터를 초기화하고 해당 위치로 이동합니다.
   */
  function handleHashChange() {
    revealLinkedProject(projects, buttons, status);
  }

  toolbar.addEventListener("click", handleFilterClick);
  window.addEventListener("hashchange", handleHashChange);
  toolbar.hidden = false;
  handleHashChange();
}

initializePortfolio();
