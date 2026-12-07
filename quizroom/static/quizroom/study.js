(() => {
  const key = "quizroom.reading.csc311.module-1";
  const guide = document.querySelector("#module-guide");
  const toolbar = document.querySelector("#reader-progress");
  const meter = document.querySelector("#guide-progress");
  const percent = document.querySelector("#guide-percent");
  const resume = document.querySelector("#resume-reading");
  let furthest = savedProgress();
  let scheduled = false;

  function savedProgress() {
    try {
      const value = Number(localStorage.getItem(key));
      return Number.isInteger(value) && value >= 0 && value <= 100 ? value : 0;
    } catch {
      return 0;
    }
  }

  function showProgress() {
    meter.value = furthest;
    percent.textContent = `${furthest}%`;
  }

  function readingPosition() {
    const { top, bottom } = guide.getBoundingClientRect();
    const distanceRead = toolbar.offsetHeight - top;
    const distanceLeft = bottom - window.innerHeight;
    return { distanceRead, distanceLeft };
  }

  function updateProgress() {
    scheduled = false;
    const { distanceRead, distanceLeft } = readingPosition();
    const reached = distanceLeft <= 1 ? 100 : Math.floor(100 * distanceRead / (distanceRead + distanceLeft));
    if (reached <= furthest) return;

    const saved = savedProgress();
    furthest = Math.max(saved, reached);
    if (furthest > saved) {
      try {
        localStorage.setItem(key, String(furthest));
      } catch {
        // The meter still works during this visit when storage is unavailable.
      }
    }
    showProgress();
  }

  function queueProgressUpdate() {
    if (scheduled) return;
    scheduled = true;
    window.requestAnimationFrame(updateProgress);
  }

  toolbar.hidden = false;
  document.querySelector("#progress-note").hidden = false;
  resume.hidden = furthest === 0;
  showProgress();
  queueProgressUpdate();

  resume.addEventListener("click", () => {
    const { distanceRead, distanceLeft } = readingPosition();
    guide.focus({ preventScroll: true });
    window.scrollBy(0, (distanceRead + distanceLeft) * furthest / 100 - distanceRead);
  });
  window.addEventListener("scroll", queueProgressUpdate, { passive: true });
  window.addEventListener("resize", queueProgressUpdate);
  window.addEventListener("load", queueProgressUpdate);
  window.addEventListener("pagehide", updateProgress);
  guide.addEventListener("toggle", queueProgressUpdate, true);
  window.addEventListener("storage", (event) => {
    if (event.key !== key) return;
    furthest = Math.max(furthest, savedProgress());
    showProgress();
  });
})();
