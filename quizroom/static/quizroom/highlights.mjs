const reader = document.querySelector("#book-reader");
const pane = document.querySelector("#book-window");
const actions = document.querySelector("#selection-actions");
const editor = document.querySelector("#highlight-editor");
const saved = document.querySelector("#saved-highlights");
const form = document.querySelector("#highlight-form");
const error = document.querySelector("#annotation-error");
const note = document.querySelector("#highlight-note");
const prefix = `quizroom.annotations.${reader.dataset.course}.module-${reader.dataset.module}.`;
const colours = new Set(["yellow", "green", "pink", "blue"]);
let items = new Map();
let selection;
let editing;
let jumpTo;

function readSaved() {
  items = new Map();
  try {
    for (let i = 0; i < localStorage.length; i++) {
      const key = localStorage.key(i);
      if (!key?.startsWith(prefix)) continue;
      try {
        const id = key.slice(prefix.length);
        const entry = JSON.parse(localStorage.getItem(key));
        if (entry && colours.has(entry.color) && Number.isInteger(entry.page) &&
              typeof entry.quote === "string" && typeof entry.note === "string" &&
              Array.isArray(entry.rects) && entry.rects.length &&
              entry.rects.every(rect => Array.isArray(rect) && rect.length === 4 && rect.every(Number.isFinite))) {
          items.set(id, {...entry, id});
        }
      } catch { /* Other saved highlights can still be opened. */ }
    }
  } catch { /* The save dialog reports when the browser disallows storage. */ }
  document.querySelector("#highlight-count").textContent = items.size;
}

// Text offsets keep marks attached to words as an online passage reflows on a phone.
function anchoredRange(text, item) {
  if (!Number.isInteger(item.start)) return null;
  const contents = text.textContent;
  let start = item.start;
  if (contents.slice(start, start + item.quote.length) !== item.quote) {
    start = contents.indexOf(item.quote);
    if (start < 0 || contents.indexOf(item.quote, start + 1) >= 0) return null;
  }
  const end = start + item.quote.length;
  const walker = document.createTreeWalker(text, NodeFilter.SHOW_TEXT);
  const range = document.createRange();
  let position = 0;
  for (let node = walker.nextNode(); node; node = walker.nextNode()) {
    const next = position + node.length;
    if (start >= position && start < next) range.setStart(node, start - position);
    if (end > position && end <= next) {
      range.setEnd(node, end - position);
      return range;
    }
    position = next;
  }
  return null;
}

function markRects(item, sheet) {
  const text = sheet.querySelector(".web-text");
  if (!text) return item.rects;
  const range = anchoredRange(text, item);
  return range ? rectangleList(range, sheet) : [];
}

function drawMarks() {
  const sheet = pane.querySelector(".book-sheet");
  if (!sheet) return;
  let layer = sheet.querySelector(".book-marks");
  if (!layer) {
    layer = document.createElement("div");
    layer.className = "book-marks";
    layer.setAttribute("aria-hidden", "true");
    sheet.insertBefore(layer, sheet.querySelector(".book-text"));
  }
  layer.replaceChildren();
  let target;
  for (const item of items.values()) {
    if (item.page !== Number(pane.dataset.page)) continue;
    for (const [x, y, width, height] of markRects(item, sheet)) {
      const mark = document.createElement("i");
      mark.className = "book-mark";
      mark.dataset.color = item.color;
      mark.style.left = x * 100 + "%";
      mark.style.top = y * 100 + "%";
      mark.style.width = width * 100 + "%";
      mark.style.height = height * 100 + "%";
      if (jumpTo === item.id && !target) {
        target = mark;
        mark.dataset.jump = "";
      }
      layer.append(mark);
    }
  }
  if (target) {
    jumpTo = null;
    target.scrollIntoView({block: "center", inline: "nearest"});
  }
}

function rectangleList(range, sheet) {
  const page = sheet.getBoundingClientRect();
  const rects = [];
  for (const rect of range.getClientRects()) {
    const left = Math.max(page.left, rect.left);
    const top = Math.max(page.top, rect.top);
    const width = Math.min(page.right, rect.right) - left;
    const height = Math.min(page.bottom, rect.bottom) - top;
    if (width < 1 || height < 1) continue;
    const box = [left - page.left, top - page.top, width, height];
    const last = rects.at(-1);
    if (last && Math.abs(last[1] - box[1]) < 2 && Math.abs(last[3] - height) < 2 &&
        box[0] >= last[0] - 1 && box[0] <= last[0] + last[2] + 2) {
      last[2] = Math.max(last[2], box[0] + width - last[0]);
    } else {
      rects.push(box);
    }
  }
  return rects.map(([x, y, w, h]) => [x / page.width, y / page.height, w / page.width, h / page.height]);
}

