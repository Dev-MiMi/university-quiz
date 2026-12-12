const reader = document.querySelector("#book-reader");
const data = JSON.parse(document.querySelector("#textbook-data").textContent);
const pages = data.pages;
const indexByNumber = new Map(pages.map((page, i) => [page.number, i]));
const pane = document.querySelector("#book-window");
const status = document.querySelector("#book-status");
const contents = document.querySelector("#book-contents");
const resume = document.querySelector("#book-resume");
const zoom = document.querySelector("#book-zoom");
const fileOptions = document.querySelector(".book-source");
const sourceLink = document.querySelector("#open-original");
const fileInput = document.querySelector("#choose-book");
const editionSuffix = reader.dataset.edition ? "." + reader.dataset.edition : "";
const progressKey = `quizroom.reading.${data.course}.textbook-${data.module}${editionSuffix}`;
const deviceBookKey = data.course + editionSuffix;
const deviceLibrary = data.devicePdf ? import(reader.dataset.deviceLibrary) : null;
const isEntry = () => !new URL(location.href).searchParams.has("page");
const library = import(reader.dataset.library).then(module => {
  module.GlobalWorkerOptions.workerSrc = reader.dataset.worker;
  return module;
});

let index = data.index;
let book;
let isSelection = false;
let loadingTask;
let fileUrl;
let renderVersion = 0;
let activeRender;
let sourceVersion = 0;
let paneWidth = 0;

function readProgress() {
  try {
    const saved = JSON.parse(localStorage.getItem(progressKey)) || {};
    return { visited: new Set((saved.visited || []).filter(n => indexByNumber.has(n))), last: saved.last };
  } catch {
    return { visited: new Set() };
  }
}
let progress = readProgress();

function updateProgress() {
  const percent = Math.round(100 * progress.visited.size / pages.length);
  document.querySelector("#pages-read").value = percent;
  document.querySelector("#percent-read").textContent = percent + "%";
  document.querySelector("#book-progress").hidden = false;
  resume.hidden = !isEntry() || !indexByNumber.has(progress.last) || progress.last === pages[index].number;
  if (!resume.hidden) {
    resume.href = "?page=" + progress.last;
    resume.textContent = "Continue at p. " + progress.last;
  }
}

function recordPage() {
  const stored = readProgress();
  for (const number of stored.visited) progress.visited.add(number);
  if (isEntry() && indexByNumber.has(stored.last)) progress.last = stored.last;
  const number = pages[index].number;
  progress.visited.add(number);
  if (!isEntry() || !indexByNumber.has(progress.last)) progress.last = number;
  try {
    localStorage.setItem(progressKey, JSON.stringify({visited: [...progress.visited], last: progress.last}));
  } catch { /* The current tab still tracks the pages it displays. */ }
  updateProgress();
}

function report(message) {
  status.textContent = message;
  status.hidden = !message;
}

function setPageLink(selector, targetIndex) {
  const link = document.querySelector(selector);
  if (pages[targetIndex]) {
    link.href = "?page=" + pages[targetIndex].number;
    link.removeAttribute("aria-disabled");
  } else {
    link.removeAttribute("href");
    link.setAttribute("aria-disabled", "true");
  }
}

function updateLinks() {
  const page = pages[index];
  document.querySelector("#book-section").textContent = page.section;
  document.querySelector("#print-folio").textContent = reader.dataset.pageLabel + " " + page.number;
  document.querySelector("#book-position").textContent =
    `Reading page ${index + 1} of ${pages.length}` + (data.printedPages ? ` · Full PDF page ${page.source}` : "");
  setPageLink("#previous-page", index - 1);
  setPageLink("#next-page", index + 1);
  for (const link of contents.querySelectorAll("[data-book-page]")) {
    if (page.number >= Number(link.dataset.bookPage) && page.number <= Number(link.dataset.last)) {
      link.setAttribute("aria-current", "location");
    } else {
      link.removeAttribute("aria-current");
    }
  }
  const useSelection = (fileUrl || book) ? isSelection : Boolean(data.selection);
  const url = fileUrl || (useSelection ? data.selection : data.original);
  sourceLink.href = url ? url + "#page=" + (useSelection ? index + 1 : page.source) : "#choose-label";
  sourceLink.textContent = url ? "Open PDF" : "Choose textbook PDF";
  updateProgress();
}

