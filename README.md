# Python Development Virtual Internship 

This repository contains the completion of all 5 tasks under the Python Development Virtual Internship Program provided by CodeRight Angle.

## 📌 Project Overview & Structure

### Task 1: CLI Task Manager
- **Description:** Command-line task management tool to add, list, and modify tasks.
- **Technologies/Libraries:** `argparse`, `json`, `datetime`, `pathlib`.
- **File:** `task_manager.py`

### Task 2: Personal Finance Tracker
- **Description:** Expense and income tracker with category summaries.
- **Technologies/Libraries:** `csv`, `collections` (`defaultdict`), `datetime`.
- **Files:** `finance_tracker.py`, `transactions.csv`

### Task 3: Price Tracker with Alerts
- **Description:** Web scraper that tracks online book prices, stores historical data in SQLite, and triggers price drop alerts.
- **Technologies/Libraries:** `requests`, `beautifulsoup4`, `sqlite3`, `python-dotenv`, `schedule`.
- **Files:** `price_tracker.py`, `.env.example`, `price_tracker.db`

### Task 4: File Organiser Toolkit
- **Description:** Automated script that categorizes files by extensions, detects duplicates using SHA256 hashing, and logs activities.
- **Technologies/Libraries:** `pathlib`, `shutil`, `hashlib`, `logging`, `argparse`.
- **Files:** `file_organiser.py`, `file_organiser.log`

### Task 5: Modular ETL Pipeline Library
- **Description:** Modular and installable Python ETL pipeline package with custom error handling and unit test cases.
- **Technologies/Libraries:** `setuptools`, `sqlite3`, `pytest`, `logging`.
- **Files:** `pyproject.toml`, `src/my_etl_pipeline/`, `tests/test_pipeline.py`

---

## 🚀 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/kavya24-git/-Python-Development.git](https://github.com/kavya24-git/-Python-Development.git)
   cd -Python-Development
Set up Virtual Environment:
python -m venv venv
# On Windows:
.\venv\Scripts\Activate
# On Mac/Linux:
source venv/bin/activate
Install Dependencies & Package:
pip install -e .
pip install requests beautifulsoup4 python-dotenv schedule pytest
🧪 Running Tests
To run the unit test suite for the ETL pipeline (Task 5):
pytest
📬 Contact & Submission
Author: Devikavya Bonagiri
Internship Host: CodeRight Angle
Task Submission Form: Submit Here

-----

### Step-by-Step Instructions to Update & Push to GitHub:

1. **`README.md` File Create Chesi Save Cheyandi:**
   PowerShell terminal lo:
   ```powershell
   New-Item README.md -ItemType File
