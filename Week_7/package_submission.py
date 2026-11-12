"""
Packaging script for Week 7 submission.
Packages all deliverables into outputs&Results/W7_SUBMISSION.zip according to TASKS.md specifications.
"""
import os
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "outputs&Results")
os.makedirs(OUT_DIR, exist_ok=True)
ZIP_PATH = os.path.join(OUT_DIR, "W7_SUBMISSION.zip")

FILES_TO_PACK = [
    "README.md",
    "requirements.txt",
    "selfcheck.py",
    "vizlib.py",
    "tslib.py",
    "geolib.py",
    "dashlib.py",
    "partA_process.py",
    "partA_audit.txt",
    "partA_decisions.md",
    "partB_charts.py",
    "partB_1.png",
    "partB_2.png",
    "partB_3.png",
    "partB_4.png",
    "partC_interactive.py",
    "partC_default.png",
    "partC_interactive.html",
    "partC_contract.md",
    "partD_screen.py",
    "partD_screen.png",
    "partE_note.md",
    "partF_audit.py",
    "partF_cvd_deutan.png",
    "partF_cvd_protan.png",
    "partF_cvd_tritan.png",
    "partF_readers_report.md",
    "task1.ipynb",
    "task2.ipynb",
    "task3.ipynb",
    "task4.ipynb",
    "task5.ipynb",
]

CLEAN_FILES = [
    "district_transit_clean.csv",
    "routes_clean.csv",
    "ridership_daily_clean.csv",
    "fare_revenue_clean.csv",
]

def package():
    print(f"Creating submission package at: {ZIP_PATH} ...")
    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as zf:
        # Pack root files
        for f in FILES_TO_PACK:
            fpath = os.path.join(HERE, f)
            if os.path.exists(fpath):
                zf.write(fpath, arcname=f)
                print(f"  [+] Added: {f}")
            else:
                print(f"  [!] Missing file: {f}")

        # Pack clean/ folder
        for cf in CLEAN_FILES:
            cfpath = os.path.join(HERE, "clean", cf)
            if os.path.exists(cfpath):
                zf.write(cfpath, arcname=os.path.join("clean", cf))
                print(f"  [+] Added: clean/{cf}")
            else:
                print(f"  [!] Missing clean file: clean/{cf}")

    size_mb = os.path.getsize(ZIP_PATH) / (1024 * 1024)
    print("=" * 80)
    print(f"Submission archive created successfully: {ZIP_PATH} ({size_mb:.2f} MB)")
    print("=" * 80)

if __name__ == "__main__":
    package()

