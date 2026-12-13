
# OpsGuard – System and Application Health Monitoring

## Overview

OpsGuard includes two standalone Bash scripts for monitoring Linux system resources and application availability.

These scripts complement the Prometheus and Grafana monitoring stack by providing lightweight command-line health checks, configurable thresholds and automatic logging.

## Project Structure

```text
OpsGuard/
├── scripts/
│   ├── system-health-monitor.sh
│   ├── application-health-checker.sh
│   └── .gitignore
├── docs/
│   └── health-monitoring.md
└── screenshots/
    └── health-monitoring/
```

## Prerequisites

- Linux or Windows Subsystem for Linux (WSL)
- Bash
- curl
- Standard Linux utilities: free, df, ps, awk, tee and uptime

Docker, Kubernetes and Minikube are required for reproducing the local OpsGuard application deployment.

## Installation

Clone the repository:

```bash
git clone https://github.com/saurabh17-7/OpsGuard.git
cd OpsGuard
```

Provide execution permissions:

```bash
chmod +x scripts/system-health-monitor.sh
chmod +x scripts/application-health-checker.sh
```

## 1. System Health Monitor

The system health monitoring script collects Linux system metrics and generates warnings when resource utilization exceeds configurable thresholds.

### Features

- CPU utilization using Linux kernel statistics
- Memory utilization monitoring
- Root filesystem disk usage
- Total process count
- Running and runnable process count
- Top five CPU-consuming processes
- Top five memory-consuming processes
- Configurable thresholds
- Threshold-based console alerts
- Automatic log generation
- Overall system health summary

### Default Thresholds

| Metric | Threshold |
|--------|-----------|
| CPU Usage | 80% |
| Memory Usage | 80% |
| Disk Usage | 80% |
| Total Processes | 200 |

### Execution

From the project root:

```bash
bash scripts/system-health-monitor.sh
```

### Simulate Warning Conditions

Temporarily lower the thresholds without overloading the system:

```bash
MEMORY_THRESHOLD=5 DISK_THRESHOLD=0 PROCESS_THRESHOLD=1 bash scripts/system-health-monitor.sh
```

The script generates warnings when collected metrics exceed the configured thresholds.

## 2. Application Health Checker

The application health checker sends HTTP or HTTPS requests to determine whether an application is available.

### Features

- Dynamic application URL input
- HTTP and HTTPS support
- HTTP status code monitoring
- Application UP and DOWN detection
- Response time measurement
- Connection timeout handling
- HTTP redirect handling
- Self-signed TLS certificate verification
- Optional hostname resolution
- Automatic log generation
- Exit codes for automation

### Health Status Logic

| Condition | Status |
|-----------|--------|
| HTTP 200–299 | UP |
| Final HTTP 300–599 | DOWN |
| Connection failure | DOWN |
| Request timeout | DOWN |
| TLS verification failure | DOWN |

HTTP redirects are followed before evaluating the final response.

A curl status code of 000 indicates that no HTTP response was received.

### Exit Codes

| Exit Code | Description |
|-----------|-------------|
| 0 | Application is UP |
| 1 | Application is DOWN |
| 2 | Invalid arguments or log directory setup failure |

### Usage

```bash
bash scripts/application-health-checker.sh <URL> [CA_CERTIFICATE] [RESOLVE]
```

## Testing OpsGuard Application Health

### Test 1 – Public Website

```bash
bash scripts/application-health-checker.sh https://www.google.com
```

Expected result when the website is reachable:

- HTTP Status Code: 200
- Application Status: UP
- Response Time: Measured dynamically

### Test 2 – OpsGuard HTTP Health Check

Start application port forwarding:

```bash
kubectl port-forward -n opsguard svc/opsguard-service 8086:80
```

In a separate terminal, execute:

```bash
bash scripts/application-health-checker.sh http://localhost:8086/health
```

Expected result:

- HTTP Status Code: 200
- Application Status: UP

### Test 3 – OpsGuard HTTPS Health Check

Start ingress port forwarding:

```bash
kubectl port-forward -n ingress-nginx svc/ingress-nginx-controller 8443:443
```

In a separate terminal, execute:

```bash
bash scripts/application-health-checker.sh \
https://opsguard.local:8443/health \
tls/tls.crt \
opsguard.local:8443:127.0.0.1
```

Expected result:

- HTTP Status Code: 200
- Application Status: UP

The TLS certificate must first be generated using the instructions in the main [README](../README.md).

### Test 4 – Application Failure Detection

Stop the application HTTP port-forwarding session using Ctrl+C.

Execute:

```bash
bash scripts/application-health-checker.sh http://localhost:8086/health
```

Expected result:

- HTTP Status Code: 000
- Application Status: DOWN

This test simulates an unavailable local endpoint without interrupting the Kubernetes deployment.

Restart port forwarding to restore local access.

## Log Management

Both scripts generate health monitoring logs.

Locate generated logs:

```bash
find . -type f -name "*.log"
```

Log files are excluded from version control.

## Historical Script Validation

The Bash scripts were originally developed and tested as part of an AccuKnox technical assessment using the Wisecow application.

The following screenshots represent the original script validation results and are retained as historical testing evidence. They do not represent newly captured OpsGuard test results.

### Normal System Health

![Normal System Health](../screenshots/health-monitoring/system-health-normal.png)

### Threshold-Based Alerts

![System Health Alerts](../screenshots/health-monitoring/system-health-alerts.png)

### System Health Logs

![System Health Logs](../screenshots/health-monitoring/system-health-logs.png)

### Public Website Availability

![Google UP](../screenshots/health-monitoring/application-google-up.png)

### Original Wisecow Application Failure

![Wisecow DOWN](../screenshots/health-monitoring/application-wisecow-down.png)

### Original Wisecow Application Recovery

![Wisecow UP](../screenshots/health-monitoring/application-wisecow-up.png)

### Application Health Logs

![Application Health Logs](../screenshots/health-monitoring/application-health-logs.png)

## Optional Scheduled Monitoring

Both scripts perform individual health checks during execution.

For periodic monitoring, they can be scheduled using cron.

Open the crontab configuration:

```bash
crontab -e
```

Example configuration for system health monitoring every five minutes:

```text
*/5 * * * * /bin/bash /absolute/path/OpsGuard/scripts/system-health-monitor.sh
```

Replace the example path with the actual project installation path.

## Bash Monitoring vs Prometheus and Grafana

| Feature | Bash Scripts | Prometheus and Grafana |
|---------|--------------|------------------------|
| Execution | On demand | Continuous |
| Visualization | Terminal output | Grafana dashboards |
| Alerting | Console warnings | Grafana-managed alerts |
| Data storage | Log files | Time-series metrics |
| Scheduling | External scheduler | Configured scrape intervals |
| Resource usage | Lightweight | Monitoring stack required |

Both approaches demonstrate different methods of infrastructure and application monitoring.

## Limitations

- System metrics represent the Linux environment where the script executes.
- Disk monitoring covers the root filesystem.
- HTTP health checks measure availability rather than complete application functionality.
- Continuous Bash monitoring requires an external scheduler.
- OpsGuard HTTPS uses a self-signed certificate.
- Historical screenshots were captured using the original Wisecow deployment.

## Author

Saurabh Pawar

DevOps | Cloud Computing | Infrastructure Monitoring

GitHub: https://github.com/saurabh17-7

---

[Return to OpsGuard README](../README.md)
