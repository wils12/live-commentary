# Live Commentary AI

An AI-powered service that takes live sports, esports, news, or meeting transcripts and generates dynamic, styled audio commentary.

## Architecture

This project is built using:
- **Backend**: Python 3.12, FastAPI, Uvicorn
- **AI Models**: Hugging Face Transformers (`Qwen/Qwen2-1.5B` default, with fallback to `facebook/opt-125m`)
- **Audio Generation**: Coqui TTS
- **Caching**: Redis (to prevent regenerating identical transcripts)
- **Monitoring**: Prometheus
- **Frontend**: React (Vite) served via FastAPI

## Requirements
- Docker and Docker Compose
- (Optional) Hugging Face Token (if you wish to use gated models)

## Setup & Running Locally

1. **Clone the repository**:
   ```bash
   git clone https://github.com/wils12/live-commentary.git
   cd live-commentary
   ```

2. **Configure your environment**:
   Create a `.env` file in the root directory (you can copy `.env.example` if it exists) and fill it in:
   ```env
   # Set to 'public' to disable API key requirement
   PRIVACY_MODE=private 
   API_KEY=your_secret_api_key
   
   # Provide your Hugging Face token if using gated models
   HF_TOKEN=your_hf_token_here
   ```

3. **Run with Docker Compose**:
   ```bash
   docker-compose up --build -d
   ```
   This will start the FastAPI backend on port `8002` and the Redis cache on port `6379`. The React frontend is automatically built and served by the FastAPI application.

4. **Access the application**:
   - Web Interface: `http://localhost:8002`
   - API Docs: `http://localhost:8002/docs`
   - Metrics: `http://localhost:8002/metrics`

## API Usage

### Generate Commentary & Audio
**Endpoint**: `POST /comment?source=<style>`
**Query Parameter**: `source` (Optional) - Can be `esports`, `sports`, `news`, or `meeting`. Defaults to `esports`.

```bash
curl -X POST "http://localhost:8002/comment?source=esports" \
     -H "Content-Type: application/json" \
     -H "x-api-key: your_secret_api_key" \
     -d '{"text": "What an incredible play by the blue team to secure the objective!"}'
```

**Response**:
```json
{
  "commentary": "Esports play-by-play context: What an incredible play by the blue team to secure the objective! ... (AI generated text)",
  "audio_url": "http://localhost:8002/static/audio_abcd1234.mp3"
}
```

## Security Modes
By default, `PRIVACY_MODE` is set to `private`. Any requests to the API *must* include the `x-api-key` header matching the `API_KEY` in your `.env` file. 
If you set `PRIVACY_MODE=public`, the API will bypass the key check, allowing anyone to generate commentary.
