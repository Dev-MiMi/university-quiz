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

CSC 305 Topic 3 (Record storage, file organization and indexes) uses Elmasri and Navathe’s *Fundamentals of Database Systems*, seventh edition, Chapters 16–17, shipped as a pre-extracted packet `CSC305-Topic-3-Textbook.pdf`; that book matches the whole lecture scope (record storage, blocking, file organizations and indexes), which the Rob and Coronel edition does not. Topic 6 (QBE and fourth-generation environments) also uses Elmasri and Navathe, Appendix C and Chapter 10 (§10.1–10.2), shipped as `CSC305-Topic-6-Textbook.pdf`, because Rob and Coronel has no QBE section. The other CSC 305 topics still use Rob and Coronel’s *Database Systems*, eighth edition.

CSC 307 uses Steven C. Chapra’s *Applied Numerical Methods with MATLAB for Engineers and Scientists*, fourth edition. The seven topics follow the course outline, with class notes and lab material linked from the reader. Topic 1 is a different book: its packet is all of Chapter 2, *Computer Arithmetic and Computational Errors*, pp. 17–36, from David Kahaner, Cleve Moler and Stephen Nash's *Numerical Methods and Software* (Prentice Hall, 1989), in a single continuous reading. CSC 317 uses Peter Linz’s *An Introduction to Formal Languages and Automata*, sixth edition. Both courses ship each topic as a pre-extracted packet under `quizroom/static/quizroom/readings/` (`CSC307-Topic-N-Textbook.pdf`, `CSC317-Topic-N-Textbook.pdf`), so the reader opens the assigned pages on any device.

The Django template is in `quizroom/templates/quizroom/`, and styles and frontend behavior are in `quizroom/static/quizroom/`. The question banks and their source references are in `quizroom/question_banks/`.

## Deploy on Render

Push this project to a GitHub repository and connect it in the Render dashboard using **New → Blueprint**. Render reads `render.yaml`, installs the deployment dependencies, collects static assets, and starts Gunicorn. It generates the Django secret key and supplies the service hostname. The free web service can take time to start after being idle.

Open the HTTPS address in Render when the service is live. Quiz history is tied to the browser and site address, so the hosted site starts with its own history.
