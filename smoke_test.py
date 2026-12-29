"""Run from the repository root: python smoke_test.py.

Uses a temporary database, synthetic records and local credentials only.
Does not evaluate facial recognition accuracy or use biometric data.
"""
import os
import secrets
import tempfile
from pathlib import Path

def main():
    os.environ["SECRET_KEY"] = secrets.token_hex(32)
    os.environ["ADMIN_PASSWORD"] = secrets.token_hex(16)
    os.environ["ADMIN_USERNAME"] = "test_admin"
    from config import Config
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        Config.DATABASE_PATH = str(root / "test.db")
        Config.DATASET_PATH = str(root / "dataset")
        Config.MODELS_PATH = str(root / "models")
        Config.UPLOADS_PATH = str(root / "uploads")
        from app import app
        from utils.db import add_student, mark_attendance, get_today_attendance_count
        app.config["TESTING"] = True
        client = app.test_client()
        checks = []
        def check(name, condition):
            assert condition, name
            checks.append(name)
            print("PASS:", name)
        check("Unauthenticated dashboard redirects to login", client.get("/").status_code == 302)
        check("Invalid password rejected", client.post("/login", data={"username":"test_admin","password":"invalid"}).status_code == 200)
        check("Valid login redirects", client.post("/login", data={"username":"test_admin","password":os.environ["ADMIN_PASSWORD"]}).status_code == 302)
        check("Authenticated dashboard renders", client.get("/").status_code == 200)
        check("Synthetic student created", add_student("DEMO-001","Synthetic Demo","Test Department","1","","")[0])
        check("Duplicate student ID rejected", not add_student("DEMO-001","Synthetic Demo","Test Department","1","","")[0])
        check("Attendance inserted", mark_attendance("DEMO-001","Synthetic Demo","Test Department",0.0)[0])
        check("Duplicate same-day attendance rejected", not mark_attendance("DEMO-001","Synthetic Demo","Test Department",0.0)[0])
        check("Today attendance count equals 1", get_today_attendance_count() == 1)
        check("Dashboard stats endpoint responds", client.get("/api/stats").status_code == 200)
        check("Logout redirects", client.get("/logout").status_code == 302)
        check("Dashboard protected again", client.get("/").status_code == 302)
        print(f"{len(checks)} functional checks passed. No biometric data or recognition accuracy tested.")

if __name__ == "__main__":
    main()
