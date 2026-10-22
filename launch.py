import uvicorn


if __name__ == "__main__":
    print("Sightline AI: http://127.0.0.1:8770")
    uvicorn.run("app.main:app", host="127.0.0.1", port=8770)
