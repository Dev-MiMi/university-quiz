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

The Django template is in `quizroom/templates/quizroom/`, and styles and frontend behavior are in `quizroom/static/quizroom/`. The question banks and their source references are in `quizroom/question_banks/`.

## Deploy on Render

Push this project to a GitHub repository and connect it in the Render dashboard using **New → Blueprint**. Render reads `render.yaml`, installs the deployment dependencies, collects static assets, and starts Gunicorn. It generates the Django secret key and supplies the service hostname. The free web service can take time to start after being idle.

Open the HTTPS address in Render when the service is live. Quiz history is tied to the browser and site address, so the hosted site starts with its own history.
