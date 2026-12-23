(() => {
  const SPEAKER_COLORS = ["#6d28d9", "#2563eb", "#059669", "#d97706", "#db2777"];
  const MOOD_ORDER = ["sunrise-mist", "starlit-indigo", "moonlit-ocean", "golden-hearth"];

  const AGE_ICONS = {
    users: `<svg viewBox="0 0 24 24" width="28" height="28" fill="currentColor" aria-hidden="true">
      <circle cx="9" cy="8.5" r="2.7"/><circle cx="15.5" cy="9.5" r="2.2"/><circle cx="12" cy="7" r="2.4" opacity="0.9"/>
      <path d="M3.5 18.5c0-2.6 2.5-4.3 5.5-4.3s5.5 1.7 5.5 4.3v1H3.5v-1z"/>
      <path d="M14.3 14.5c2.9 0 5.7 1.4 5.7 4v1h-4.5v-1c0-1.6-.5-3-1.2-4z" opacity="0.9"/>
    </svg>`,
    baby: `<svg viewBox="0 0 24 24" width="28" height="28" fill="currentColor" aria-hidden="true">
      <path d="M12 3a9 9 0 1 0 9 9 9 9 0 0 0-9-9zm-1.1 2.2c.6.8 1.9 1.1 2.9.6-.1 1.1-1.1 1.9-2.2 1.8-.9-.1-1.6-.8-1.6-1.7.3-.2.6-.5.9-.7zM8.8 11.5a1.1 1.1 0 1 1 0 2.2 1.1 1.1 0 0 1 0-2.2zm6.4 0a1.1 1.1 0 1 1 0 2.2 1.1 1.1 0 0 1 0-2.2zm-6.5 4.1a.9.9 0 0 1 1.3.1c.5.6 1.2.9 2 .9s1.5-.3 2-.9a.9.9 0 1 1 1.4 1.1c-.8 1-2 1.6-3.4 1.6s-2.6-.6-3.4-1.6a.9.9 0 0 1 .1-1.2z"/>
    </svg>`,
    grad: `<svg viewBox="0 0 24 24" width="28" height="28" fill="currentColor" aria-hidden="true">
      <path d="M12 3L2 8l10 5 8-4v6h2V8L12 3z"/>
      <path d="M6 12.1v4.2c0 1.9 2.7 3.7 6 3.7s6-1.8 6-3.7v-4.2l-6 3-6-3z"/>
    </svg>`,
    rocket: `<svg viewBox="0 0 24 24" width="28" height="28" fill="currentColor" aria-hidden="true">
      <path d="M14.7 3.2c2.9-.4 5.7.1 6.1.5.4.4.9 3.2.5 6.1-.4 2.8-2.2 5.4-4.7 7.6l-3.6-.8-4.4-4.4-.8-3.6c2.2-2.5 4.8-4.3 6.9-5.4zm.3 4.8a1.7 1.7 0 1 0 0 3.4 1.7 1.7 0 0 0 0-3.4z"/>
      <path d="M6.8 11.9l-2.6 1.1-.7 3.3 2.5-1.1zM12.1 17.2l-1.1 2.6-3.3.7 1.1-2.5z"/>
      <path d="M5.5 16.5c-1 .9-1.9 2.4-2.1 4.1 1.7-.2 3.2-1.1 4.1-2.1l-2-2z" opacity="0.85"/>
    </svg>`,
  };

  const state = {
    ageCategories: [],
    stories: [],
    filtered: [],
    selectedAgeCategory: "all",
    selectedGenre: "all",
    search: "",
    currentStory: null,
    readerMode: "scenes", // "scenes" (4-scene storybook) or "comic" (full 3-panel)
    currentPageIndex: 0,
    showAllPages: false,
  };

  const els = {
    brandHomeBtn: document.getElementById("brandHomeBtn"),
    headerStats: document.getElementById("headerStats"),
    studioView: document.getElementById("studioView"),
    readerView: document.getElementById("readerView"),
    surpriseLibraryBtn: document.getElementById("surpriseLibraryBtn"),
    ageCardGrid: document.getElementById("ageCardGrid"),
    searchInput: document.getElementById("searchInput"),
    genreSelect: document.getElementById("genreSelect"),
    resultsCount: document.getElementById("resultsCount"),
    clearFiltersBtn: document.getElementById("clearFiltersBtn"),
    storyGrid: document.getElementById("storyGrid"),
    backToLibraryBtn: document.getElementById("backToLibraryBtn"),
    toggleReaderModeBtn: document.getElementById("toggleReaderModeBtn"),
    storyHeaderCard: document.getElementById("storyHeaderCard"),
    storyScenesContainer: document.getElementById("storyScenesContainer"),
    comicModeWrapper: document.getElementById("comicModeWrapper"),
    pageNavBar: document.getElementById("pageNavBar"),
    pageTabs: document.getElementById("pageTabs"),
    prevPageBtn: document.getElementById("prevPageBtn"),
    nextPageBtn: document.getElementById("nextPageBtn"),
    toggleAllPagesBtn: document.getElementById("toggleAllPagesBtn"),
    comicPagesContainer: document.getElementById("comicPagesContainer"),
    moralSpotlight: document.getElementById("moralSpotlight"),
    footerPrevStoryBtn: document.getElementById("footerPrevStoryBtn"),
    footerNextStoryBtn: document.getElementById("footerNextStoryBtn"),
  };

  function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = String(text ?? "");
    return div.innerHTML;
  }

  function countForCategory(catId) {
    if (catId === "all") return state.stories.length;
    return state.stories.filter((s) => s.age_category === catId).length;
  }

  async function init() {
    const storiesRes = await fetch("/api/stories");
    const storiesPayload = await storiesRes.json();

    state.stories = storiesPayload.stories || [];
    state.ageCategories = storiesPayload.age_categories || [];

    els.headerStats.innerHTML = `
      <span class="stat-pill">${state.stories.length} Library Stories</span>
      <span class="stat-pill">4 Scenes Each</span>
    `;

    renderAgeCards();
    populateGenreSelect();
    applyFilters();

    const initialId = document.body.dataset.initialStory || getHashStoryId();
    if (initialId) {
      openStory(initialId, false);
    }
  }

  function getHashStoryId() {
    const hash = window.location.hash || "";
    const match = hash.match(/^#story=([A-Za-z0-9-]+)$/);
    return match ? match[1] : "";
  }

  function renderAgeCards() {
    els.ageCardGrid.innerHTML = state.ageCategories
      .map((cat) => {
        const isActive = state.selectedAgeCategory === cat.id;
        const count = countForCategory(cat.id);
        return `
          <button
            type="button"
            class="age-card${isActive ? " active" : ""}"
            role="radio"
            aria-checked="${isActive}"
            data-age-id="${escapeHtml(cat.id)}"
            title="${escapeHtml(cat.description)}"
          >
            <span class="age-icon">${AGE_ICONS[cat.icon] || AGE_ICONS.users}</span>
            <span class="age-label">${escapeHtml(cat.label)}</span>
            <span class="age-count">${count} ${count === 1 ? "story" : "stories"}</span>
          </button>
        `;
      })
      .join("");

    els.ageCardGrid.querySelectorAll(".age-card").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.selectedAgeCategory = btn.dataset.ageId;
        state.selectedGenre = "all";
        renderAgeCards();
        populateGenreSelect();
        applyFilters();
      });
    });
  }

  function populateGenreSelect() {
    const base =
      state.selectedAgeCategory === "all"
        ? state.stories
        : state.stories.filter((s) => s.age_category === state.selectedAgeCategory);
    const genres = [...new Set(base.map((s) => s.genre))].sort();
    els.genreSelect.innerHTML = `<option value="all">All Genres</option>`;
    genres.forEach((genre) => {
      const opt = document.createElement("option");
      opt.value = genre;
      opt.textContent = genre;
      if (genre === state.selectedGenre) opt.selected = true;
      els.genreSelect.appendChild(opt);
    });
  }

  function applyFilters() {
    const q = state.search.trim().toLowerCase();
    state.filtered = state.stories.filter((s) => {
      if (state.selectedAgeCategory !== "all" && s.age_category !== state.selectedAgeCategory) {
        return false;
      }
      if (state.selectedGenre !== "all" && s.genre !== state.selectedGenre) return false;
      if (!q) return true;
      return (
        s.story_id.toLowerCase().includes(q) ||
        s.title.toLowerCase().includes(q) ||
        s.genre.toLowerCase().includes(q) ||
        s.moral.toLowerCase().includes(q) ||
        (s.age_label || "").toLowerCase().includes(q)
      );
    });

    const isFiltered =
      state.selectedAgeCategory !== "all" || state.selectedGenre !== "all" || q.length > 0;
    els.clearFiltersBtn.classList.toggle("hidden", !isFiltered);
    els.resultsCount.textContent = `Showing ${state.filtered.length} of ${state.stories.length} stories`;
    renderStoryGrid();
  }

  function renderStoryGrid() {
    if (!state.filtered.length) {
      els.storyGrid.innerHTML = `
        <div class="studio-card empty-state">
          <h3>No matching stories found</h3>
          <p>Try resetting your search or selecting All Age above.</p>
        </div>
      `;
      return;
    }

    els.storyGrid.innerHTML = state.filtered
      .map(
        (s) => `
        <article class="story-card">
          <div>
            <div class="card-badges">
              <span class="badge badge-id">${escapeHtml(s.story_id)}</span>
              <span class="badge badge-age-${escapeHtml(s.age_category || "all")}">${escapeHtml(s.age_label || `Ages ${s.age_group}`)}</span>
              <span class="badge badge-genre">${escapeHtml(s.genre)}</span>
            </div>
            <h3>${escapeHtml(s.title)}</h3>
            <p class="story-moral-preview">${escapeHtml(s.moral)}</p>
          </div>
          <div class="card-footer">
            <button type="button" class="btn btn-purple btn-sm read-btn" data-story-id="${escapeHtml(s.story_id)}">
              Read 4 Scenes &rarr;
            </button>
          </div>
        </article>
      `
      )
      .join("");

    els.storyGrid.querySelectorAll(".read-btn").forEach((btn) => {
      btn.addEventListener("click", () => openStory(btn.dataset.storyId));
    });
  }

  /* Alternating 4-scene card renderer (shows moral inside Scene 4) */
  function renderSceneCards(scenes, moral = "") {
    return (scenes || [])
      .map((scene, idx) => {
        const isVisualLeft = scene.scene_number % 2 === 1; // Scene 1 & 3: visual left, Scene 2 & 4: visual right
        const mood = scene.mood || MOOD_ORDER[idx % MOOD_ORDER.length];
        const badgeName = scene.badge_label || scene.speaker || "Hero";
        const avatarChar = badgeName.trim().charAt(0).toUpperCase() || "Y";
        const moralMarkup =
          scene.scene_number === 4 && moral
            ? `<div class="page-moral-box">
                 <span class="page-moral-tag">Moral</span>
                 <p>${escapeHtml(moral)}</p>
               </div>`
            : "";
        return `
          <article class="scene-card" aria-label="Scene ${scene.scene_number}: ${escapeHtml(scene.scene_title)}">
            <div class="scene-card-header">
              <span class="scene-pill">SCENE ${scene.scene_number}</span>
              <span class="scene-title">${escapeHtml(scene.scene_title)}</span>
            </div>

            <div class="scene-body${isVisualLeft ? " visual-left" : ""}">
              <div class="scene-text-col">
                <div class="dialogue-bubble">
                  <span class="dialogue-speaker">${escapeHtml(scene.speaker)}</span>
                  <p>&ldquo;${escapeHtml(scene.dialogue)}&rdquo;</p>
                </div>
                <p class="scene-narration">${escapeHtml(scene.narration)}</p>
                ${moralMarkup}
              </div>

              <div class="scene-visual-frame mood-${escapeHtml(mood)}">
                <span class="visual-frame-label">Scene Description &middot; Text-Only (No Image)</span>
                <p class="visual-frame-desc">${escapeHtml(scene.scene_description)}</p>
                <span class="character-pill-badge">
                  <span class="character-pill-avatar">${escapeHtml(avatarChar)}</span>
                  ${escapeHtml(badgeName)}
                </span>
              </div>
            </div>
          </article>
        `;
      })
      .join("");
  }

  function renderStoryMetaCard(container, story) {
    const colorMap = speakerColorMap(story);
    container.innerHTML = `
      <div class="card-badges">
        <span class="badge badge-id">${escapeHtml(story.story_id)}</span>
        <span class="badge badge-age-${escapeHtml(story.age_category || "all")}">${escapeHtml(story.age_label || `Ages ${story.age_group}`)}</span>
        <span class="badge badge-genre">${escapeHtml(story.genre)}</span>
        <span class="badge badge-textonly">Text-Only Concept</span>
      </div>
      <h3>${escapeHtml(story.title)}</h3>
      <p class="story-synopsis">${escapeHtml(story.description)}</p>
      <div class="cast-strip">
        ${(story.characters || [])
          .map(
            (ch) => `
            <div class="cast-chip">
              <div class="cast-chip-head">
                <span class="char-dot" style="background:${colorMap[ch.name] || "#6d28d9"}"></span>
                <strong>${escapeHtml(ch.name)}</strong>
                <span class="cast-role">${escapeHtml(ch.role)}</span>
              </div>
              <p>${escapeHtml(ch.description)}</p>
            </div>
          `
          )
          .join("")}
      </div>
    `;
  }

  function convertDatasetStoryToScenes(story) {
    const heroName = (story.characters && story.characters[0] && story.characters[0].name) || "Hero";
    return (story.pages || []).map((pg, idx) => {
      const panels = pg.panels || [];
      const primary = panels[0] || {};
      const keyDialogue =
        (primary.dialogue && primary.dialogue[0]) ||
        (panels[1] && panels[1].dialogue && panels[1].dialogue[0]) || {
          character: heroName,
          text: "",
        };
      const combinedNarration = panels
        .map((p) => (p.narration || "").trim())
        .filter(Boolean)
        .slice(0, 2)
        .join(" ");
      return {
        scene_number: pg.page_number,
        scene_title: pg.page_title,
        speaker: keyDialogue.character,
        dialogue: keyDialogue.text,
        narration: combinedNarration || primary.narration || "",
        scene_description: primary.scene_description || "",
        mood: MOOD_ORDER[idx % MOOD_ORDER.length],
        badge_label: heroName,
      };
    });
  }

  async function openStory(storyId, pushHistory = true) {
    const res = await fetch(`/stories/${encodeURIComponent(storyId)}`);
    if (!res.ok) return;
    const story = await res.json();
    state.currentStory = story;
    state.currentPageIndex = 0;

    if (pushHistory) {
      window.history.pushState({ storyId }, "", `/read/${encodeURIComponent(storyId)}`);
    }

    els.studioView.classList.add("hidden");
    els.readerView.classList.remove("hidden");
    renderReader();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function showStudio(pushHistory = true) {
    state.currentStory = null;
    els.readerView.classList.add("hidden");
    els.studioView.classList.remove("hidden");
    if (pushHistory && window.location.pathname !== "/") {
      window.history.pushState({}, "", "/");
    }
  }

  function speakerColorMap(story) {
    const map = {};
    (story.characters || []).forEach((ch, idx) => {
      map[ch.name] = SPEAKER_COLORS[idx % SPEAKER_COLORS.length];
    });
    return map;
  }

  function renderReader() {
    const story = state.currentStory;
    if (!story) return;

    renderStoryMetaCard(els.storyHeaderCard, story);

    const isScenes = state.readerMode === "scenes";
    els.toggleReaderModeBtn.textContent = isScenes
      ? "Switch to 3-Panel Comic View"
      : "Switch to 4-Scene Storybook View";
    els.storyScenesContainer.classList.toggle("hidden", !isScenes);
    els.comicModeWrapper.classList.toggle("hidden", isScenes);

    if (isScenes) {
      els.storyScenesContainer.innerHTML = renderSceneCards(
        convertDatasetStoryToScenes(story),
        story.moral
      );
    } else {
      const colorMap = speakerColorMap(story);
      els.toggleAllPagesBtn.textContent = state.showAllPages ? "Single Page View" : "Show All 4 Pages";
      renderPageTabs();
      renderComicPages(colorMap);
    }

    els.moralSpotlight.innerHTML = `
      <span class="moral-label">Story Moral</span>
      <p class="moral-text">${escapeHtml(story.moral)}</p>
    `;

    const idx = state.stories.findIndex((s) => s.story_id === story.story_id);
    els.footerPrevStoryBtn.disabled = idx <= 0;
    els.footerNextStoryBtn.disabled = idx < 0 || idx >= state.stories.length - 1;
  }

  function renderPageTabs() {
    const pages = state.currentStory.pages || [];
    els.pageTabs.innerHTML = "";
    pages.forEach((pg, idx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.role = "tab";
      btn.ariaSelected = String(idx === state.currentPageIndex);
      btn.className = `page-tab${idx === state.currentPageIndex ? " active" : ""}`;
      btn.textContent = `Page ${pg.page_number}: ${pg.page_title}`;
      btn.addEventListener("click", () => {
        state.currentPageIndex = idx;
        state.showAllPages = false;
        renderReader();
      });
      els.pageTabs.appendChild(btn);
    });

    els.prevPageBtn.disabled = state.showAllPages || state.currentPageIndex === 0;
    els.nextPageBtn.disabled = state.showAllPages || state.currentPageIndex >= pages.length - 1;
  }

  function renderComicPages(colorMap) {
    const pages = state.currentStory.pages || [];
    const visiblePages = state.showAllPages ? pages : [pages[state.currentPageIndex]].filter(Boolean);

    els.comicPagesContainer.innerHTML = visiblePages
      .map(
        (pg) => `
        <section class="comic-page" aria-label="Page ${pg.page_number}: ${escapeHtml(pg.page_title)}">
          <div class="comic-page-banner">
            <span class="scene-pill">Page ${pg.page_number} of ${pages.length}</span>
            <h2>${escapeHtml(pg.page_title)}</h2>
          </div>
          <div class="panels-grid">
            ${(pg.panels || [])
              .map(
                (panel) => `
                <article class="comic-panel">
                  <div><span class="panel-badge">Panel ${panel.panel_number}</span></div>
                  <div class="scene-box">
                    <span class="scene-box-label">Scene (Text-Only)</span>
                    ${escapeHtml(panel.scene_description)}
                  </div>
                  <div class="narration-box">${escapeHtml(panel.narration)}</div>
                  <div class="dialogue-stack">
                    ${(panel.dialogue || [])
                      .map((line) => {
                        const color = colorMap[line.character] || "#6d28d9";
                        return `
                          <div class="speech-bubble">
                            <span class="speaker-tag">
                              <span class="char-dot" style="background:${color}"></span>
                              ${escapeHtml(line.character)}
                            </span>
                            <p>&ldquo;${escapeHtml(line.text)}&rdquo;</p>
                          </div>
                        `;
                      })
                      .join("")}
                  </div>
                </article>
              `
              )
              .join("")}
          </div>
          ${
            pg.page_number === 4 && state.currentStory.moral
              ? `<div class="page-moral-box page-moral-box-wide">
                   <span class="page-moral-tag">Page 4 &middot; Story Moral</span>
                   <p>${escapeHtml(state.currentStory.moral)}</p>
                 </div>`
              : ""
          }
        </section>
      `
      )
      .join("");
  }

  // Event listeners
  els.surpriseLibraryBtn.addEventListener("click", () => {
    const pool = state.filtered.length ? state.filtered : state.stories;
    if (!pool.length) return;
    const pick = pool[Math.floor(Math.random() * pool.length)];
    openStory(pick.story_id);
  });

  els.searchInput.addEventListener("input", (e) => {
    state.search = e.target.value;
    applyFilters();
  });

  els.genreSelect.addEventListener("change", (e) => {
    state.selectedGenre = e.target.value;
    applyFilters();
  });

  els.clearFiltersBtn.addEventListener("click", () => {
    state.selectedAgeCategory = "all";
    state.selectedGenre = "all";
    state.search = "";
    els.searchInput.value = "";
    renderAgeCards();
    populateGenreSelect();
    applyFilters();
  });

  els.brandHomeBtn.addEventListener("click", () => showStudio());
  els.backToLibraryBtn.addEventListener("click", () => showStudio());

  els.toggleReaderModeBtn.addEventListener("click", () => {
    state.readerMode = state.readerMode === "scenes" ? "comic" : "scenes";
    renderReader();
  });

  els.toggleAllPagesBtn.addEventListener("click", () => {
    state.showAllPages = !state.showAllPages;
    renderReader();
  });

  els.prevPageBtn.addEventListener("click", () => {
    if (state.currentPageIndex > 0) {
      state.currentPageIndex -= 1;
      renderReader();
    }
  });

  els.nextPageBtn.addEventListener("click", () => {
    const total = (state.currentStory?.pages || []).length;
    if (state.currentPageIndex < total - 1) {
      state.currentPageIndex += 1;
      renderReader();
    }
  });

  els.footerPrevStoryBtn.addEventListener("click", () => {
    const idx = state.stories.findIndex((s) => s.story_id === state.currentStory.story_id);
    if (idx > 0) openStory(state.stories[idx - 1].story_id);
  });

  els.footerNextStoryBtn.addEventListener("click", () => {
    const idx = state.stories.findIndex((s) => s.story_id === state.currentStory.story_id);
    if (idx >= 0 && idx < state.stories.length - 1) openStory(state.stories[idx + 1].story_id);
  });

  document.addEventListener("keydown", (e) => {
    if (!state.currentStory || state.readerMode !== "comic" || state.showAllPages) return;
    if (e.key === "ArrowLeft" && state.currentPageIndex > 0) els.prevPageBtn.click();
    if (
      e.key === "ArrowRight" &&
      state.currentPageIndex < (state.currentStory.pages || []).length - 1
    ) {
      els.nextPageBtn.click();
    }
  });

  window.addEventListener("popstate", () => {
    const match = window.location.pathname.match(/^\/read\/([A-Za-z0-9-]+)$/);
    if (match) openStory(match[1], false);
    else showStudio(false);
  });

  init();
})();
