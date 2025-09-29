# main.py
import uvicorn

if __name__ == "__main__":
    # Direct execution (Linux, macOS, Windows)
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=False)
else:
    # When imported (Windows multiprocess fork-safety)
    # This prevents duplicate execution of server logic.
    print("main.py imported (not running uvicorn directly)")
