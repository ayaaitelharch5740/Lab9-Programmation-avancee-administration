import subprocess
import datetime

MYSQLDUMP_PATH = r"C:\xampp\mysql\bin\mysqldump.exe"

ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"dump_universite_{ts}.sql"

command = [
    MYSQLDUMP_PATH,
    "-u", "root",
    "-p",                 # demandera le mot de passe
    "--routines",
    "--triggers",
    "universite"
]

with open(filename, "w", encoding="utf-8") as f:
    subprocess.run(command, stdout=f)

print("Backup créé avec succès :", filename)
