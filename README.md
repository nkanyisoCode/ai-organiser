# AI Organiser

AI Organiser turns messy notes into a short summary and a list of action items, keeps every task in one place, and builds a realistic plan for your day.

- **Make sense of notes:** paste meeting notes, a voice-note transcript or a group chat. Gemini returns a summary and action items with an owner, due date, priority and time estimate.
- **Keep organised:** all tasks are saved in one list. Filter by what's due soon, high priority or done, and tick tasks off.
- **Plan my day:** tell the app how many hours and how much energy you have. It builds a timed schedule that fits, explains why each task was chosen, warns you about urgent tasks that won't fit, and shows who you need to check in with.

## 1. How to run it

**Live link:** TODO: add your Streamlit Community Cloud link here

### Run it locally

You need Python 3.11 or newer and a free [Gemini API key](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/nkanyisoCode/ai-organiser.git
cd ai-organiser
python -m venv .venv
```

Activate the virtual environment:

```bash
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # macOS / Linux
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create a file called `.streamlit/secrets.toml` and put your key in it:

```toml
GEMINI_API_KEY = "your-key-here"
# Optional: choose a different model
# GEMINI_MODEL = "gemini-helium"
```

Start the app:

```bash
streamlit run app.py
```

Run the tests:

```bash
python -m pytest
```

### Deploy to Streamlit Community Cloud

1. Push this repository to GitHub.
2. On [share.streamlit.io](https://share.streamlit.io), create a new app and choose `app.py` as the main file.
3. Under **Advanced settings**, paste the contents of `.streamlit/secrets.toml` into the **Secrets** box.

### Project structure

| File | Purpose |
| --- | --- |
| `app.py` | The Streamlit pages and buttons |
| `ai.py` | Sends notes to Gemini and checks the answer |
| `db.py` | Saves and loads notes and tasks in SQLite |
| `planner.py` | The "Plan my day" logic |
| `samples/` | Three sets of test notes |
| `tests/test_planner.py` | Tests for the planner |

## 2. Decisions I made and why

- **Streamlit** because I could build the whole web app in Python and host it for free.
- **SQLite** because it comes with Python, needs no server and keeps tasks after the app closes.
- **Gemini 3.5 Flash-Lite** because reading notes is a simple extraction job, and its free daily limit is much higher than the larger Gemini models.
- **Structured output** because giving Gemini a schema makes it return predictable JSON. `ai.py` still checks every field, so a bad date or missing priority can't break the app.
- **A two-week calendar in the prompt** so Gemini can look up dates like "Friday" instead of working them out itself. The prompt also tells it never to invent an owner or a due date.
- **Plain Python rules for the planner** because they are instant, free, predictable and easy to test. Each task gets points for priority (10 to 30) and urgency (0 to 50). The planner fills the available time from the highest score down, and skips a task that is too long so a shorter one can use the gap.
- **A time budget and energy level** because a list of top tasks doesn't help if it takes ten hours. On a low-energy day, quick tasks get a boost to build momentum.
- **Caching answers** so analysing the same notes twice doesn't use another API request.
- **Relative dates in the samples** ("tomorrow", "in 3 days") so they stay useful whenever someone tries them.

## 3. How I used AI to build it

- **Cursor (Grok 4.7)** wrote the code, the tests, the sample notes and the first draft of this README from the project brief. It also looked up the current Gemini API and ran the tests.
- **Gemini** is the AI inside the app. It summarises notes and extracts action items.
- TODO: add what you did yourself, for example testing with your own notes, changing the planner or deploying the app.

## 4. One place the AI got it wrong and what I did

TODO: replace this with a real mistake you saw. Describe what the AI did, how you noticed and what you changed.

## 5. What I'd improve with more time

- Add user accounts and a hosted database, so each person has private tasks that survive a restart on Streamlit Cloud.
- Let users review and edit action items before they are saved.
- Accept real audio for voice notes.
- Export the day plan to Google Calendar.
- Spot duplicate tasks across different notes.
- Learn how long tasks really take from the user's history.
