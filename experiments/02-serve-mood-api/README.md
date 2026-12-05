# 02: Serve the mood model as an API

This is a first step into model serving.
The model loads one time at startup. Each request reports its latency.

## Run

```bash
cd experiments/02-serve-mood-api
uvicorn main:app --reload
```

## Test

```bash
curl -X POST localhost:8000/mood \
  -H "Content-Type: application/json" \
  -d '{"text": "I am so excited for the weekend"}'
```

## Next steps for scale

- Load test it (for example with `hey` or `locust`) and record latency.
- Send a list of texts in one request (batching) and compare speed.
- Add a cache for repeated texts.

## Notes

- Latency for one request:
- Latency under load:
