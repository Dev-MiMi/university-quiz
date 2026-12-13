const screen = document.querySelector("#screen");
const navigation = document.querySelectorAll("[data-section]");
const heroArt = document.querySelector("#hero-art").innerHTML;
const studyGuides = JSON.parse(document.querySelector("#study-guides").textContent);
const banks = JSON.parse(document.querySelector("#question-banks").textContent);
const archivedQuestions = JSON.parse(document.querySelector("#archived-questions").textContent);
const withAnswer = (question) => ({ ...question, correct: question.correct_index });
const topicIcons = ["code", "cpu", "binary", "list", "target", "notebook", "grid"];
const topicTones = ["", "tone-lilac", "tone-peach"];
const courses = banks.map((bank) => {
  const id = bank.course_code.toLowerCase().replaceAll(" ", "");
  const quizPrefix = bank.chapter_number ? `${id}-ch${String(bank.chapter_number).padStart(2, "0")}` : id;
  const questions = bank.questions.map(withAnswer);
  const topics = bank.topics.map((topic, index) => ({
    ...topic,
    icon: topicIcons[index % topicIcons.length],
    tone: topicTones[index % topicTones.length],
    questions: questions.filter((question) => question.topic === topic.id),
  }));
  return {
    ...bank, id, questions, topics,
    title: bank.chapter_title || bank.course_name,
    label: bank.chapter_number ? `${bank.course_code} · Chapter ${bank.chapter_number}` : bank.course_code,
    mixedQuiz: `${quizPrefix}-mixed`,
    fullQuiz: `${quizPrefix}-full`,
    mixedSize: Math.min(10, questions.length),
  };
});
const coursesById = new Map(courses.map((course) => [course.id, course]));
for (const [id, guide] of Object.entries(studyGuides)) {
  if (!coursesById.has(id)) coursesById.set(id, {id, course_code: guide.code, course_name: guide.name});
}
const quizzesById = new Map();
const sampleLabel = "Study Skills · Sample course";
quizzesById.set("mixed", { name: "Mixed practice", label: sampleLabel, questions: sampleQuestions });
for (const topic of sampleTopics) {
  quizzesById.set(topic.id, { name: topic.name, label: sampleLabel, questions: sampleQuestions.filter((question) => question.topic === topic.id) });
}
for (const course of courses) {
  quizzesById.set(course.mixedQuiz, { course, name: "Mixed practice", questions: course.questions, size: course.mixedSize });
  quizzesById.set(course.fullQuiz, { course, name: course.chapter_number ? "Full chapter quiz" : "Full course quiz", questions: course.questions });
  for (const topic of course.topics) {
    quizzesById.set(topic.id, { course, name: topic.name, questions: topic.questions });
  }
  for (const module of course.modules || []) {
    const moduleTopics = new Set(course.topics.filter((topic) => topic.module === module.id).map((topic) => topic.id));
    const questions = course.questions.filter((question) => moduleTopics.has(question.topic));
    quizzesById.set(`${course.id}-${module.id}`, { course, name: module.name, questions });
  }
}
// Saved attempts refer to the question and choice order from that version of the bank.
const questionsById = new Map([
  ...sampleQuestions,
  ...archivedQuestions.map(withAnswer),
  ...courses.flatMap((course) => course.questions),
].map((question) => [question.id, question]));
const historyKey = "quizroom.sample-attempts";

let attempts = loadAttempts();
let session = null;
let activeCourse = courses[0];

function loadAttempts() {
  try {
    const saved = JSON.parse(localStorage.getItem(historyKey) || "[]");
    if (!Array.isArray(saved)) return [];

    return saved.filter((attempt) => (
      typeof attempt?.id === "string" && /^\d+-[0-9a-f]+$/.test(attempt.id)
      && quizzesById.has(attempt.topic)
      && typeof attempt.date === "number" && Number.isFinite(new Date(attempt.date).getTime())
      && typeof attempt.retry === "boolean"
      && Array.isArray(attempt.answers) && attempt.answers.length > 0
      && attempt.answers.every((answer) => {
        const question = questionsById.get(answer?.id);
        return question && (answer.choice === null || (Number.isInteger(answer.choice)
          && answer.choice >= 0 && answer.choice < question.choices.length));
      })
    ));
  } catch {
    return [];
  }
}

function icon(name) {
  return `<i class="icon icon-${name}" aria-hidden="true"></i>`;
}

