"""
package_submission.py - Creates W5_SUBMISSION.zip for LMS upload.
Course: Data Visualization (CDB601220), Week 5
CLO Coverage: CLO2 (Competence)
"""

import os
import zipfile

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.exists(os.path.join(CURRENT_DIR, "outputs&Results")):
    OUTPUT_DIR = os.path.join(CURRENT_DIR, "outputs&Results")
else:
    OUTPUT_DIR = CURRENT_DIR

ZIP_PATH = os.path.join(OUTPUT_DIR, "W5_SUBMISSION.zip")

FILES_TO_PACK = [
    # Part A
    ("partA_charts.py", os.path.join(CURRENT_DIR, "partA_charts.py")),
    ("build_partA_pdf.py", os.path.join(CURRENT_DIR, "build_partA_pdf.py")),
    ("partA_diagnosis.pdf", os.path.join(OUTPUT_DIR, "partA_diagnosis.pdf")),
    
    # Part B
    ("partB_decisions.py", os.path.join(CURRENT_DIR, "partB_decisions.py")),
    ("partB_output.txt", os.path.join(OUTPUT_DIR, "partB_output.txt")),
    
    # Part C
    ("partC_maps.py", os.path.join(CURRENT_DIR, "partC_maps.py")),
    ("partC_mapA.png", os.path.join(OUTPUT_DIR, "partC_mapA.png")),
    ("partC_mapB.png", os.path.join(OUTPUT_DIR, "partC_mapB.png")),
    ("partC_comparison.png", os.path.join(OUTPUT_DIR, "partC_comparison.png")),
    ("partC_reader_results.csv", os.path.join(OUTPUT_DIR, "partC_reader_results.csv")),
    
    # Part D
    ("partD_bubble.py", os.path.join(CURRENT_DIR, "partD_bubble.py")),
    ("partD_bubble.png", os.path.join(OUTPUT_DIR, "partD_bubble.png")),
    ("partD_pcp.py", os.path.join(CURRENT_DIR, "partD_pcp.py")),
    ("partD_pcp.png", os.path.join(OUTPUT_DIR, "partD_pcp.png")),
    ("partD_choropleth.py", os.path.join(CURRENT_DIR, "partD_choropleth.py")),
    ("partD_choropleth.png", os.path.join(OUTPUT_DIR, "partD_choropleth.png")),
    
    # Part E
    ("build_partE_pdf.py", os.path.join(CURRENT_DIR, "build_partE_pdf.py")),
    ("partE_justification.pdf", os.path.join(OUTPUT_DIR, "partE_justification.pdf")),
    
    # Part F (Bonus)
    ("partF_map.py", os.path.join(CURRENT_DIR, "partF_map.py")),
    ("partF_map.png", os.path.join(OUTPUT_DIR, "partF_map.png")),
    
    # Scaffolding Toolkits
    ("geolib.py", os.path.join(CURRENT_DIR, "geolib.py")),
    ("vizlib.py", os.path.join(CURRENT_DIR, "vizlib.py")),
]


def create_submission():
    print(f"Creating submission zip: {ZIP_PATH}...")
    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as zf:
        for arcname, filepath in FILES_TO_PACK:
            if os.path.exists(filepath):
                zf.write(filepath, arcname)
                print(f"  + Added: {arcname} ({os.path.getsize(filepath):,} bytes)")
            else:
                print(f"  ! Warning: {filepath} does not exist!")

    print(f"\n[Zip Archive Created Successfully]: {ZIP_PATH} ({os.path.getsize(ZIP_PATH):,} bytes)")


if __name__ == "__main__":
    create_submission()

