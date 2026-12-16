
# SysWatch

## Real-Time System and Network Monitoring Dashboard

SysWatch is a Python-based desktop application designed
to monitor system performance and network activity
in real time.

## Features

- Real-time CPU, RAM and disk usage monitoring
- Battery status and system uptime
- Live CPU and RAM performance graphs
- Network connectivity and data transfer rates
- Top five memory-consuming processes
- Resource utilization alerts
- Automatic SQLite database logging
- CSV performance report generation

## Technologies Used

- Python
- Psutil
- CustomTkinter
- Matplotlib
- SQLite
- Socket Programming
- Multithreading

## Project Structure

    SysWatch/
    ├── main.py
    ├── dashboard.py
    ├── system_monitor.py
    ├── network_monitor.py
    ├── database.py
    ├── requirements.txt
    └── README.md

## Installation and Usage

Clone the repository:

    git clone https://github.com/Chkavyasri07/SysWatch.git

Navigate to the project directory:

    cd SysWatch

Install the required libraries:

    python -m pip install -r requirements.txt

Run the application:

    python main.py

## Application Screenshots

### Real-Time System Monitoring Dashboard

![SysWatch Dashboard](dashboard.jpg)

### Process Monitoring and Resource Alerts

![Process Monitor](process_monitor.png)

## How It Works

SysWatch collects system information using Psutil
and displays it through a CustomTkinter dashboard.

Matplotlib provides live performance visualization.
A background thread monitors network connectivity.

System performance readings are stored locally
using SQLite and can be exported as CSV reports.

## Limitations

- Network transfer rates represent current traffic,
  not maximum internet speed.
- Battery information depends on hardware support.
- Performance history is stored locally.

## Future Improvements

- Custom alert thresholds
- Historical performance visualization
- Date-based report filtering
- System temperature monitoring

## Learning Outcomes

- Python application development
- Operating system resource monitoring
- Network programming
- Multithreading
- Database management
- GUI development
- Data visualization
- GitHub project management
