from fastapi import FastAPI

app = FastAPI(title="UKEN Web3 Agent")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
