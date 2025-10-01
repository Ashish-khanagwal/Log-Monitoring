import csv
from datetime import datetime, timedelta

# Configurations
LOG_FILE = "logs.log"
OUTPUT_FILE = "report.txt"
TIME_FORMAT = "%H:%M:%S"
WARNING_THRESHOLD = timedelta(minutes=5)
ERROR_THRESHOLD = timedelta(minutes=10)

class LogMonitor:
    def __init__(self, logfile, outfile):
        self.logfile = logfile
        self.outfile = outfile
        self.jobs = {}  # pid -> {"start": time, "end": time, "desc": str}

    def parse_logs(self):
        with open(self.logfile, newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                if not row or len(row) < 4:
                    continue  # skip malformed lines

                timestamp_str = row[0].strip()
                desc = row[1].strip()
                status = row[2].strip().upper()
                pid = row[3].strip()

                # Convert timestamp
                timestamp = datetime.strptime(timestamp_str, TIME_FORMAT)

                # Create job entry if not present
                if pid not in self.jobs:
                    self.jobs[pid] = {"desc": desc, "start": None, "end": None}

                if status == "START":
                    self.jobs[pid]["start"] = timestamp
                elif status == "END":
                    self.jobs[pid]["end"] = timestamp

    def generate_report(self):
        lines = []
        for pid, job in self.jobs.items():
            start, end = job["start"], job["end"]

            if not start or not end:
                line = f"PID={pid} | Job={job['desc']} | INCOMPLETE log (missing start or end)"
            else:
                duration = end - start
                status = "OK"
                if duration > ERROR_THRESHOLD:
                    status = "ERROR: Exceeded 10 minutes"
                elif duration > WARNING_THRESHOLD:
                    status = "WARNING: Exceeded 5 minutes"

                line = f"PID={pid} | Job={job['desc']} | Duration={duration} | {status}"

            print(line)
            lines.append(line)

        # Write report to file
        with open(self.outfile, "w") as f:
            for line in lines:
                f.write(line + "\n")

if __name__ == "__main__":
    monitor = LogMonitor(LOG_FILE, OUTPUT_FILE)
    monitor.parse_logs()
    monitor.generate_report()