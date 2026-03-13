"""
TalentQueue — Quick Start
Run: python run.py
"""
import subprocess, sys, os

CORE_PACKAGES = [
    ("fastapi",           "fastapi"),
    ("uvicorn",           "uvicorn"),
    ("jinja2",            "jinja2"),
    ("pydantic",          "pydantic"),
    ("pydantic_settings", "pydantic_settings"),
    ("httpx",             "httpx"),
    ("multipart",         "python-multipart"),
    ("aiofiles",          "aiofiles"),
    ("dotenv",            "python-dotenv"),
]

def check_and_install():
    missing_install = []
    for import_name, pip_name in CORE_PACKAGES:
        try:
            __import__(import_name)
        except ImportError:
            missing_install.append(pip_name)

    # pydantic[email] check
    try:
        from pydantic import EmailStr  # noqa
    except Exception:
        missing_install.append("pydantic[email]")

    if missing_install:
        print(f"  Installing: {', '.join(missing_install)}\n")
        subprocess.check_call([sys.executable, "-m", "pip", "install"] + missing_install)
        print("\n  Done! Starting...\n")


def main():
    print("""
╔══════════════════════════════════════════╗
║         TalentQueue is starting…         ║
║  → http://localhost:8000                 ║
║  → http://localhost:8000/login           ║
╠══════════════════════════════════════════╣
║  MASTER:  admin@talentqueue.io           ║
║           TalentQ@2025                   ║
╠══════════════════════════════════════════╣
║  RAZORPAY: hiring@acme.com / demo1234   ║
║  MEESHO:  talent@meesho.com / meesho123 ║
║  GROWW:   hr@groww.in / groww123        ║
╚══════════════════════════════════════════╝
    """)

    check_and_install()

    if not os.path.exists(".env") and os.path.exists(".env.example"):
        import shutil
        shutil.copy(".env.example", ".env")

    subprocess.run([
        sys.executable, "-m", "uvicorn",
        "app.main:app",
        "--reload",
        "--host", "0.0.0.0",
        "--port", "8000",
    ])


if __name__ == "__main__":
    main()
