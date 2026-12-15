(() => {
  "use strict";

  const cards = Array.isArray(window.GAMEFX_CATALOG) ? window.GAMEFX_CATALOG : [];
  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
  const escapeHTML = (value) => String(value).replace(/[&<>"']/g, (char) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  })[char]);

  const state = { category: "", technique: "", engine: "", query: "", sort: "default" };
  const accentColors = {
    orange: "#ff9c56", cyan: "#73d8d0", violet: "#b69bff", coral: "#ff7771",
    red: "#ff7771", sand: "#dfbd84", blue: "#7fb7ff", green: "#bce96e", gold: "#f4d17a"
  };
  const categoryNames = [...new Set(cards.map((card) => card.category))];
  const techniques = [...new Set(cards.flatMap((card) => card.techniques))];
  const engines = [...new Set(cards.flatMap((card) => card.engines))];

  function visualMarkup(card, large = false) {
    const rays = card.visual === "lightning" || card.visual === "burst";
    return `
      <div class="visual visual--${escapeHTML(card.visual)}${large ? " visual--large" : ""}"
           style="--fx:${accentColors[card.accent] || accentColors.orange}" aria-hidden="true">
        <span class="visual-index">${escapeHTML(card.id)} / GAME FX</span>
        <span class="visual-type">${escapeHTML(card.techniques[0]).toUpperCase()}</span>
        <span class="visual-mark">
          <i class="visual-orbit"></i><i class="visual-orbit visual-orbit--two"></i>
          <i class="visual-ring"></i><i class="visual-ring visual-ring--outer"></i>
          <i class="visual-core"></i>
          ${rays ? '<i class="visual-ray visual-ray--1"></i><i class="visual-ray visual-ray--2"></i><i class="visual-ray visual-ray--3"></i><i class="visual-ray visual-ray--4"></i>' : ""}
        </span>
      </div>`;
  }

  function renderFilterButtons() {
    const categoryRoot = $("#category-filters");
    const techniqueRoot = $("#technique-filters");
    const engineRoot = $("#engine-filters");
    if (!categoryRoot || !techniqueRoot || !engineRoot) return;

    categoryRoot.innerHTML = `<button class="filter-button" type="button" data-filter="category" data-value="" aria-pressed="${!state.category}">
      <span>全部配方</span><span class="filter-count">${cards.length}</span></button>` +
      categoryNames.map((name) => {
        const count = cards.filter((card) => card.category === name).length;
        return `<button class="filter-button" type="button" data-filter="category" data-value="${escapeHTML(name)}" aria-pressed="${state.category === name}">
          <span>${escapeHTML(name)}</span><span class="filter-count">${count}</span></button>`;
      }).join("");

    techniqueRoot.innerHTML = techniques.map((name) =>
      `<button class="filter-button" type="button" data-filter="technique" data-value="${escapeHTML(name)}" aria-pressed="${state.technique === name}">${escapeHTML(name)}</button>`
    ).join("");

    engineRoot.innerHTML = engines.map((name) =>
      `<button class="engine-button" type="button" data-filter="engine" data-value="${escapeHTML(name)}" aria-pressed="${state.engine === name}">${escapeHTML(name)}</button>`
    ).join("");

    $$("[data-filter]").forEach((button) => {
      button.addEventListener("click", () => {
        const key = button.dataset.filter;
        const value = button.dataset.value || "";
        state[key] = state[key] === value ? "" : value;
        renderFilterButtons();
        renderCards();
      });
    });
  }

  function getFilteredCards() {
    const normalizedQuery = state.query.trim().toLocaleLowerCase();
    const filtered = cards.filter((card) => {
      const searchable = [
        card.id, card.title, card.englishTitle, card.category, card.event, card.summary,
        ...card.techniques, ...card.engines, ...card.recipe, ...card.parameters, ...card.pitfalls
      ].join(" ").toLocaleLowerCase();
      return (!state.category || card.category === state.category) &&
        (!state.technique || card.techniques.includes(state.technique)) &&
        (!state.engine || card.engines.includes(state.engine)) &&
        (!normalizedQuery || searchable.includes(normalizedQuery));
    });
    if (state.sort === "easy") filtered.sort((a, b) => a.complexity - b.complexity || a.id.localeCompare(b.id));
    if (state.sort === "complex") filtered.sort((a, b) => b.complexity - a.complexity || a.id.localeCompare(b.id));
    if (state.sort === "title") filtered.sort((a, b) => a.title.localeCompare(b.title, "zh-CN"));
    return filtered;
  }

  function cardMarkup(card) {
    return `<button class="effect-card" type="button" data-card-id="${escapeHTML(card.id)}" aria-label="查看 ${escapeHTML(card.title)} 配方">
      ${visualMarkup(card)}
      <span class="card-content">
        <span class="card-meta"><span class="card-category">${escapeHTML(card.category)}</span><span class="card-id">${escapeHTML(card.id)}</span></span>
        <span class="card-title-row"><span class="card-title">${escapeHTML(card.title)}</span><span class="card-english">${escapeHTML(card.englishTitle)}</span></span>
        <span class="card-summary">${escapeHTML(card.summary)}</span>
        <span class="card-tags">${card.techniques.slice(0, 3).map((tag) => `<span class="tag">${escapeHTML(tag)}</span>`).join("")}</span>
        <span class="card-bottom"><span class="card-engine">${escapeHTML(card.engines.slice(0, 2).join(" · "))}</span>
          <span class="complexity" aria-label="复杂度 ${card.complexity} 级">${[1, 2, 3].map((step) => `<i class="${step <= card.complexity ? "is-on" : ""}"></i>`).join("")}</span>
          <span class="card-open">打开配方 <b aria-hidden="true">↗</b></span>
        </span>
      </span>
    </button>`;
  }

  function renderActiveFilters() {
    const root = $("#active-filters");
    const applied = [
      ["category", state.category], ["technique", state.technique], ["engine", state.engine]
    ].filter(([, value]) => value);
    root.innerHTML = applied.map(([key, value]) =>
      `<span class="active-chip">${escapeHTML(value)}<button type="button" data-clear-filter="${key}" aria-label="移除筛选：${escapeHTML(value)}">×</button></span>`
    ).join("") + (state.query ? `<span class="active-chip">搜索：${escapeHTML(state.query)}<button type="button" data-clear-query aria-label="清除搜索">×</button></span>` : "") +
      (applied.length || state.query ? `<button class="clear-filters" type="button" id="clear-filters">清除全部</button>` : "");

    $$("[data-clear-filter]", root).forEach((button) => button.addEventListener("click", () => {
      state[button.dataset.clearFilter] = "";
      renderFilterButtons();
      renderCards();
    }));
    const clearQuery = $("[data-clear-query]", root);
    if (clearQuery) clearQuery.addEventListener("click", () => {
      state.query = "";
      $("#search").value = "";
      renderCards();
      $("#search").focus();
    });
    const clearAll = $("#clear-filters", root);
    if (clearAll) clearAll.addEventListener("click", clearFilters);
  }

  function renderCards() {
    const visible = getFilteredCards();
    $("#card-grid").innerHTML = visible.map(cardMarkup).join("");
    $("#empty-state").hidden = visible.length > 0;
    $("#result-count").textContent = `${visible.length}/${cards.length}`;
    renderActiveFilters();
    $$(".effect-card").forEach((button) => button.addEventListener("click", () => openCard(button.dataset.cardId)));
  }

  function bulletList(items, className = "") {
    return `<ul class="detail-bullets ${className}">${items.map((item) => `<li>${escapeHTML(item)}</li>`).join("")}</ul>`;
  }

  function openCard(id) {
    const card = cards.find((entry) => entry.id === id);
    if (!card) return;
    const content = $("#detail-content");
    content.innerHTML = `
      <section class="detail-hero">
        ${visualMarkup(card, true)}
        <div>
          <div class="detail-eyebrow">${escapeHTML(card.id)} / ${escapeHTML(card.category.toUpperCase())}</div>
          <div class="detail-title-row"><h2 class="detail-title" id="detail-title">${escapeHTML(card.title)}</h2><span class="detail-english">${escapeHTML(card.englishTitle)}</span></div>
          <p class="detail-summary">${escapeHTML(card.summary)}</p>
          <span class="detail-status">${escapeHTML(card.status)}</span>
        </div>
      </section>
      <div class="detail-body">
        <div class="detail-context">
          <span class="tag">触发：${escapeHTML(card.event)}</span>
          ${card.engines.map((engine) => `<span class="tag">${escapeHTML(engine)}</span>`).join("")}
        </div>
        <section class="detail-section">
          <h3 class="detail-section-heading">制作步骤 <span>RECIPE</span></h3>
          <ol class="recipe-list">${card.recipe.map((step, index) => `<li><span>${String(index + 1).padStart(2, "0")}</span><div>${escapeHTML(step)}</div></li>`).join("")}</ol>
        </section>
        <div class="detail-columns">
          <section class="detail-section">
            <h3 class="detail-section-heading">可调参数 <span>KNOBS</span></h3>
            ${bulletList(card.parameters)}
          </section>
          <section class="detail-section">
            <h3 class="detail-section-heading">常见问题 <span>WATCH OUT</span></h3>
            ${bulletList(card.pitfalls)}
          </section>
        </div>
        <section class="detail-section">
          <h3 class="detail-section-heading">验收条件 <span>CHECK</span></h3>
          ${bulletList(card.acceptance, "detail-bullets--accept")}
        </section>
        <section class="detail-section">
          <h3 class="detail-section-heading">交给 Agent 的任务 <span>ADAPT BEFORE USE</span></h3>
          <div class="prompt-box">
            <button class="copy-button" type="button" data-copy-prompt="${escapeHTML(card.id)}">复制提示词</button>
            <pre>${escapeHTML(card.prompt)}</pre>
          </div>
        </section>
        <section class="detail-section">
          <h3 class="detail-section-heading">延伸来源 <span>SOURCES</span></h3>
          <div class="source-list">${card.sources.map((source) => {
            const external = /^https?:\/\//i.test(source.url);
            return `<a class="source-link" href="${escapeHTML(source.url)}"${external ? ' target="_blank" rel="noreferrer"' : ""}>${escapeHTML(source.label)} <span aria-hidden="true">↗</span></a>`;
          }).join("")}</div>
        </section>
      </div>`;
    $("#detail-dialog").showModal();
    const copyButton = $("[data-copy-prompt]", content);
    copyButton.addEventListener("click", () => copyPrompt(card.prompt, copyButton));
  }

  let toastTimer;
  function showToast(message) {
    const toast = $("#toast");
    const dialog = $("#detail-dialog");
    const host = dialog && dialog.open ? dialog : document.body;
    if (toast.parentElement !== host) host.append(toast);
    toast.textContent = message;
    toast.classList.add("is-visible");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove("is-visible"), 1900);
  }

  async function copyPrompt(text, triggerButton = null) {
    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(text);
      } else {
        const area = document.createElement("textarea");
        area.value = text;
        area.setAttribute("readonly", "");
        area.style.position = "fixed";
        area.style.opacity = "0";
        const dialog = $("#detail-dialog");
        (dialog.open ? dialog : document.body).append(area);
        area.focus();
        area.select();
        const copied = document.execCommand("copy");
        area.remove();
        if (!copied) throw new Error("Clipboard unavailable");
      }
      if (triggerButton) {
        triggerButton.textContent = "已复制";
        clearTimeout(triggerButton._resetTimer);
        triggerButton._resetTimer = setTimeout(() => {
          triggerButton.textContent = "复制提示词";
        }, 1600);
      }
      showToast("提示词已复制");
    } catch {
      showToast("复制失败，请手动选择提示词");
    }
  }

  function clearFilters() {
    state.category = "";
    state.technique = "";
    state.engine = "";
    state.query = "";
    $("#search").value = "";
    renderFilterButtons();
    renderCards();
  }

  $("#search").addEventListener("input", (event) => {
    state.query = event.target.value;
    renderCards();
  });
  $("#sort").addEventListener("change", (event) => {
    state.sort = event.target.value;
    renderCards();
  });
  $("#clear-empty").addEventListener("click", clearFilters);
  $("#dialog-close").addEventListener("click", () => $("#detail-dialog").close());
  $("#detail-dialog").addEventListener("close", () => {
    const toast = $("#toast");
    if (toast && toast.parentElement !== document.body) document.body.append(toast);
  });
  $("#detail-dialog").addEventListener("click", (event) => {
    if (event.target === $("#detail-dialog")) $("#detail-dialog").close();
  });
  $("#mobile-filter-button").addEventListener("click", (event) => {
    const open = $("#filters").classList.toggle("is-open");
    event.currentTarget.setAttribute("aria-expanded", String(open));
  });
  $("#mobile-menu").addEventListener("click", (event) => {
    const open = $(".top-links").classList.toggle("is-open");
    event.currentTarget.setAttribute("aria-expanded", String(open));
  });
  $$(".top-links a").forEach((link) => {
    link.addEventListener("click", () => {
      $(".top-links").classList.remove("is-open");
      $("#mobile-menu").setAttribute("aria-expanded", "false");
    });
  });
  document.addEventListener("keydown", (event) => {
    const dialog = $("#detail-dialog");
    if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
      if (dialog && dialog.open) return;
      event.preventDefault();
      $("#search").focus();
      return;
    }
    if (event.key === "Escape" && (!dialog || !dialog.open)) {
      if ($(".top-links").classList.contains("is-open")) {
        $(".top-links").classList.remove("is-open");
        $("#mobile-menu").setAttribute("aria-expanded", "false");
      }
    }
  });

  function syncCatalogCounters() {
    const total = String(cards.length);
    const paddedTotal = total.padStart(2, "0");
    const paddedEngines = String(engines.length).padStart(2, "0");
    $$("[data-catalog-count]").forEach((el) => { el.textContent = total; });
    $$("[data-engine-count]").forEach((el) => { el.textContent = paddedEngines; });
    $$("[data-catalog-range]").forEach((el) => { el.textContent = cards.length ? `01 — ${paddedTotal}` : "00"; });
  }

  syncCatalogCounters();
  renderFilterButtons();
  renderCards();
})();
