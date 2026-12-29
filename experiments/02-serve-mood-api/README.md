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

## Load test

Terminal 1, start the API without `--reload`:

```bash
cd experiments/02-serve-mood-api
uvicorn main:app
```

Terminal 2, with the same venv active:

```bash
cd experiments/02-serve-mood-api
python load_test.py
```

Why it works this way:

- **The client keeps the time.** `latency_ms` from the API starts only when a worker thread picks up the request. A caller also waits before that.
- **1, 5, 20 and 80 at once.** 1 is the baseline. 5 and 20 show requests competing for the same model. FastAPI runs this endpoint on 40 threads by default, so at 80 some requests wait in line where `latency_ms` cannot see them.
- **p50 and p95, not the average.** p50 is a typical request. p95 is a slow one. An average hides the slow ones.
- **200 requests per level.** That leaves about 10 requests above p95, so one odd request does not decide it.
- **No `--reload`.** It is for editing code. The test should run the API the way it would be served.

## Next steps for scale

- Send a list of texts in one request (batching) and compare speed.
- Add a cache for repeated texts.

## Notes

- Machine:
- Latency for one request:
- Latency under load (paste the table here):
- What I learned:
