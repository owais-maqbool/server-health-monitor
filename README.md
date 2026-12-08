# 🖥️ Server Health Monitor

A simple Linux server health monitoring tool built using **Python and Bash scripting**. It collects essential system information, handles command execution errors, and generates a text-based health report.

## 📌 Project Overview

This project automates basic Linux server health checks by executing system commands through Python and using Bash to automate the monitoring process.

It was developed as a hands-on project to practice Linux administration, Python scripting, Bash automation, and Git version control.

## 🚀 Features

- Collects server hostname
- Displays current date and time
- Checks system uptime
- Retrieves CPU load averages
- Monitors disk usage
- Monitors memory and swap usage
- Retrieves IP address
- Handles command execution errors
- Generates a text-based server health report
- Automates execution using a Bash script

## 🛠️ Technologies Used

- **Operating System:** Linux (Ubuntu)
- **Programming Language:** Python 3
- **Scripting:** Bash
- **Version Control:** Git and GitHub

## 📂 Project Structure

```text
server-health-monitor/
│
├── health_check.py
├── run_monitor.sh
├── .gitignore
└── health_report.txt
```

`health_report.txt` is generated when the monitoring script runs and is excluded from version control through `.gitignore`.

## ⚙️ How It Works

1. The Bash script starts the monitoring process.
2. Python executes Linux commands using the `subprocess` module.
3. System information is collected and organized.
4. Error handling manages command execution failures.
5. A health report is generated in a text file.
6. Bash checks the execution result and displays a success or failure message.

## ▶️ How to Run

**1. Clone the repository**

```bash
git clone https://github.com/owais-maqbool/server-health-monitor.git
```

**2. Navigate to the project directory**

```bash
cd server-health-monitor
```

**3. Run the Python script**

```bash
python3 health_check.py
```

**4. Or run the Bash automation script**

```bash
chmod +x run_monitor.sh
./run_monitor.sh
```

## 📄 Generated Report

The script generates `health_report.txt`, containing the collected server information, including hostname, uptime, CPU load averages, disk usage, memory usage, and IP address.

## 🎯 Learning Outcomes

Through this project, I gained practical experience with:

- Linux system monitoring commands
- Python subprocess module
- Python lists, dictionaries, functions, and exception handling
- File handling in Python
- Bash scripting and automation
- Git and GitHub version control

## Project Execution Screenshots

### Python Script Execution
![Python Execution](screenshots/python-execution.png)

### Bash Automation Execution
![Bash Automation](screenshots/bash-automation.png)

## 👨‍💻 Author

**Owais Maqbool**

Aspiring Cloud & DevOps Engineer | BCA Graduate

[GitHub](https://github.com/owais-maqbool) · [LinkedIn](https://www.linkedin.com/in/owais-maqbool-0ab2533a8)
