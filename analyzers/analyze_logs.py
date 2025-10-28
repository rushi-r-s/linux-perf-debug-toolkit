import pathlib, re

LOG = pathlib.Path("logs")
summary = []

def read(name):
    p = LOG / name
    return p.read_text(errors="ignore") if p.exists() else ""

dmesg = read("dmesg.txt")
iostat = read("iostat.txt")

if re.search(r"(kernel panic|BUG:)", dmesg, re.I):
    summary.append("[CRIT] Kernel errors found in dmesg (panic/BUG).")

if re.search(r"(I/O error|nvme\\w*.*error)", dmesg, re.I):
    summary.append("[WARN] Disk I/O errors found in dmesg.")

if re.search(r"avgqu-sz\\s+([5-9]\\.?\\d*|\\d{2,})", iostat):
    summary.append("[WARN] High disk queue depth in iostat (avgqu-sz).")

print("\\n".join(summary) if summary else "[OK] No obvious critical issues detected.")
