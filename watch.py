import os
import sys
import time
import subprocess
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] watcher: %(message)s"
)
logger = logging.getLogger("directory_watcher")

WATCH_DIR = os.path.join("data", "resumes")

def get_resume_files():
    files_list = []
    if os.path.exists(WATCH_DIR):
        for file in os.listdir(WATCH_DIR):
            if os.path.splitext(file.lower())[1] in (".pdf", ".docx", ".doc", ".txt"):
                files_list.append(file)
    return set(files_list)

def main():
    logger.info(f"Starting directory watcher on folder: {WATCH_DIR}")
    logger.info("Monitoring for new resume files. Press Ctrl+C to stop.")
    
    known_files = get_resume_files()
    logger.info(f"Currently tracking {len(known_files)} files: {list(known_files)}")
    
    try:
        while True:
            time.sleep(2)
            current_files = get_resume_files()
            new_files = current_files - known_files
            
            if new_files:
                logger.info(f"DETECTED NEW UPLOAD(S): {list(new_files)}")
                logger.info("Executing screening pipeline...")
                
                # Execute pipeline using virtual environment Python
                python_bin = os.path.join(".venv", "Scripts", "python.exe")
                if not os.path.exists(python_bin):
                    python_bin = "python"
                
                res = subprocess.run([python_bin, "main.py"], capture_output=False)
                
                if res.returncode == 0:
                    logger.info("Pipeline executed successfully. Staging and committing changes...")
                    # Automatically commit the new outputs
                    subprocess.run(["git", "add", "output/"])
                    # Stage the new resume files
                    for file in new_files:
                        subprocess.run(["git", "add", os.path.join(WATCH_DIR, file)])
                    
                    commit_msg = f"feat: add and rank new resume(s): {', '.join(new_files)}"
                    subprocess.run(["git", "commit", "-m", commit_msg])
                    
                    logger.info("Pushing updates to GitHub remote...")
                    subprocess.run(["git", "push", "origin", "main"])
                    logger.info("Push complete.")
                else:
                    logger.error("Screening pipeline execution encountered an error.")
                
                # Update known files
                known_files = current_files
    except KeyboardInterrupt:
        logger.info("Watcher stopped by user.")

if __name__ == "__main__":
    main()
