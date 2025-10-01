# Log Monitoring Application

## 📌 Overview
This is a simple **log monitoring application** written in Python.  
It parses a log file (`logs.log`), tracks job start and end times, calculates how long each job ran, and reports if any job exceeded time thresholds:

- ✅ **OK** – Job duration ≤ 5 minutes  
- ⚠️ **WARNING** – Job duration > 5 minutes but ≤ 10 minutes  
- ❌ **ERROR** – Job duration > 10 minutes  

The application prints the report to the console and also saves it to an output file (`report.txt`).

---

## 🛠️ Features
- Parses CSV-style log files (timestamp, job description, START/END, PID).  
- Tracks each job using its **PID** (unique identifier).  
- Calculates job duration using Python’s `datetime` library.  
- Generates a report with **OK / WARNING / ERROR** status.  
- Handles incomplete logs (e.g., START without END).  
- Saves results to both console and `report.txt`.  

---

## 📂 Log File Structure
Each row in the log file must follow this format:
- HH:MM:SS, job description, START/END, PID

Example:
```
11:35:23, scheduled task 032, START, 37980
11:35:56, scheduled task 032, END, 37980
```

---

## ▶️ Usage

### 1. Clone the Repository
```
git clone https://github.com/<your-username>/log-monitor.git
cd log-monitor
```

### 2. Prepare Your Log File

- Place your log file in the project directory and name it `logs.log`.
(You can use the provided `logs.log` as an example.)

### 3. Run the Script
`python log_monitor.py`

### 4. View Results

- Results will be printed in the terminal.
- A copy will also be saved in report.txt.

Example Output:
```
PID=37980 | Job=scheduled task 032 | Duration=0:00:33 | OK
PID=23703 | Job=scheduled task 374 | Duration=0:14:05 | ERROR: Exceeded 10 minutes
```

## 🚀 Future Improvements
- Accept input/output file paths via command-line arguments (argparse).
- Add support for logs spanning multiple days (date + time).
- Add JSON/CSV export for easier integration with monitoring tools.
- Improve error handling for malformed log entries.
