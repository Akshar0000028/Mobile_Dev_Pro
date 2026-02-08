from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from graph.workflow import build_graph

app = FastAPI()
graph = build_graph()

# ---- CORS (REQUIRED FOR BROWSER) ----
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class RunRequest(BaseModel):
    input: str

@app.post("/run")
def run_agent(req: RunRequest):
    result = graph.invoke({"input": req.input})

    # Ensure frontend-safe response
    return {
        "output": result.get("output", ""),
        "validation": result.get("validation")
    }
