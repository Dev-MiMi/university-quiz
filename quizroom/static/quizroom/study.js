(() => {
  const reader = document.querySelector("[data-current-topic]");
  const key = `quizroom.reading.${reader.dataset.course}.module-1`;
  const currentTopic = reader.dataset.currentTopic;
  const isEntry = reader.hasAttribute("data-study-entry");
  const topicLinks = document.querySelectorAll("[data-study-topic]");
  const topics = new Map(Array.from(topicLinks, (link) => [link.dataset.studyTopic, link.href]));
  const readingTopics = [...topics.keys()].filter((topic) => topic !== "sources");
  if (isEntry) {
    function followTopicHash() {
      const linkedTopic = topics.get(location.hash.slice(1));
      if (linkedTopic) location.replace(linkedTopic);
      return Boolean(linkedTopic);
    }

    if (followTopicHash()) return;
    window.addEventListener("hashchange", followTopicHash);
  }

  const contents = document.querySelector("#guide-contents");
  const meter = document.querySelector("#guide-progress");
  const percent = document.querySelector("#guide-percent");
  const resume = document.querySelector("#resume-reading");
  const wideScreen = window.matchMedia("(min-width: 801px)");

  function readProgress() {
    try {
      const saved = JSON.parse(localStorage.getItem(key));

      // Estimate the old scroll position from the ordered notes. Sources were outside the old meter.
      if (Number.isInteger(saved) && saved > 0 && saved <= 100) {
        const count = Math.max(1, Math.round(saved * readingTopics.length / 100));
        return { visited: new Set(readingTopics.slice(0, count)), last: readingTopics[count - 1] };
      }

      if (Array.isArray(saved?.visited)) {
        const visited = new Set(saved.visited.filter((topic) => topics.has(topic)));
        return { visited, last: visited.has(saved.last) ? saved.last : null };
      }
    } catch {
      // Start with an empty record when storage is unavailable or invalid.
    }

    return { visited: new Set(), last: null };
  }

  function showProgress({ visited, last }) {
    const count = readingTopics.filter((topic) => visited.has(topic)).length;
    const value = Math.round(count * 100 / readingTopics.length);
    meter.value = value;
    percent.textContent = `${value}%`;
    if (resume) {
      resume.hidden = !last || last === currentTopic;
      if (last) resume.href = topics.get(last);
    }
  }

  function recordVisit() {
    const progress = readProgress();
    progress.visited.add(currentTopic);
    if (!isEntry || !progress.last) progress.last = currentTopic;

    try {
      localStorage.setItem(key, JSON.stringify({ visited: [...progress.visited], last: progress.last }));
    } catch {
      // Navigation remains available when progress cannot be saved.
    }

    showProgress(progress);
  }

  contents.open = wideScreen.matches || location.hash === "#guide-contents";
  wideScreen.addEventListener("change", () => { contents.open = wideScreen.matches; });
  document.querySelector("#show-contents").addEventListener("click", () => { contents.open = true; });

  recordVisit();
  document.querySelector("#reader-progress").hidden = false;
  document.querySelector("#progress-note").hidden = false;
  window.addEventListener("pageshow", (event) => {
    if (event.persisted) recordVisit();
  });
  window.addEventListener("storage", (event) => {
    if (event.key === key || event.key === null) showProgress(readProgress());
  });
})();
