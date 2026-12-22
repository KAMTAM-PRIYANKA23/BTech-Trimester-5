# NetScope

**End-to-End Network Performance Monitoring Dashboard**

NetScope is a local web application built to understand how a network is performing, not just whether it is connected. It brings network measurements, visualizations and troubleshooting tools together so that users can investigate slow or unstable connections without switching between multiple command-line tools.

Developed as part of **Computer Networks and Network Programming (25CS2208E)**, B.Tech Trimester 5.

## What NetScope does

| Feature | Description |
| --- | --- |
| Live monitoring | Tracks response time, probe loss and RTT variation for the local computer, default gateway, Google and Cloudflare. |
| Network overview | Displays historical charts, destination-specific measurements and an indicative health score. |
| Network map | Discovers the path to a selected destination using traceroute. |
| Traffic analysis | Runs local TCP/UDP transfer tests, DNS checks and optional packet sampling. |
| Internet speed | Estimates download and upload speed through a separate on-demand HTTPS test. |
| Diagnostics and QoS | Identifies possible issues and suggests checks using measured indicators. |
| Alerts and reports | Highlights abnormal measurements and exports reports. |
| Network tools | Includes networking calculations and simulations for practical learning. |

The dashboard supports light and dark themes, shared destination selection and automatic monitoring. Switching destinations clears previous on-demand results while retaining destination-specific measurement history.

## How it works

```mermaid
flowchart TD
    A[Local computer, gateway, Google, Cloudflare] --> B[Automatic network probes]
    B --> C[Python measurement and analysis]
    C --> D[(SQLite history)]
    C --> E[FastAPI]
    D --> E
    E --> F[Interactive dashboard]
    F --> G[On-demand tests and diagnostics]
    G --> E
```

The backend monitors all four destinations every 30 seconds by default. The selected destination controls what the dashboard displays, rather than which destinations are monitored. Additional tests run only when requested.

## Technology stack

**Backend:** Python, FastAPI, sockets, Ping, Traceroute  
**Frontend:** HTML, CSS, JavaScript  
**Storage:** SQLite  
**Optional packet capture:** Scapy and Npcap (Windows)  
**Testing:** pytest

## Project structure

```text
NetScope/
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── collectors.py
│   ├── network.py
│   ├── operations.py
│   └── speed.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── app.js
│   ├── theme.js
│   └── favicon.svg
├── tests/
├── docs/
├── requirements.txt
├── requirements-dev.txt
├── AI_USAGE.md
└── .gitignore
```

This README sits in the parent `CNNP/Project/` directory.

## Run locally

From the `NetScope` directory, open PowerShell and run:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). Stop the server with `Ctrl+C`.

For optional packet capture on Windows, install [Npcap](https://npcap.com/) and run:

```powershell
.\.venv\Scripts\python.exe -m pip install scapy
```

To run the automated tests:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -q
```

## Understanding the measurements

- Local TCP throughput measures transfers within the computer, not internet bandwidth. It is available only for Local Computer.
- Internet speed is a bounded HTTPS estimate using a reference service; it is not specific to the selected monitoring destination. The service may reject requests, in which case a browser fallback is available.
- Probe loss indicates unanswered ICMP probes, not necessarily an outage. RTT variation is not direct one-way media jitter.
- Health and QoS indicators are rule-based estimates. Networking simulations are labelled separately from live measurements.

NetScope runs locally and does not modify network configuration. Use packet capture and diagnostic tools only on authorized networks.

## Future scope

Distributed monitoring agents, remote throughput measurement, more advanced network diagnostics and secure container-based deployment are possible extensions. The current focus is a usable local monitoring dashboard.
