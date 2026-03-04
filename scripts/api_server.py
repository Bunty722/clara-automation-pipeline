from fastapi import FastAPI
import subprocess

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Clara Automation Pipeline API running"}

@app.post("/process-demo")
def process_demo(data: dict):

    account_id = data.get("account_id")

    print(f"Processing demo for account: {account_id}")

    # Run extraction
    subprocess.run(["python", "extract_account_memo.py"])

    # Generate agent spec
    subprocess.run(["python", "generate_agent_spec.py"])

    return {
        "status": "success",
        "account_id": account_id
    }


if __name__ == "__main__":

    import uvicorn

    print("Starting Clara Automation Pipeline API...")

    uvicorn.run(
        "api_server:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )