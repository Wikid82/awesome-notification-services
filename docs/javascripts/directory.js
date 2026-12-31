/* Progressive enhancement for the home page service directory. */
(() => {
  function initDirectory() {
    const root = document.querySelector("[data-ans-directory]");
    if (!root || root.dataset.ansReady === "true") return;
    root.dataset.ansReady = "true";

    const list = root.querySelector("[data-ans-list]");
    const search = root.querySelector("[data-ans-search]");
    const catSelect = root.querySelector("[data-ans-category]");
    const countEl = root.querySelector("[data-ans-count]");
    const emptyEl = root.querySelector("[data-ans-empty]");
    const resetBtn = root.querySelector("[data-ans-reset]");
    const chips = Array.from(root.querySelectorAll("[data-ans-filter]"));
    const items = Array.from(list.querySelectorAll(".ans-dir-item"));

    // Sort once alphabetically by service name across categories.
    items
      .slice()
      .sort((a, b) =>
        (a.dataset.title || "").localeCompare(b.dataset.title || "", undefined, {
          sensitivity: "base",
        })
      )
      .forEach((item) => list.appendChild(item));

    let activeHosting = "all";

    function applyFilters() {
      const query = (search?.value || "").trim().toLowerCase();
      const cat = catSelect?.value || "all";
      let visible = 0;

      for (const item of items) {
        const hostingValues = (item.dataset.hosting || "").split(/\s+/);
        const matchHosting =
          activeHosting === "all" || hostingValues.includes(activeHosting);
        const matchCategory = cat === "all" || item.dataset.category === cat;
        const matchQuery = !query || (item.dataset.search || "").includes(query);
        const show = matchHosting && matchCategory && matchQuery;
        item.hidden = !show;
        if (show) visible += 1;
      }

      if (countEl) {
        countEl.textContent =
          visible === items.length
            ? `${visible} services`
            : `${visible} of ${items.length}`;
      }
      if (emptyEl) {
        emptyEl.hidden = visible !== 0;
      }
      list.hidden = visible === 0;
    }

    for (const chip of chips) {
      chip.addEventListener("click", () => {
        activeHosting = chip.dataset.ansFilter || "all";
        for (const c of chips) {
          const isSelected = c === chip;
          c.classList.toggle("is-active", isSelected);
          c.setAttribute("aria-pressed", String(isSelected));
        }
        applyFilters();
      });
    }

    if (search) {
      search.addEventListener("input", applyFilters);
      search.addEventListener("keydown", (event) => {
        if (event.key === "Escape" && search.value) {
          event.preventDefault();
          search.value = "";
          applyFilters();
        }
      });
    }

    if (catSelect) {
      catSelect.addEventListener("change", applyFilters);
    }

    if (resetBtn) {
      resetBtn.addEventListener("click", () => {
        activeHosting = "all";
        if (search) search.value = "";
        if (catSelect) catSelect.value = "all";
        for (const c of chips) {
          const isAll = c.dataset.ansFilter === "all";
          c.classList.toggle("is-active", isAll);
          c.setAttribute("aria-pressed", String(isAll));
        }
        applyFilters();
        search?.focus();
      });
    }

    applyFilters();
  }

  // Compatible with both standard loads and Zensical's navigation.instant.
  if (typeof document$ !== "undefined" && document$.subscribe) {
    document$.subscribe(initDirectory);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initDirectory);
  } else {
    initDirectory();
  }
})();
