# Interactive Study Tool — MVP (Repository)

This repository contains a minimal MVP for the assignment: an interactive study tool with:
- Backend (Flask) providing endpoints to ingest text, answer questions, generate dialogues, and summarize videos.
- Frontend (Next.js) simple UI to paste chapter text, ingest it, and ask questions interactively.

IMPORTANT: This environment does **not** host a live demo. You must run locally or deploy to services (instructions below).

## Files
- backend/ : Flask app (app.py) and requirements.txt
- frontend/ : Next.js frontend scaffold (pages/index.js, package.json)
- README.md : This file

## Local setup (quick start)

### Backend
1. Navigate to `backend/`
2. Create a virtual environment and install requirements:
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```
3. Set environment variable for OpenAI (optional, to get real LLM responses):
   ```bash
   export OPENAI_API_KEY=sk-...
   ```
4. Run the backend:
   ```bash
   python app.py
   ```
   Backend runs on http://0.0.0.0:8080 by default.

### Frontend
1. Navigate to `frontend/`
2. Install dependencies:
   ```bash
   npm install
   ```
3. Create `.env.local` with:
   ```bash
   NEXT_PUBLIC_BACKEND_URL=http://localhost:8080
   ```
4. Run the frontend:
   ```bash
   npm run dev
   ```
   Frontend runs at http://localhost:3000

## How the MVP maps to the assignment
- **Interactive Q&A**: Frontend sends chapter text and queries to `/api/qa`, which constructs a prompt and queries the LLM (or returns a mock response if no API key).
- **Audio Two-Person Dialogue**: `/api/audio-dialogue` creates a short Teacher/Student dialogue (returns text). You can extend it to generate audio via TTS services.
- **Video Summaries**: `/api/video-summary` accepts a transcript and returns a concise summary using the LLM.
- **Notes**: For production you'd add:
   - PDF parsing and chunking (pdfminer / PyMuPDF)
   - Vector DB (Pinecone / Milvus / Weaviate) for retrieval
   - Robust streaming, error handling, and authentication
   - Frontend polished UI, audio recording, and deployment CI/CD

## Deployment suggestions (to get the required demo link)
- **Frontend**: Deploy to Vercel (recommended for Next.js). Point NEXT_PUBLIC_BACKEND_URL to your backend URL.
- **Backend**: Deploy to Render / Railway / Fly / Heroku. Ensure CORS allows the frontend origin and set OPENAI_API_KEY in the service's env.
- After deploying both, you'll have a public demo URL (provide this in your application).

## Notes / Next steps I can help with (pick any)
1. I can fill in PDF parsing + embedding + retrieval code (vector DB examples).
2. I can add real TTS generation (ElevenLabs/gTTS) and audio file endpoints.
3. I can implement YouTube transcript fetching & summarization code.
4. I can prepare a step-by-step guide to deploy to Render + Vercel and create the demo URL for you.

Good luck — if you want I can now:
- Produce the Git repo archive and a zip for upload (I have created it here).
- OR implement more features (PDF upload, TTS, transcript fetch) in this repo now.