function captureSelection() {
  if (editor.open || saved.open) return;
  const picked = window.getSelection();
  const text = pane.querySelector(".book-text");
  let captured;
  if (picked?.rangeCount && !picked.isCollapsed && text) {
    const range = picked.getRangeAt(0);
    const quote = picked.toString().trim();
    if (quote && text.contains(range.startContainer) && text.contains(range.endContainer)) {
      const rects = rectangleList(range, text.parentElement);
      if (rects.length) {
        captured = {page: Number(pane.dataset.page), quote, rects, color: "yellow", note: ""};
        if (text.classList.contains("web-text")) {
          const before = range.cloneRange();
          before.selectNodeContents(text);
          before.setEnd(range.startContainer, range.startOffset);
          const exact = range.cloneContents().textContent;
          captured.quote = exact.trim();
          captured.start = before.cloneContents().textContent.length + exact.length - exact.trimStart().length;
        }
      }
    }
  }
  selection = captured;
  actions.hidden = !selection;
}

function openEditor(item) {
  editing = item;
  actions.hidden = true;
  document.querySelector("#highlight-title").textContent = item.id ? "Edit highlight" : "Save highlight";
  document.querySelector("#selected-words").textContent = item.quote;
  document.querySelector("#delete-highlight").hidden = !item.id;
  form.querySelector('input[value="' + item.color + '"]').checked = true;
  note.value = item.note;
  error.hidden = true;
  if (saved.open) saved.close();
  editor.showModal();
}

function closeEditor() {
  editor.close();
  selection = null;
  editing = null;
  window.getSelection()?.removeAllRanges();
  actions.hidden = true;
  document.querySelector("#show-highlights").focus({preventScroll: true});
}

function writeChange(remove) {
  const item = {...editing, id: editing.id || crypto.randomUUID(), note: note.value.trim(),
    color: new FormData(form).get("highlight-color")};
  try {
    if (remove) localStorage.removeItem(prefix + item.id);
    else localStorage.setItem(prefix + item.id, JSON.stringify(item));
  } catch {
    error.textContent = "Your browser could not save this change. Your note is still in this box.";
    error.hidden = false;
    return;
  }
  readSaved();
  drawMarks();
  closeEditor();
}

function button(label, action) {
  const result = document.createElement("button");
  result.type = "button";
  result.className = "text-button";
  result.textContent = label;
  result.addEventListener("click", action);
  return result;
}

function showList() {
  const list = document.querySelector("#highlight-list");
  list.replaceChildren();
  for (const item of [...items.values()].sort((a, b) => a.page - b.page || (a.rects[0]?.[1] ?? 0) - (b.rects[0]?.[1] ?? 0))) {
    const li = document.createElement("li");
    const swatch = document.createElement("span");
    swatch.className = "highlight-swatch";
    swatch.dataset.color = item.color;
    const quote = document.createElement("p");
    quote.textContent = item.quote;
    li.append(swatch, `${reader.dataset.pageLabel} ${item.page} · ${item.color}`, quote);
    if (item.note) {
      const comment = document.createElement("p");
      comment.textContent = item.note;
      li.append(comment);
    }
    li.append(button("Go to passage", () => {
      saved.close();
      jumpTo = item.id;
      if (Number(pane.dataset.page) === item.page && pane.querySelector(".book-sheet")) drawMarks();
      else reader.dispatchEvent(new CustomEvent("openbookpage", {detail: item.page}));
    }), button("Edit highlight", () => openEditor(item)));
    list.append(li);
  }
}

readSaved();
document.querySelector("#show-highlights").hidden = false;
document.querySelector("#show-highlights").addEventListener("click", () => { readSaved(); showList(); saved.showModal(); });
document.querySelector("#close-highlights").addEventListener("click", () => saved.close());
document.querySelector("#cancel-highlight").addEventListener("click", closeEditor);
editor.addEventListener("cancel", event => { event.preventDefault(); closeEditor(); });
document.querySelector("#delete-highlight").addEventListener("click", () => writeChange(true));
form.addEventListener("submit", event => { event.preventDefault(); writeChange(false); });
let pending;
document.addEventListener("selectionchange", () => {
  cancelAnimationFrame(pending);
  pending = requestAnimationFrame(captureSelection);
});
// Keep the text selection when a finger or mouse moves onto its action button.
actions.addEventListener("pointerdown", event => event.preventDefault());
document.querySelector("#highlight-selection").addEventListener("click", () => { if (selection) openEditor(selection); });
pane.addEventListener("bookpagechange", () => { actions.hidden = true; selection = null; });
pane.addEventListener("bookpagerendered", drawMarks);
if (reader.dataset.web === "true") {
  new ResizeObserver(drawMarks).observe(pane);
  pane.addEventListener("load", drawMarks, true);
}
pane.addEventListener("click", event => {
  if (!window.getSelection()?.isCollapsed) return;
  const sheet = pane.querySelector(".book-sheet");
  if (!sheet) return;
  const page = sheet.getBoundingClientRect();
  const x = (event.clientX - page.left) / page.width;
  const y = (event.clientY - page.top) / page.height;
  for (const item of items.values()) {
    if (item.page === Number(pane.dataset.page) &&
        item.rects.some(([left, top, w, h]) => x >= left && x <= left + w && y >= top && y <= top + h)) {
      openEditor(item);
      break;
    }
  }
});
window.addEventListener("storage", event => {
  if (event.key && !event.key.startsWith(prefix)) return;
  readSaved(); drawMarks();
  if (saved.open) showList();
});
drawMarks();
