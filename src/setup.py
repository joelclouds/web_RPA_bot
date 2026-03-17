#!/usr/bin/env python3
"""
Setup: venv, deps, browser, launch test.
Usage: python3 src/setup.py
"""
import os, sys, subprocess, venv
from pathlib import Path

ROOT = Path(__file__).parent.parent
VENV_DIR = ROOT / ".venv"
REQS = ROOT / "requirements.txt"
PIP = VENV_DIR / "bin" / "pip"
PYTHON = VENV_DIR / "bin" / "python"
PLAYWRIGHT = VENV_DIR / "bin" / "playwright"

def run(cmd, desc):
    print(f"⚙️ {desc}...")
    ret = subprocess.run(cmd, shell=True, cwd=ROOT)
    if ret.returncode != 0:
        print(f"❌ Failed: {desc}")
        sys.exit(1)
    print(f"✅ {desc}")

def test_browser():
    print("⚙️ Testing browser launch...")
    script = """
from playwright.sync_api import sync_playwright
try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://www.pythonanywhere.com/login/", timeout=30000)
        assert "login" in page.url.lower()
        browser.close()
    print("OK")
except Exception as e:
    print(f"FAIL: {e}")
    exit(1)
"""
    ret = subprocess.run([str(PYTHON), "-c", script], cwd=ROOT, capture_output=True, text=True)
    if ret.returncode == 0 and "OK" in ret.stdout:
        print("✅ Browser test passed")
    else:
        print(f"❌ Browser test failed: {ret.stdout} {ret.stderr}")
        sys.exit(1)

def main():
    print("🚀 Setup started...\n")
    
    if not VENV_DIR.exists():
        run(f"python3 -m venv {VENV_DIR}", "Creating venv")
    else:
        print("✅ Venv exists")
    
    run(f"{PIP} install --upgrade pip", "Upgrading pip")
    run(f"{PIP} install -r {REQS}", "Installing deps")
    run(f"{PLAYWRIGHT} install chromium", "Installing Chromium")
    
    test_browser()
    
    print("\n🎉 Ready. Run: ./main.py")

if __name__ == "__main__":
    main()