function escapeHtml(value) {
  const entities = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" };
  return String(value).replace(/[&<>"']/g, (character) => entities[character]);
}

function buttonLink(href, label, symbol, secondary = false) {
  const className = secondary ? "button button-secondary" : "button";
  return `<a class="${className}" href="${href}">${label}${icon(symbol)}</a>`;
}

function backLink(href, label) {
  return `<a class="back-link" href="${href}">${icon("back")}${label}</a>`;
}

function heading(title, description) {
  return `<header class="page-heading"><h1>${title}</h1><p>${description}</p></header>`;
}

function quizName(topic) {
  return escapeHtml(quizzesById.get(topic).name);
}

function quizCourse(topic) {
  const quiz = quizzesById.get(topic);
  return escapeHtml(quiz.course?.label || quiz.label);
}

function score(answers) {
  return answers.filter(({ id, choice }) => questionsById.get(id).correct === choice).length;
}

function percentage(correct, total) {
  return Math.round((correct / total) * 100);
}

function stat(label, value, symbol) {
  return `<article class="stat">
    <span class="stat-icon">${icon(symbol)}</span>
    <div><strong class="stat-value">${value}</strong><span class="stat-label">${label}</span></div>
  </article>`;
}

function topicCards(topics) {
  return `<div class="topics">${topics.map((topic) => {
    return `<a class="topic" href="#quiz/${encodeURIComponent(topic.id)}">
      <span class="topic-icon ${topic.tone}">${icon(topic.icon)}</span>
      <div class="topic-content"><h3>${escapeHtml(topic.name)}</h3><p>${topic.questions.length} questions</p></div>
      <span class="topic-arrow">${icon("arrow")}</span>
    </a>`;
  }).join("")}</div>`;
}

function topicList(course) {
  const groups = course.modules?.map((module) => {
    const quizId = `${course.id}-${module.id}`;
    const count = quizzesById.get(quizId).questions.length;
    return `<section class="topic-group" aria-labelledby="${module.id}-heading">
      <div class="module-heading">
        <h3 id="${module.id}-heading">${escapeHtml(module.name)}</h3>
        ${buttonLink(`#quiz/${quizId}`, `Practice ${count} questions`, "arrow", true)}
      </div>
      ${topicCards(course.topics.filter((topic) => topic.module === module.id))}
    </section>`;
  });
  return `<section aria-labelledby="topics-heading">
    <div class="section-heading"><h2 id="topics-heading">Practice by topic</h2></div>
    ${groups ? groups.join("") : topicCards(course.topics)}
  </section>`;
}

function courseLinks(page) {
  return `<nav class="course-picker" aria-label="Courses">
    ${Array.from(coursesById.values()).filter(course => page !== "practice" || course.questions).map((course) => `<a href="#${page}/${course.id}" ${course === activeCourse ? 'aria-current="page"' : ""}>
      <strong>${escapeHtml(course.course_code)}</strong>
      <span>${escapeHtml(course.course_name)}</span>
    </a>`).join("")}
  </nav>`;
}

function practiceLink() {
  return `#practice/${activeCourse.questions ? activeCourse.id : courses[0].id}`;
}

function studyGuide(course) {
  const guide = studyGuides[course.id];
  if (!guide) return "";

  return `<section class="study-guide-card" aria-labelledby="study-guide-heading">
    <span class="topic-icon tone-lilac" aria-hidden="true">${icon("notebook")}</span>
    <div class="study-guide-copy">
      <h2 id="study-guide-heading">Course readings</h2>
      <p>${escapeHtml(guide.source)}</p>
      ${guide.notes_url ? `<a class="button button-secondary" href="${escapeHtml(guide.notes_url)}">${icon("book")} Study notes</a>` : ""}
    </div>
    <ul class="course-readings">${guide.readings.map(reading => `<li><a href="${escapeHtml(reading.url)}">
      <small>${escapeHtml(reading.label)}${reading.schedule ? " · " + escapeHtml(reading.schedule) : ""}</small>
      <strong>${escapeHtml(reading.title)}</strong>${icon("arrow")}
    </a></li>`).join("")}</ul>
  </section>`;
}

function renderReadingCourse(course, page) {
  screen.innerHTML = `${heading(escapeHtml(course.course_code), escapeHtml(course.course_name))}
    ${courseLinks(page)}${studyGuide(course)}`;
}

function renderOverview() {
  const course = activeCourse;
  if (!course.questions) return renderReadingCourse(course, "course");
  const courseAttempts = attempts.filter((attempt) => quizzesById.get(attempt.topic).course === course);
  const answers = courseAttempts.flatMap((attempt) => attempt.answers).filter(({ choice }) => choice !== null);
  const accuracy = answers.length ? `${percentage(score(answers), answers.length)}%` : "—";

  screen.innerHTML = `
    ${heading("Study dashboard", "Choose a course or start a mixed quiz.")}
    ${courseLinks("course")}
    <section class="hero${course.chapter_title ? "" : " hero-course"}" aria-labelledby="course-heading">
      <div class="hero-content">
        <span class="course-label">${icon("book")}${escapeHtml(course.label)}</span>
        <h2 id="course-heading">${escapeHtml(course.title)}</h2>
        <p>${course.chapter_title ? `${escapeHtml(course.course_name)}<br>` : ""}${course.topics.length} topics · ${course.questions.length} questions</p>
        ${buttonLink(`#quiz/${course.mixedQuiz}`, `Start ${course.mixedSize}-question quiz`, "arrow")}
      </div>
      ${heroArt}
    </section>
    ${studyGuide(course)}
    <section class="stats" aria-label="Your practice progress">
      ${stat("Questions answered", answers.length, "list")}
      ${stat("Accuracy", accuracy, "target")}
      ${stat("Quizzes completed", courseAttempts.length, "chart")}
    </section>
    ${topicList(course)}`;
}

function renderPractice() {
  const course = activeCourse;
  if (!course.questions) return renderReadingCourse(course, "course");
  screen.innerHTML = `
    <div class="page-heading practice-heading">
      <div><h1>Practice</h1><p>${escapeHtml(course.label)} · ${escapeHtml(course.title)}</p></div>
      <div class="actions practice-actions">
        ${buttonLink(`#quiz/${course.mixedQuiz}`, `Start ${course.mixedSize}-question quiz`, "arrow")}
        ${buttonLink(`#quiz/${course.fullQuiz}`, `All ${course.questions.length} questions`, "list", true)}
      </div>
    </div>
    ${courseLinks("practice")}
    ${studyGuide(course)}
    ${topicList(course)}`;
}

function renderHistory() {
  const dateFormat = new Intl.DateTimeFormat(undefined, { dateStyle: "medium", timeStyle: "short" });
  const entries = attempts.map((attempt) => `<li>
    <a class="panel attempt" href="#result/${attempt.id}">
      <div><strong>${quizName(attempt.topic)}${attempt.retry ? " · Retry" : ""}</strong>
        <p>${quizCourse(attempt.topic)} · ${dateFormat.format(attempt.date)}</p></div>
      <div class="attempt-meta"><span class="attempt-score">${score(attempt.answers)} / ${attempt.answers.length}</span>${icon("arrow")}</div>
    </a>
  </li>`);

  screen.innerHTML = `<div class="study-screen">
    ${heading("History", "Review your completed practice sessions.")}
    ${entries.length ? `<ul class="attempts">${entries.join("")}</ul>` : `
      <div class="panel empty-state">
        <p>Your completed quizzes will appear here.</p>
        ${buttonLink(practiceLink(), "Find a quiz", "arrow")}
      </div>`}
  </div>`;
}

function renderQuiz(focusSelector) {
  const index = session.index;
  const question = session.questions[index];
  const answer = session.responses.get(question.id);
  const checked = answer?.checked;
  const total = session.questions.length;
  const lastQuestion = index === total - 1;
  const right = answer?.choice === question.correct;
  const choiceRows = question.choices.map((choice, choiceIndex) => {
    const chosen = answer?.choice === choiceIndex;
    let status = "";
    let className = "choice";
    if (checked && choiceIndex === question.correct) {
      status = "Correct";
      className += " choice-correct";
    } else if (checked && chosen) {
      status = "Your answer";
      className += " choice-missed";
    }

    return `<label class="${className}">
      <input type="radio" name="choice" value="${choiceIndex}" ${chosen ? "checked" : ""}>
      <span class="choice-letter" aria-hidden="true">${String.fromCharCode(65 + choiceIndex)}</span>
      <span>${escapeHtml(choice)}</span>
      ${status ? `<span class="choice-state">${status}</span>` : ""}
    </label>`;
  });

  screen.innerHTML = `<div class="study-screen">
    ${backLink(practiceLink(), "Practice topics")}
    <p class="quiz-course">${quizCourse(session.topic)}</p>
    <h1 class="quiz-title">${quizName(session.topic)}</h1>
    <div class="question-count">
      <span>Question ${index + 1} of ${total}</span>
      <span id="answer-progress">${session.responses.size} answered</span>
    </div>
    <progress class="progress" aria-label="Questions answered" value="${session.responses.size}" max="${total}"></progress>
    <form class="panel" id="question-form">
      <h2 class="question-title" id="question-title" tabindex="-1">${escapeHtml(question.prompt)}</h2>
      <fieldset class="choices" aria-labelledby="question-title" ${checked ? "disabled" : ""}>
        ${choiceRows.join("")}
      </fieldset>
      ${checked ? `<div class="feedback" id="answer-feedback" tabindex="-1">
        <span class="feedback-icon">${icon(right ? "check" : "missed")}</span>
        <div><strong>${right ? "Correct" : "Incorrect"}</strong><p class="explanation">${escapeHtml(question.explanation)}</p></div>
      </div>` : ""}
      ${checked ? "" : `<div class="check-action">
        <button class="button" type="submit" id="check-answer" ${answer ? "" : "disabled"}>Check answer${icon("check")}</button>
      </div>`}
    </form>
    <div class="quiz-actions">
      <button class="button button-secondary" type="button" id="previous-question" ${index === 0 ? "disabled" : ""}>${icon("back")}Previous</button>
      <button class="button ${lastQuestion || checked ? "" : "button-secondary"}" type="button" id="next-question">${lastQuestion ? "See results" : "Next"}${icon("arrow")}</button>
    </div>
    ${lastQuestion ? `<div class="finish-note">
      <p id="unanswered-summary" role="status"></p>
      <button class="text-button" type="button" id="first-unanswered" hidden>Go to first unanswered question</button>
    </div>` : ""}
  </div>`;

  const form = document.querySelector("#question-form");
  const progress = document.querySelector(".progress");
  const answerProgress = document.querySelector("#answer-progress");
  const unansweredSummary = document.querySelector("#unanswered-summary");
  const firstUnanswered = document.querySelector("#first-unanswered");
  function showUnanswered() {
    const remaining = total - session.responses.size;
    unansweredSummary.textContent = remaining ? `${remaining} unanswered. Each is worth zero points.` : "";
    firstUnanswered.hidden = !session.questions.slice(0, index).some(({ id }) => !session.responses.has(id));
  }

  document.querySelector("#previous-question").addEventListener("click", () => goToQuestion(index - 1));
  document.querySelector("#next-question").addEventListener("click", lastQuestion ? finishQuiz : () => goToQuestion(index + 1));
  if (lastQuestion) {
    firstUnanswered.addEventListener("click", () => {
      goToQuestion(session.questions.findIndex(({ id }) => !session.responses.has(id)));
    });
    showUnanswered();
  }
  if (!checked) {
    const checkButton = document.querySelector("#check-answer");
    form.addEventListener("change", (event) => {
      session.responses.set(question.id, { choice: Number(event.target.value), checked: false });
      checkButton.disabled = false;
      progress.value = session.responses.size;
      answerProgress.textContent = `${session.responses.size} answered`;
      if (lastQuestion) showUnanswered();
    });
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const response = session.responses.get(question.id);
      if (!response) return;
      response.checked = true;
      renderQuiz("#answer-feedback");
    });
  }

  if (focusSelector) document.querySelector(focusSelector).focus();
}

function goToQuestion(index) {
  session.index = index;
  renderQuiz("#question-title");
  window.scrollTo(0, 0);
}

function finishQuiz() {
  if (!session) return;

  const date = Date.now();
  const id = `${date}-${crypto.randomUUID().replaceAll("-", "")}`;
  const answers = session.questions.map(({ id }) => ({ id, choice: session.responses.get(id)?.choice ?? null }));
  const attempt = { id, date, topic: session.topic, retry: session.retry, answers };
  attempts = [attempt, ...attempts];
  try {
    localStorage.setItem(historyKey, JSON.stringify(attempts));
  } catch {
    // The results stay available for this visit if browser storage is unavailable.
  }
  session = null;
  window.location.hash = `result/${id}`;
}

function missedAnswers(attempt) {
  return attempt.answers.filter(({ id, choice }) => questionsById.get(id).correct !== choice);
}

function renderResult(attempt) {
  const total = attempt.answers.length;
  const correct = score(attempt.answers);
  const mistakes = missedAnswers(attempt);
  const skipped = mistakes.filter(({ choice }) => choice === null).length;
  const reviewCards = mistakes.map(({ id, choice }) => {
    const question = questionsById.get(id);
    return `<article class="panel">
      <h3>${escapeHtml(question.prompt)}</h3>
      <p><strong>Your answer:</strong> ${choice === null ? "Unanswered" : escapeHtml(question.choices[choice])}</p>
      <p><strong>Correct answer:</strong> ${escapeHtml(question.choices[question.correct])}</p>
      <p class="explanation">${escapeHtml(question.explanation)}</p>
    </article>`;
  });

  screen.innerHTML = `<div class="study-screen">
    ${backLink("#history", "Quiz history")}
    <h1 class="result-title">Quiz results</h1>
    <p class="page-copy">${quizCourse(attempt.topic)} · ${quizName(attempt.topic)}${attempt.retry ? " · Retry" : ""}</p>
    <section class="panel result-summary" aria-label="Your score">
      <div class="score">${percentage(correct, total)}%</div>
      <div><h2>${correct} of ${total} correct</h2>
        <p>${mistakes.length ? `${mistakes.length - skipped} incorrect · ${skipped} unanswered` : "You answered every question correctly."}</p></div>
    </section>
    ${mistakes.length ? `<section aria-labelledby="review-heading">
      <div class="section-heading"><h2 id="review-heading">Review missed questions</h2></div>
      <div class="review">${reviewCards.join("")}</div>
    </section>` : ""}
    <div class="actions">
      ${mistakes.length ? buttonLink(`#retry/${attempt.id}`, "Retry missed questions", "retry") : ""}
      ${buttonLink(practiceLink(), "Back to practice", "arrow", mistakes.length > 0)}
    </div>
  </div>`;
}

function startQuiz(route, topic, questions, retry = false) {
  if (session?.route !== route) {
    session = { route, topic, questions, retry, index: 0, responses: new Map() };
  }
  renderQuiz();
}

function questionsForQuiz(quiz) {
  if (!quiz.size) return quiz.questions;

  const shuffled = [...quiz.questions];
  for (let index = shuffled.length - 1; index > 0; index -= 1) {
    const other = Math.floor(Math.random() * (index + 1));
    [shuffled[index], shuffled[other]] = [shuffled[other], shuffled[index]];
  }
  return shuffled.slice(0, quiz.size);
}

function routeToScreen(focusScreen) {
  const route = window.location.hash.slice(1);
  const [page, id] = route.split("/");
  const attempt = attempts.find((entry) => entry.id === id);
  const quiz = quizzesById.get(id);
  if (page === "course" || page === "practice") {
    activeCourse = coursesById.get(id) || activeCourse;
  } else if (page === "quiz" && quiz?.course) {
    activeCourse = quiz.course;
  } else if ((page === "retry" || page === "result") && attempt) {
    activeCourse = quizzesById.get(attempt.topic).course || activeCourse;
  }
  let section = "overview";

  if (page === "quiz" && quiz) {
    section = "practice";
    startQuiz(route, id, session?.route === route ? session.questions : questionsForQuiz(quiz));
  } else if (page === "retry" && attempt && missedAnswers(attempt).length) {
    section = "practice";
    startQuiz(route, attempt.topic, missedAnswers(attempt).map(({ id }) => questionsById.get(id)), true);
  } else if (page === "result" && attempt) {
    section = "history";
    renderResult(attempt);
  } else if (page === "history" || page === "result") {
    section = "history";
    renderHistory();
  } else if (page === "practice" || page === "quiz" || page === "retry") {
    section = "practice";
    renderPractice();
  } else {
    renderOverview();
  }

  for (const link of navigation) {
    if (link.dataset.section === "practice") link.href = practiceLink();
    if (link.dataset.section === "overview") link.href = `#course/${activeCourse.id}`;
    if (link.dataset.section === section) {
      link.setAttribute("aria-current", "page");
    } else {
      link.removeAttribute("aria-current");
    }
  }

  document.title = `${screen.querySelector("h1").textContent} | Quizroom`;
  if (focusScreen) {
    screen.focus({ preventScroll: true });
    window.scrollTo(0, 0);
  }
}

document.querySelector(".skip-link").addEventListener("click", (event) => {
  event.preventDefault();
  screen.focus();
});
window.addEventListener("hashchange", () => routeToScreen(true));
routeToScreen(false);