function cancelRender() {
  renderVersion++;
  activeRender?.cancel();
}

async function renderPage() {
  cancelRender();
  if (!book) return;
  const version = renderVersion;
  const current = pages[index];
  pane.replaceChildren();
  pane.dataset.page = current.number;
  pane.dispatchEvent(new Event("bookpagechange"));
  pane.setAttribute("aria-busy", "true");
  report("Opening page " + current.number + "…");
  try {
    const page = await book.getPage(isSelection ? index + 1 : current.source);
    if (version !== renderVersion) return;
    const base = page.getViewport({scale: 1});
    const width = reader.querySelector(".book-panel").clientWidth * Number(zoom.value);
    const viewport = page.getViewport({scale: width / base.width});
    const [top, bottom] = isSelection ? [0, 1] : current.clip;
    const height = viewport.height * (bottom - top);
    const density = Math.min(window.devicePixelRatio || 1, 2, Math.sqrt(4000000 / (viewport.width * height)));
    const sheet = document.createElement("div");
    sheet.className = "book-sheet";
    sheet.style.width = viewport.width + "px";
    sheet.style.height = height + "px";
    sheet.style.setProperty("--scale-factor", viewport.scale);
    const canvas = document.createElement("canvas");
    canvas.setAttribute("aria-hidden", "true");
    canvas.width = Math.ceil(viewport.width * density);
    canvas.height = Math.ceil(height * density);
    const text = document.createElement("div");
    text.className = "book-text";
    text.style.top = -top * viewport.height + "px";
    sheet.append(canvas, text);
    const task = page.render({
      canvasContext: canvas.getContext("2d", {alpha: false}), viewport,
      transform: [density, 0, 0, density, 0, -top * viewport.height * density],
    });
    activeRender = task;
    await task.promise;
    if (version !== renderVersion) return;
    activeRender = null;
    pane.replaceChildren(sheet);
    pane.dispatchEvent(new Event("bookpagerendered"));
    pane.scrollLeft = 0;
    pane.setAttribute("aria-busy", "false");
    report("");
    recordPage();
    const { TextLayer } = await library;
    // Text supports selection and screen readers; the canvas preserves figures and equations.
    const content = await page.getTextContent();
    if (version !== renderVersion) return;
    const overlay = new TextLayer({container: text, viewport, textContentSource: content});
    await overlay.render();
    if (version !== renderVersion) return;
    if (current.clip[0] || current.clip[1] < 1) {
      const bounds = sheet.getBoundingClientRect();
      for (const span of text.querySelectorAll("span")) {
        const line = span.getBoundingClientRect();
        if (line.bottom <= bounds.top || line.top >= bounds.bottom) span.remove();
      }
    }
    page.cleanup();
  } catch {
    if (version !== renderVersion) return;
    pane.setAttribute("aria-busy", "false");
    if (!pane.firstChild) {
      report("This page could not be displayed. Open the PDF or choose a copy from your device.");
      fileOptions.open = true;
    }
  }
}

