
# OpsGuard

### Secure Kubernetes Deployment & Infrastructure Monitoring

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Helm](https://img.shields.io/badge/Helm-0F1689?style=for-the-badge&logo=helm&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)

[![OpsGuard CI Pipeline](https://github.com/saurabh17-7/OpsGuard/actions/workflows/ci.yaml/badge.svg)](https://github.com/saurabh17-7/OpsGuard/actions/workflows/ci.yaml)
![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)

**Deploy. Monitor. Detect. Recover.**

---

## Overview

OpsGuard is an end-to-end DevOps portfolio project focused on containerized application deployment, Kubernetes orchestration, secure communication, infrastructure observability, continuous integration, and automated application failure detection.

The project demonstrates a practical DevOps workflow using Docker, Kubernetes, GitHub Actions, Prometheus, Blackbox Exporter, and Grafana in a local Kubernetes environment.

It combines application deployment with real-time infrastructure monitoring, health checks, automated alerting, and recovery verification to improve application reliability and operational visibility.

## Project Links

| Resource | Link |
|----------|------|
| GitHub Repository | [OpsGuard](https://github.com/saurabh17-7/OpsGuard) |
| Docker Hub | [Container Images](https://hub.docker.com/r/strsau/opsguard) |
| CI Pipeline | [GitHub Actions](https://github.com/saurabh17-7/OpsGuard/actions) |
| Health Monitoring Documentation | [Bash Monitoring Scripts](docs/health-monitoring.md) |

## Key Features

- Dockerized Python web application
- Kubernetes deployment with two application replicas
- Kubernetes readiness and liveness probes
- CPU and memory resource requests and limits
- Dedicated Kubernetes namespaces
- NGINX Ingress-based traffic routing
- HTTPS communication using TLS certificates
- Automated GitHub Actions CI pipeline
- Docker Hub container registry integration
- Commit SHA-based Docker image versioning
- Helm-based monitoring stack installation
- Real-time infrastructure monitoring
- Application availability and response time monitoring
- Automated application failure detection
- Alert lifecycle and recovery verification
- Bash-based system and application health monitoring
- Exported Grafana dashboard and alert configurations

## System Architecture

```mermaid
flowchart TD
    DEV[Developer] --> GH[GitHub Repository]
    GH --> GA[GitHub Actions]
    GA --> BUILD[Validate and Build Docker Image]
    BUILD --> DH[Docker Hub]

    USER[User / Browser] -->|HTTPS| ING

    subgraph K8S[Kubernetes Cluster - Minikube]

        subgraph INGRESS[Ingress NGINX Namespace]
            ING[NGINX Ingress Controller]
        end

        subgraph APP[OpsGuard Namespace]
            RULE[Ingress Resource and TLS]
            SVC[ClusterIP Service]
            POD1[OpsGuard Pod 1]
            POD2[OpsGuard Pod 2]

            RULE --> SVC
            SVC --> POD1
            SVC --> POD2
        end

        ING --> RULE

        subgraph MON[Monitoring Namespace]
            BB[Blackbox Exporter]
            NE[Node Exporter]
            KSM[Kube State Metrics]
            PROM[Prometheus]
            GRAF[Grafana]
            ALERT[Grafana Alerting]

            PROM -->|Scrape| BB
            PROM -->|Scrape| NE
            PROM -->|Scrape| KSM
            GRAF -->|PromQL| PROM
            GRAF --> ALERT
        end

        BB -->|HTTP Health Probe| SVC
    end

    DH -.->|Image Pull| POD1
    DH -.->|Image Pull| POD2
```

GitHub Actions automates code validation, Docker image building, and image publishing. Kubernetes deployment is currently performed manually.

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Web application and health endpoint |
| Bash | System and application health monitoring |
| Docker | Application containerization |
| Docker Hub | Container image registry |
| Kubernetes | Container orchestration |
| Minikube | Local Kubernetes environment |
| NGINX Ingress | Application traffic routing |
| TLS | Encrypted HTTPS communication |
| GitHub Actions | Automated continuous integration |
| Helm | Monitoring component installation |
| Prometheus | Metrics collection and storage |
| Blackbox Exporter | Application availability monitoring |
| Node Exporter | Infrastructure metrics |
| Kube State Metrics | Kubernetes resource metrics |
| Grafana | Monitoring dashboards and alerting |
| Linux / WSL | Development and execution environment |
| Git | Source code version control |

## Repository Structure

```text
OpsGuard/
├── .github/
│   └── workflows/
│       └── ci.yaml
├── application/
│   ├── .dockerignore
│   ├── Dockerfile
│   ├── app.py
│   └── wisecow.sh
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
├── monitoring/
│   ├── prometheus/
│   │   └── values.yaml
│   ├── blackbox-exporter/
│   │   └── values.yaml
│   └── grafana/
│       ├── values.yaml
│       ├── dashboards/
│       │   └── opsguard-dashboard.json
│       └── alerting/
│           └── opsguard-alert-rules.yaml
├── scripts/
│   ├── .gitignore
│   ├── system-health-monitor.sh
│   └── application-health-checker.sh
├── docs/
│   └── health-monitoring.md
├── screenshots/
│   ├── application/
│   ├── kubernetes/
│   ├── monitoring/
│   ├── alerting/
│   ├── health-monitoring/
│   └── cicd/
├── .gitattributes
├── .gitignore
├── LICENSE
└── README.md
```

The TLS directory, private keys, environment files, runtime logs, and Python cache files are excluded from version control.

The original `wisecow.sh` script is retained for reference. The current application uses Python.

## Prerequisites

Install the following tools before running the project:

- Git
- Docker
- Kubernetes CLI (kubectl)
- Minikube
- Helm
- OpenSSL
- Python 3
- curl
- Linux or Windows Subsystem for Linux (WSL)

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/saurabh17-7/OpsGuard.git
cd OpsGuard
```

### 2. Start Kubernetes Cluster

```bash
minikube start --driver=docker --cpus=2 --memory=2200
```

Verify cluster connectivity:

```bash
kubectl get nodes
```

Enable the NGINX Ingress addon:

```bash
minikube addons enable ingress
```

### 3. Build the Docker Image

```bash
docker build -t strsau/opsguard:v2 ./application
```

Run the application locally:

```bash
docker run -d --name opsguard-test \
  -p 8085:4499 strsau/opsguard:v2
```

Verify the health endpoint:

```bash
curl http://localhost:8085/health
```

Expected response:

```text
OK
```

Remove the test container:

```bash
docker rm -f opsguard-test
```

The published Docker image is also available directly from Docker Hub:

```bash
docker pull strsau/opsguard:v2
```

### 4. Create Kubernetes Namespace

```bash
kubectl create namespace opsguard \
  --dry-run=client -o yaml | kubectl apply -f -
```

### 5. Generate TLS Certificate

```bash
mkdir -p tls

openssl req -x509 -nodes -days 365 \
  -newkey rsa:2048 \
  -keyout tls/tls.key \
  -out tls/tls.crt \
  -subj "/CN=opsguard.local" \
  -addext "subjectAltName=DNS:opsguard.local"
```

Create the Kubernetes TLS secret:

```bash
kubectl create secret tls opsguard-tls \
  --cert=tls/tls.crt \
  --key=tls/tls.key \
  -n opsguard \
  --dry-run=client -o yaml | kubectl apply -f -
```

### 6. Deploy Application to Kubernetes

```bash
kubectl apply -f k8s/
```

Verify the deployment:

```bash
kubectl get deployment,pods,svc,ingress -n opsguard
```

Check rollout status:

```bash
kubectl rollout status deployment/opsguard-deployment \
  -n opsguard
```

### 7. Access the Application

```bash
kubectl port-forward -n opsguard \
  svc/opsguard-service 8086:80
```

Open the following URL in a browser:

```text
http://localhost:8086
```

Keep port-forwarding sessions running while accessing local services.

## Application Deployment

The OpsGuard application runs inside Kubernetes with two replicas and a dedicated ClusterIP service.

### Deployment Configuration

| Parameter | Configuration |
|-----------|---------------|
| Namespace | opsguard |
| Deployment | opsguard-deployment |
| Service | opsguard-service |
| Replicas | 2 |
| Container Port | 4499 |
| Service Port | 80 |
| Service Type | ClusterIP |
| Health Endpoint | /health |
| CPU Request | 50m |
| CPU Limit | 200m |
| Memory Request | 32Mi |
| Memory Limit | 128Mi |

### Kubernetes Health Probes

The deployment includes readiness and liveness probes.

- Readiness probes determine whether a container is ready to receive traffic.
- Liveness probes detect unhealthy containers and allow Kubernetes to restart them.
- Resource requests and limits help manage CPU and memory consumption.

### Application Preview

![OpsGuard Application](screenshots/application/opsguard-application.png)

### Running Kubernetes Pods

![Kubernetes Pods](screenshots/kubernetes/kubernetes-pods.png)

### Kubernetes Services

![Kubernetes Services](screenshots/kubernetes/kubernetes-services.png)

### Deployment and Ingress

![Kubernetes Deployment](screenshots/kubernetes/kubernetes-deployment-ingress.png)

## HTTPS and TLS Configuration

OpsGuard uses NGINX Ingress to provide HTTPS access in the local Kubernetes environment.

### HTTPS Traffic Flow

```mermaid
flowchart LR
    A[Browser] -->|HTTPS| B[NGINX Ingress]
    B -->|TLS Termination| C[ClusterIP Service]
    C --> D[OpsGuard Pod 1]
    C --> E[OpsGuard Pod 2]
```

Add the following entry to the local hosts file:

```text
127.0.0.1 opsguard.local
```

For Windows, the hosts file is located at:

```text
C:\Windows\System32\drivers\etc\hosts
```

Start ingress port forwarding:

```bash
kubectl port-forward -n ingress-nginx \
  svc/ingress-nginx-controller 8443:443
```

Access the application:

```text
https://opsguard.local:8443
```

Verify HTTPS connectivity:

```bash
curl --cacert tls/tls.crt \
  --resolve opsguard.local:8443:127.0.0.1 \
  https://opsguard.local:8443/health
```

Expected response:

```text
OK
```

### HTTPS Application

![HTTPS Application](screenshots/application/opsguard-https.png)

The project uses a self-signed certificate for local development. Browsers may display a certificate warning unless the certificate is explicitly trusted.

A publicly trusted certificate is recommended for production environments.

## GitHub Actions CI Pipeline

OpsGuard implements an automated continuous integration workflow using GitHub Actions.

The pipeline validates the application source code and Bash scripts, builds the Docker image, and publishes it to Docker Hub.

### Pipeline Triggers

- Push events to the main branch
- Manual workflow execution

### Workflow Stages

1. Checkout source code
2. Validate Python syntax
3. Validate Bash scripts
4. Configure Docker Buildx
5. Authenticate with Docker Hub
6. Build Docker image
7. Publish Docker image

### CI Pipeline Architecture

```mermaid
flowchart LR
    A[Developer] --> B[Git Push]
    B --> C[GitHub Actions]
    C --> D[Python and Bash Validation]
    D --> E[Docker Buildx]
    E --> F[Docker Image Build]
    F --> G[Docker Hub]
    G -.-> H[Manual Kubernetes Deployment]
```

### Required GitHub Secrets

| Secret | Purpose |
|--------|---------|
| DOCKERHUB_USERNAME | Docker Hub username |
| DOCKERHUB_TOKEN | Docker Hub access token |

Credentials are stored using GitHub Actions Secrets rather than being hardcoded in the workflow.

### Successful CI Pipeline Execution

The GitHub Actions workflow successfully completed source code validation, Docker image building, and image publishing.

![GitHub Actions Success](screenshots/cicd/github-actions-success.png)

### Docker Hub Image Publishing

The CI pipeline publishes Docker images using two tagging strategies:

| Image Tag | Purpose |
|-----------|---------|
| latest | Most recently published CI image |
| Git Commit SHA | Unique image version associated with a source code commit |
| v2 | Previously published application release |

Commit SHA-based image tagging improves traceability between application source code and container images.

![Docker Hub Image Tags](screenshots/cicd/dockerhub-image-tags.png)

Docker Hub Repository:

https://hub.docker.com/r/strsau/opsguard

Pull the latest published image:

```bash
docker pull strsau/opsguard:latest
```

### Manual Kubernetes Image Update

To deploy a newly published image, replace the example commit SHA with an available Docker Hub image tag:

```bash
kubectl set image deployment/opsguard-deployment \
  opsguard=strsau/opsguard:<COMMIT_SHA> \
  -n opsguard
```

Verify the rollout:

```bash
kubectl rollout status deployment/opsguard-deployment \
  -n opsguard
```

The workflow currently automates continuous integration and container image publishing. Automatic continuous deployment to Kubernetes is a planned enhancement.

## Monitoring Stack

The monitoring stack is deployed in a dedicated Kubernetes namespace using Helm.

### Monitoring Architecture

```mermaid
flowchart LR
    APP[OpsGuard Application]
    BB[Blackbox Exporter]
    NE[Node Exporter]
    KSM[Kube State Metrics]
    PROM[Prometheus]
    GRAF[Grafana]
    ALERT[Grafana Alerting]

    BB -->|HTTP Health Check| APP
    PROM -->|Scrape| BB
    PROM -->|Scrape| NE
    PROM -->|Scrape| KSM
    GRAF -->|Query Metrics| PROM
    GRAF --> ALERT
```

### 1. Create Monitoring Namespace

```bash
kubectl create namespace monitoring \
  --dry-run=client -o yaml | kubectl apply -f -
```

### 2. Add Helm Repositories

```bash
helm repo add prometheus-community \
  https://prometheus-community.github.io/helm-charts

helm repo add grafana \
  https://grafana.github.io/helm-charts

helm repo update
```

### 3. Install Blackbox Exporter

```bash
helm upgrade --install blackbox-exporter \
  prometheus-community/prometheus-blackbox-exporter \
  --namespace monitoring \
  -f monitoring/blackbox-exporter/values.yaml
```

### 4. Install Prometheus

```bash
helm upgrade --install prometheus \
  prometheus-community/prometheus \
  --namespace monitoring \
  -f monitoring/prometheus/values.yaml
```

### 5. Install Grafana

```bash
helm upgrade --install grafana \
  grafana/grafana \
  --namespace monitoring \
  -f monitoring/grafana/values.yaml
```

Verify monitoring components:

```bash
kubectl get pods,svc -n monitoring
```

## Prometheus Monitoring

Prometheus collects infrastructure, Kubernetes, and application availability metrics.

### Configuration

| Parameter | Configuration |
|-----------|---------------|
| Namespace | monitoring |
| Scrape Interval | 30 seconds |
| Evaluation Interval | 30 seconds |
| Retention Period | 1 day |
| Persistent Storage | Disabled |
| Node Exporter | Enabled |
| Kube State Metrics | Enabled |
| Blackbox Monitoring | Enabled |

### Access Prometheus

```bash
kubectl port-forward -n monitoring \
  svc/prometheus-server 9090:80
```

Open:

```text
http://localhost:9090
```

### Prometheus Targets

Prometheus monitors the Blackbox Exporter endpoint along with infrastructure and Kubernetes metric sources.

![Prometheus Targets](screenshots/monitoring/prometheus-targets.png)

## Blackbox Exporter

Blackbox Exporter performs HTTP health checks against the OpsGuard application.

### Monitored Parameters

- Application availability
- HTTP response status
- Probe duration
- DNS lookup duration
- Connection duration
- HTTP protocol version

### Application Health Endpoint

```text
http://opsguard-service.opsguard.svc.cluster.local/health
```

### Access Blackbox Exporter

```bash
kubectl port-forward -n monitoring \
  svc/blackbox-exporter-prometheus-blackbox-exporter 9115:9115
```

Execute a direct application probe:

```bash
curl -G http://localhost:9115/probe \
  --data-urlencode "target=http://opsguard-service.opsguard.svc.cluster.local/health" \
  --data-urlencode "module=http_2xx"
```

A successful application probe returns:

```text
probe_http_status_code 200
probe_success 1
```

### Application Health Probe

![Blackbox Health Probe](screenshots/monitoring/blackbox-health-probe.png)

The Blackbox Exporter monitors the internal HTTP service. External HTTPS availability is verified separately through the application health checker.

## Grafana Monitoring Dashboard

Grafana provides centralized visualization of infrastructure and application metrics.

### Access Grafana

```bash
kubectl port-forward -n monitoring \
  svc/grafana 3000:80
```

Open:

```text
http://localhost:3000
```

Default username:

```text
admin
```

Retrieve the administrator password locally:

```bash
kubectl get secret grafana -n monitoring \
  -o jsonpath="{.data.admin-password}" | base64 --decode

echo
```

Do not share the generated administrator password.

### Dashboard Metrics

| Metric | Purpose |
|--------|---------|
| CPU Usage | Monitor infrastructure CPU utilization |
| Memory Usage | Monitor system memory utilization |
| Disk Usage | Monitor filesystem utilization |
| Running Pods | Track running application pods |
| Container Restarts | Identify container instability |
| Application Status | Monitor application health |
| Application Response Time | Measure health probe duration |
| HTTP Status Code | Monitor HTTP responses |
| Application Uptime | Calculate successful probe percentage |

### Grafana Dashboard

![Grafana Dashboard](screenshots/monitoring/grafana-dashboard.png)

## PromQL Queries

### CPU Usage

```promql
100 - (avg(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)
```

### Memory Usage

```promql
100 * (1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes))
```

### Disk Usage

```promql
100 * (
  node_filesystem_size_bytes{device="/dev/sdg",mountpoint="/var"}
  -
  node_filesystem_free_bytes{device="/dev/sdg",mountpoint="/var"}
)
/
node_filesystem_size_bytes{device="/dev/sdg",mountpoint="/var"}
```

The filesystem device and mount point are specific to the local Minikube environment and may require adjustment on another system.

### Running Pods

```promql
sum(kube_pod_status_phase{namespace="opsguard",phase="Running"})
```

### Container Restarts

```promql
sum(kube_pod_container_status_restarts_total{namespace="opsguard"})
```

### Application Status

```promql
probe_success{job="opsguard-blackbox"}
```

Value mapping:

| Value | Status |
|-------|--------|
| 1 | UP |
| 0 | DOWN |

### Application Response Time

```promql
probe_duration_seconds{job="opsguard-blackbox"} * 1000
```

Response time is displayed in milliseconds.

### HTTP Status Code

```promql
probe_http_status_code{job="opsguard-blackbox"}
```

### Application Uptime

```promql
100 * avg_over_time(probe_success{job="opsguard-blackbox"}[1h])
```

The uptime query represents the percentage of successful recorded probes within a one-hour window. It is not a long-term production availability SLA.

## Automated Alerting

Grafana Alerting continuously evaluates application health metrics and detects application failures.

### Alert Configuration

| Parameter | Configuration |
|-----------|---------------|
| Alert Name | OpsGuard Application Down |
| Alert Folder | OpsGuard |
| Evaluation Group | opsguard-alerts |
| Data Source | Prometheus |
| Metric | probe_success |
| Condition | Below 1 |
| Evaluation Interval | 30 seconds |
| Pending Period | 1 minute |
| Severity | Critical |
| Environment | Local |

### Alert Lifecycle

```mermaid
flowchart LR
    A[Normal] -->|Health Check Fails| B[Pending]
    B -->|Failure Persists for 1 Minute| C[Firing]
    C -->|Application Recovers| D[Normal]
```

### Alert Labels

```yaml
application: opsguard
environment: local
severity: critical
```

### Alert Summary

```text
OpsGuard application is DOWN
```

### Alert Description

```text
The OpsGuard application has failed its health checks
for at least one minute. Check the Kubernetes deployment,
running pods, service connectivity and application logs.
```

## Application Failure and Recovery Testing

Application failure was simulated by temporarily scaling the Kubernetes deployment to zero replicas.

This test was performed in a local development environment.

### 1. Simulate Application Failure

```bash
kubectl scale deployment opsguard-deployment \
  --replicas=0 -n opsguard
```

Prometheus detects unsuccessful health probes.

Grafana transitions the application alert from Normal to Pending and subsequently to Firing.

### 2. Pending Alert

![Pending Alert](screenshots/alerting/opsguard-alert-pending.png)

### 3. Firing Alert

![Firing Alert](screenshots/alerting/opsguard-alert-firing.png)

The firing screenshot captures the alert before its state was resolved following application recovery.

### 4. Restore Application

```bash
kubectl scale deployment opsguard-deployment \
  --replicas=2 -n opsguard
```

Verify deployment recovery:

```bash
kubectl rollout status deployment/opsguard-deployment \
  -n opsguard
```

Check application pods:

```bash
kubectl get pods -n opsguard
```

### 5. Alert Recovery

Grafana automatically returned the alert to Normal after successful application health checks.

![Recovered Alert](screenshots/alerting/opsguard-alert-recovered.png)

Internal alert detection and recovery were successfully tested.

External email and Slack notification delivery are not configured.

## Bash Health Monitoring Scripts

OpsGuard includes standalone Bash scripts for lightweight system and application health monitoring.

### System Health Monitor

```bash
bash scripts/system-health-monitor.sh
```

The script monitors:

- CPU utilization
- Memory utilization
- Root filesystem disk utilization
- Running processes
- Top CPU-consuming processes
- Top memory-consuming processes
- Configurable health thresholds
- Automatic log generation

### Default Thresholds

| Metric | Threshold |
|--------|-----------|
| CPU Usage | 80% |
| Memory Usage | 80% |
| Disk Usage | 80% |
| Total Processes | 200 |

### System Health Test Results

The following results were recorded during the OpsGuard system health validation:

| Metric | Observed Value | Status |
|--------|----------------|--------|
| CPU Usage | 1% | Normal |
| Memory Usage | 53% | Normal |
| Disk Usage | 1% | Normal |
| Total Processes | 57 | Normal |
| Total Alerts | 0 | Normal |
| Overall System Status | HEALTHY | Passed |

These values represent a point-in-time measurement of the local Linux environment.

### Application Health Checker

Check HTTP availability:

```bash
bash scripts/application-health-checker.sh \
  http://localhost:8086/health
```

Check HTTPS availability:

```bash
bash scripts/application-health-checker.sh \
  https://opsguard.local:8443/health \
  tls/tls.crt \
  opsguard.local:8443:127.0.0.1
```

The application health checker supports:

- HTTP and HTTPS availability checks
- HTTP response status monitoring
- Response time measurement
- Connection failure detection
- TLS certificate verification
- Automatic log generation
- Exit codes for automation

### Log Files

```text
scripts/logs/system-health.log
scripts/logs/application-health.log
```

Runtime logs are excluded from version control.

For detailed script documentation, historical testing evidence, threshold configuration, and scheduling instructions, refer to:

[System and Application Health Monitoring](docs/health-monitoring.md)

## Configuration Backups

Grafana dashboard and alert configurations are stored in the repository.

| Configuration | Location |
|---------------|----------|
| Grafana Dashboard | monitoring/grafana/dashboards/opsguard-dashboard.json |
| Grafana Alert Rules | monitoring/grafana/alerting/opsguard-alert-rules.yaml |
| Grafana Helm Configuration | monitoring/grafana/values.yaml |
| Prometheus Helm Configuration | monitoring/prometheus/values.yaml |
| Blackbox Exporter Configuration | monitoring/blackbox-exporter/values.yaml |

These files support configuration backup and restoration.

### Restore Grafana Dashboard

1. Open Grafana.
2. Navigate to Dashboards.
3. Select Import.
4. Upload `opsguard-dashboard.json`.
5. Select the Prometheus data source if prompted.
6. Complete the import.

The exported alert rules can be restored using compatible Grafana provisioning methods.

Dashboard and alert restoration may require matching data source UIDs, dashboard UIDs, and contact point configuration.

Automatic provisioning of the exported dashboard and alert files is not currently configured.

## Security Practices

The project implements the following security and operational practices:

- Dedicated Kubernetes namespaces
- TLS-encrypted ingress communication
- Kubernetes ClusterIP service
- Kubernetes resource requests and limits
- Application readiness and liveness probes
- GitHub Secrets for Docker Hub authentication
- Restricted GitHub Actions repository permissions
- SSH-based GitHub authentication
- TLS private keys excluded from version control
- Environment files excluded from version control
- Runtime logs excluded from version control
- Local Grafana administrator password retrieval

These practices demonstrate foundational security controls for a local Kubernetes environment.

## Troubleshooting

### Check Application Pods

```bash
kubectl get pods -n opsguard
```

### View Application Logs

```bash
kubectl logs deployment/opsguard-deployment -n opsguard
```

### Describe Kubernetes Deployment

```bash
kubectl describe deployment opsguard-deployment -n opsguard
```

### Check Kubernetes Services and Ingress

```bash
kubectl get svc,ingress -n opsguard
```

### Check Monitoring Components

```bash
kubectl get pods,svc -n monitoring
```

### Check Application Health

```bash
curl http://localhost:8086/health
```

### Validate Kubernetes Manifests

```bash
kubectl apply --dry-run=server -f k8s/
```

### Validate Python Application

```bash
python3 -m py_compile application/app.py
```

### Validate Bash Scripts

```bash
bash -n scripts/system-health-monitor.sh
bash -n scripts/application-health-checker.sh
```

### Validate Grafana Dashboard JSON

```bash
python3 -m json.tool \
  monitoring/grafana/dashboards/opsguard-dashboard.json \
  > /dev/null
```

If a localhost endpoint is unavailable, verify that its corresponding port-forwarding session is running before restarting or modifying the application.

## Challenges and Solutions

| Challenge | Solution |
|-----------|----------|
| Application connection instability | Migrated to a Python threaded HTTP server |
| HTTP protocol mismatch | Configured Blackbox Exporter to accept HTTP/1.0 |
| Duplicate Prometheus configuration | Corrected Helm values and global scrape settings |
| Application metrics unavailable | Verified Prometheus scrape configuration and Grafana queries |
| Filesystem metrics unavailable | Identified the correct Minikube filesystem device |
| Incorrect alert threshold | Configured alert condition below 1 |
| Application failure detection | Implemented Grafana-managed alert rules |
| Monitoring configuration loss | Exported dashboard and alert configurations |
| GitHub HTTPS authentication failure | Configured SSH-based repository authentication |
| Docker image traceability | Implemented Git commit SHA-based image tagging |
| Sensitive file exposure risk | Configured Git exclusions and reviewed staged files |

## Project Validation

| Validation | Result |
|------------|--------|
| Docker application deployment | Passed |
| Kubernetes application deployment | Passed |
| Application health endpoint | Passed |
| HTTPS ingress access | Tested |
| Prometheus metrics collection | Passed |
| Blackbox application probe | Passed |
| Grafana dashboard visualization | Passed |
| Alert pending state | Passed |
| Alert firing state | Passed |
| Application recovery | Passed |
| Alert recovery | Passed |
| Bash system health monitoring | Passed |
| Unavailable endpoint detection | Passed |
| Python syntax validation | Passed |
| Bash syntax validation | Passed |
| Grafana dashboard JSON validation | Passed |
| GitHub repository publishing | Passed |
| GitHub Actions CI pipeline | Passed |
| Docker image publishing | Passed |

## Current Limitations

- The project runs in a local Minikube environment.
- HTTPS uses a self-signed TLS certificate.
- Kubernetes deployment is performed manually.
- Prometheus and Grafana persistence are disabled to reduce local resource usage.
- Monitoring data may be lost when monitoring pods are recreated.
- Filesystem metrics may require adjustment for different environments.
- External alert notification delivery is not configured.
- Grafana dashboard and alert restoration require manual configuration.
- Helm chart versions are not currently pinned.
- Historical Bash monitoring screenshots include tests from the original Wisecow assessment.

## Future Enhancements

- Automated Kubernetes continuous deployment
- Argo CD and GitOps integration
- Terraform-based infrastructure provisioning
- AWS EKS deployment
- Persistent monitoring storage
- Email and Slack alert notifications
- Container vulnerability scanning using Trivy
- Centralized logging using Grafana Loki
- Horizontal Pod Autoscaling
- Kubernetes Network Policies
- Automated Grafana dashboard provisioning
- External HTTPS endpoint monitoring
- Helm chart version pinning

## Learning Outcomes

This project demonstrates practical experience in:

- Linux administration
- Bash scripting
- Docker containerization
- Kubernetes orchestration
- Kubernetes networking
- Ingress configuration
- TLS certificate management
- Continuous integration
- Container registry management
- Infrastructure monitoring
- Application observability
- PromQL queries
- Automated alerting
- Application failure simulation
- Recovery verification
- Git and GitHub
- SSH authentication
- Infrastructure troubleshooting
- Technical documentation

## Author

**Saurabh Pawar**

B.Tech - Electronics and Telecommunication Engineering

DevOps | Cloud Computing | Kubernetes | Infrastructure Monitoring

GitHub: https://github.com/saurabh17-7

## Acknowledgements

OpsGuard was developed as an extended DevOps portfolio project based on the original Wisecow application.

Original project:

https://github.com/nyrahul/wisecow

The application and deployment architecture have been extended with Python, Kubernetes health probes, automated container image publishing, infrastructure monitoring, Grafana dashboards, and automated alerting.

The original Bash monitoring scripts were developed as part of an earlier technical assessment and subsequently integrated into OpsGuard.

## License

This project retains the original Apache License 2.0.

See the [LICENSE](LICENSE) file for details.

---

**OpsGuard — Deploy. Monitor. Detect. Recover.**

Built to demonstrate practical DevOps engineering, infrastructure observability, and application reliability.
