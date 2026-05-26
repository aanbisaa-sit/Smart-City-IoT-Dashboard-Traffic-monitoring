#!/usr/bin/env python3
"""System health check."""
import httpx, sys

def check_api():
    try: return httpx.get("http://localhost:8000/health", timeout=5).json().get("status") == "healthy"
    except: return False

def main():
    api = check_api()
    print(f"API: {'healthy' if api else 'down'}")
    if not api: sys.exit(1)

if __name__ == "__main__": main()
