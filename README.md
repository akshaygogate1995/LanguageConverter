
# Language Translate (Docker)

A minimal Flask API that translates text to a target language using OpenAI, packaged for Docker (no Compose).

## Prerequisites
- Docker 20+
- An OpenAI API key

## Build the image
```bash
docker build -t translate-service .
```

## Run the container
```bash
docker run -d -p 5000:5000           -e OPENAI_API_KEY="your_openai_api_key_here"           --name translate-service translate-service
```

## Test the API
```bash
curl -X POST http://localhost:5000/translate           -H "Content-Type: application/json"           -d '{"text":"Hello, how are you?", "target_language":"Spanish"}'
```

Expected response:
```json
{"translated_text": "Hola, ¿cómo estás?"}
```

## Health check
```bash
curl http://localhost:5000/health
```

## Stop & remove
```bash
docker stop translate-service && docker rm translate-service
```