async function loadBook(file, remember = false) {
  const version = ++sourceVersion;
  cancelRender();
  book = null;
  pane.replaceChildren();
  report("Opening the reading…");
  const oldTask = loadingTask;
  loadingTask = null;
  if (oldTask) await oldTask.destroy();
  if (version !== sourceVersion) return;
  if (fileUrl) URL.revokeObjectURL(fileUrl);
  fileUrl = file ? URL.createObjectURL(file) : null;
  try {
    const { getDocument } = await library;
    if (version !== sourceVersion) return;
    const open = url => getDocument({url, isEvalSupported: false, enableXfa: false});
    loadingTask = open(fileUrl || data.selection || data.download);
    let loaded;
    try {
      loaded = await loadingTask.promise;
    } catch (error) {
      if (version !== sourceVersion || file || data.selection === data.download) throw error;
      await loadingTask.destroy();
      if (version !== sourceVersion) return;
      loadingTask = open(data.download);
      loaded = await loadingTask.promise;
    }
    if (version !== sourceVersion) return;
    isSelection = loaded.numPages === pages.length;
    if (file) {
      const { info } = await loaded.getMetadata();
      if (version !== sourceVersion) return;
      const matches = isSelection
        ? info.Title === data.selectionTitle
        : loaded.fingerprints[0] === data.fingerprint;
      if (!matches) throw new Error("edition");
    }
    if (!isSelection && loaded.numPages !== data.fullLength) throw new Error("edition");
    if (remember && deviceLibrary && !isSelection) {
      try {
        const {storeTextbook} = await deviceLibrary;
        await storeTextbook(deviceBookKey, file);
      } catch {
        // The reader can still open the file when browser storage is unavailable.
      }
      if (version !== sourceVersion) return;
    }
    book = loaded;
    fileOptions.open = false;
    document.querySelector("#zoom-control").hidden = false;
    updateLinks();
    await renderPage();
  } catch (error) {
    if (version !== sourceVersion) return;
    if (fileUrl) URL.revokeObjectURL(fileUrl);
    fileUrl = null;
    updateLinks();
    if (data.original && data.original !== data.selection) {
      sourceLink.href = data.original + "#page=" + pages[index].source;
    }
    fileOptions.open = true;
    report(error.message === "edition"
      ? "Choose the source edition or the PDF for this reading."
      : "The reading could not be opened here. Open the PDF or choose a copy from your device.");
  }
}

async function openReading() {
  if (data.selection) {
    await loadBook();
    return;
  }
  fileOptions.open = true;
  report("Choose " + data.devicePdf + " to open the assigned pages.");
  let saved;
  try {
    const {getTextbook} = await deviceLibrary;
    saved = await getTextbook(deviceBookKey);
  } catch {
    // A browser without local storage can still open the file for this visit.
    return;
  }
  if (saved && !sourceVersion) await loadBook(saved);
}

function navigate(next) {
  index = next;
  updateLinks();
  renderPage();
  document.querySelector("#book-heading").scrollIntoView({block: "start"});
}

reader.addEventListener("click", event => {
  const link = event.target.closest('a[href^="?page="]');
  if (!link || event.defaultPrevented || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  const next = indexByNumber.get(Number(new URL(link.href).searchParams.get("page")));
  if (next === undefined) return;
  event.preventDefault();
  history.pushState(null, "", link.href);
  navigate(next);
});
reader.addEventListener("openbookpage", event => {
  const next = indexByNumber.get(event.detail);
  if (next === undefined || (next === index && pane.firstChild)) return;
  history.pushState(null, "", "?page=" + event.detail);
  navigate(next);
});
window.addEventListener("popstate", () => {
  const number = new URL(location.href).searchParams.get("page");
  navigate(number === null ? 0 : (indexByNumber.get(Number(number)) ?? 0));
});
window.addEventListener("storage", event => {
  if (event.key === progressKey || event.key === null) { progress = readProgress(); updateProgress(); }
});
const wide = matchMedia("(min-width: 801px)");
contents.open = wide.matches || location.hash === "#book-contents";
wide.addEventListener("change", () => { contents.open = wide.matches; });
document.querySelector("#show-book-contents").addEventListener("click", () => { contents.open = true; });
zoom.addEventListener("change", renderPage);
document.querySelector("#choose-label").hidden = false;
sourceLink.addEventListener("click", event => {
  if (sourceLink.getAttribute("href") !== "#choose-label") return;
  event.preventDefault();
  fileOptions.open = true;
  fileInput.click();
});
fileInput.addEventListener("change", () => {
  const file = fileInput.files[0];
  fileInput.value = "";
  if (file) loadBook(file, true);
});
new ResizeObserver(entries => {
  const width = Math.round(entries[0].contentRect.width);
  if (paneWidth && paneWidth !== width) renderPage();
  paneWidth = width;
}).observe(reader.querySelector(".book-panel"));
updateLinks();
openReading();
