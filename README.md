# RoboSathi AI Backend

Flask backend for the RoboSathi AI Android app. The Gemini API key must be configured as a server environment variable; do not commit a real key.

## Deploy on Railway
1. Connect this GitHub repository to Railway.
2. Add `GEMINI_API_KEY` in Railway Variables.
3. Optionally set `GEMINI_MODEL` (default: `gemini-2.5-flash`).
4. Deploy using the included Procfile.

## Endpoints
- `GET /` service information
- `GET /health` health check
- `POST /chat` JSON body: `{"message":"Hello"}`

The API key is intentionally not included in this repository.
