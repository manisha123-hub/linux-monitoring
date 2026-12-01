# linux-monitoring

A Python-based project built using Flask and Psutil to monitor Linux system resources and running processes.

## Features
- Monitor CPU, RAM, and disk usage.
- Display running Linux processes in real time.
- Create Flask REST APIs for system metrics and process information.
- Log HTTP requests and responses.
- Store application logs in a log file and display them in the terminal.

## Technologies Used
- Python
- Flask
- Psutil
- Linux (Ubuntu)
- AWS EC2

## Run the Project

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

## Future Improvements
- Build a web-based monitoring dashboard.
- Dockerize the application.
- Deploy on Kubernetes (EKS).
