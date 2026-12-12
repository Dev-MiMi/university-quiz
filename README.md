# Quizroom

A personal quiz site for university courses. CPE 301 (Low-Level Language) has 100 questions for Chapter 1, Basic Concepts. CSC 311 (Introduction to Information Systems) has 200 questions from two lecture decks. The browser saves completed attempts locally.

## Run the site locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. Pick a course in Overview or Practice. Start a 10-question mixed quiz, practice by topic, or take all the questions for the selected course. CSC 311 also offers a separate quiz for each slide deck. Complete a quiz to review mistakes and retry them or open the attempt again in History.

Choose a course under **Overview**, then open a topic under **Course readings**. CPE 301 has eight syllabus topics, CSC 311 has six modules, and CSC 307 and CSC 315 each have seven topics. Select text to highlight it and add a note. **Highlights → Go to passage** reopens the marked text. The browser saves progress and highlights separately for each reading.

The server builds each CPE 301 and CSC 311 reading from the shared edition and caches the PDF. To use saved selections, set `QUIZROOM_TEXTBOOK_DIR` to their folder before starting Django. The filename pattern is `CPE301-Topic-2-Textbook.pdf` or `CSC311-Topic-2-Textbook.pdf`, with the assigned topic number. On the phone the selections are in `Download/Quizroom`. CSC 315 includes lectures for Topic 1, readings from the third edition of Baase and Van Gelder for Topics 2–6, and a C/C++ practical for Topic 7. The scanned textbook selections include OCR for highlighting. Supplementary sources appear in each reading.

CSC 307 uses Steven C. Chapra’s *Applied Numerical Methods with MATLAB for Engineers and Scientists*, fourth edition. The seven topics follow the course outline, with class notes and lab material linked from the reader. On the hosted site, choose the 714-page PDF from your device the first time you open a CSC 307 topic. The browser saves the PDF on that device and reuses it across all seven topics. When running locally, the server can also use prepared PDFs named `CSC307-Topic-1-Textbook.pdf` through `CSC307-Topic-7-Textbook.pdf` in `QUIZROOM_TEXTBOOK_DIR`.

The Django template is in `quizroom/templates/quizroom/`, and styles and frontend behavior are in `quizroom/static/quizroom/`. The question banks and their source references are in `quizroom/question_banks/`.

Each study topic (CPE 301, CSC 311) and each CSC 307 reading ends with a **Practice exercises** section drawn from the assigned textbook. The exercises and their textbook locations live in `quizroom/practice_exercises.py`; a topic or reading simply has no section when no exercises are defined. CSC 315's readings are scanned handout excerpts with no reproducible exercise bank, so it has no practice-exercise section.

## Deploy on Render

Push this project to a GitHub repository and connect it in the Render dashboard using **New → Blueprint**. Render reads `render.yaml`, installs the deployment dependencies, collects static assets, and starts Gunicorn. It generates the Django secret key and supplies the service hostname. The free web service can take time to start after being idle.

Open the HTTPS address in Render when the service is live. Quiz history is tied to the browser and site address, so the hosted site starts with its own history.
