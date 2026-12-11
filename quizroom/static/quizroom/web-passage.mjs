// Read the assigned subsection directly from the authors' public MATLAB edition.
const hosts = new Set(["fncbook.com"]);
const htmlTags = new Set("p div span h1 h2 h3 h4 h5 strong b em i sup sub blockquote ul ol li table thead tbody tr td th figure figcaption pre code br hr a img aside details summary dl dt dd".split(" "));
const mathTags = new Set("math mrow mi mn mo mtext mspace mfrac msqrt mroot msup msub msubsup mover munder munderover mtable mtr mtd mstyle mpadded mphantom menclose mmultiscripts mprescripts none semantics".split(" "));
const mathNS = "http://www.w3.org/1998/Math/MathML";
const skip = "script, style, template, svg, button, nav, .hidden, .katex-html, annotation, annotation-xml, .myst-jp-nb-block-spinner, [aria-hidden=true], [data-name=safe-output-error], .myst-jp-nb-block.sticky, .sr-only, .select-none.w-0";
let cachedUrl, cachedArticle;

function copyNode(node, destination, url) {
  if (node.nodeType === Node.TEXT_NODE) {
    destination.append(document.createTextNode(node.data));
    return;
  }
  if (node.nodeType !== Node.ELEMENT_NODE || node.matches(skip)) return;
  const tag = node.localName;
  if (["iframe","video","audio","object","embed","input","form"].includes(tag)) return;
  if (tag === "a" && (node.textContent.trim() === "¶" || node.getAttribute("href")?.startsWith("#") && !node.textContent.trim())) return;
  const math = node.namespaceURI === mathNS;
  const allowed = math ? mathTags.has(tag) : htmlTags.has(tag);
  const el = allowed ? (math ? document.createElementNS(mathNS, tag) : document.createElement(tag)) : destination;
  if (allowed) {
    if (tag === "a" || tag === "img") {
      const attr = tag === "a" ? "href" : "src";
      try {
        const source = new URL(node.getAttribute(attr), url);
        if (source.protocol !== "https:" || (tag === "img" && !hosts.has(source.hostname))) return;
        el.setAttribute(attr, source.href);
      } catch { return; }
      if (tag === "a") { el.target = "_blank"; el.rel = "noopener noreferrer"; }
      else { el.alt = node.getAttribute("alt") || "Textbook figure"; el.loading = "lazy"; }
    }
    for (const attr of (math ? ["display","mathvariant","stretchy","fence","columnalign","rowspan","columnspan","width","height","linethickness"] : ["colspan","rowspan","start"])) {
      if (node.hasAttribute(attr)) el.setAttribute(attr, node.getAttribute(attr));
    }
    if (node.classList.contains("katex-display")) el.className = "display-math";
    if (node.classList.contains("myst-proof-title")) el.className = "passage-caption";
    if (node.classList.contains("myst-code-body")) el.className = "passage-code";
    destination.append(el);
  }
  for (const child of node.childNodes) copyNode(child, el, url);
}

export async function loadPassage(page, signal) {
  const url = new URL(page.url);
  if (!hosts.has(url.hostname) || url.protocol !== "https:") throw new Error("Book address");
  let article = cachedUrl === url.href ? cachedArticle : null;
  if (!article) {
    let html;
    try {
      const response = await fetch(url, {signal: AbortSignal.any([signal, AbortSignal.timeout(9000)]),
        credentials: "omit", referrerPolicy: "no-referrer"});
      if (!response.ok) throw new Error("Source unavailable");
      html = await response.text();
    } catch (error) {
      if (signal.aborted) throw error;
      const response = await fetch(page.fallback, {signal});
      if (!response.ok) throw new Error("Source unavailable");
      html = await response.text();
    }
    article = new DOMParser().parseFromString(html, "text/html").querySelector("article");
    if (!article) throw new Error("Article missing");
    cachedUrl = url.href;
    cachedArticle = article;
  }
  const heading = [...article.querySelectorAll("h1,h2,h3")].find(el => el.id === page.anchor);
  if (!heading) throw new Error("Passage missing");
  const sheet = document.createElement("div");
  sheet.className = "book-sheet web-sheet";
  const body = document.createElement("div");
  body.className = "book-text web-text";
  sheet.append(body);
  const boundaryLevel = Number(heading.tagName[1]) === 1 ? 2 : Number(heading.tagName[1]);
  for (let node = heading; node; node = node.nextElementSibling) {
    if (node !== heading && ((/^H[1-6]$/.test(node.tagName) && Number(node.tagName[1]) <= boundaryLevel) || node.id === "footnotes")) break;
    copyNode(node, body, page.url);
  }
  if (body.textContent.trim().length < 75) throw new Error("Passage incomplete");
  return sheet;
}
