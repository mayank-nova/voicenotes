# voicenotes

An early prototype that turns a lecture transcript into study notes with Gemini. It is a small API with no
app on top, kept for reference. For my current lecture notes app, see [EzNotes](https://eznotes.duckdns.org).

## What it returns

- What the professor asked you to do
- Hints about the exam
- Structured lecture notes

## Run

```bash
cd backend
pip install -r requirements.txt
```

Set `GEMINI_API_KEY` in your environment, then:

```bash
uvicorn main:app --reload
```

Send a transcript to `POST /api/process`:

```json
{ "text": "Today we covered..." }
```

The reply has one field, `notes`.
