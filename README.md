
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

## Overview

OpsGuard is an end-to-end DevOps project focused on containerized application deployment, Kubernetes orchestration, secure communication, infrastructure observability, and automated application failure detection.

The project demonstrates a practical DevOps workflow using Docker, Kubernetes, GitHub Actions, Prometheus, Blackbox Exporter, and Grafana in a local Kubernetes environment.

It combines application deployment with real-time infrastructure monitoring, health checks, and automated alerting to improve application reliability and operational visibility.

## Key Features

- Dockerized Python web application
- Kubernetes deployment with two application replicas
- Kubernetes readiness and liveness probes
- CPU and memory resource management
- NGINX Ingress-based traffic routing
- HTTPS communication using TLS certificates
- GitHub Actions build and image publishing workflow
- Docker Hub container registry integration
- Helm-based monitoring stack installation
- Real-time infrastructure monitoring
- Application availability and response time monitoring
- Automated application failure detection
- Alert recovery verification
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

        subgraph APP[OpsGuard Namespace]
            ING[NGINX Ingress]
            SVC[Kubernetes Service]
            POD1[OpsGuard Pod 1]
            POD2[OpsGuard Pod 2]

            ING --> SVC
            SVC --> POD1
            SVC --> POD2
        end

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
| GitHub Actions | Automated build and image publishing |
| Helm | Monitoring component installation |
| Prometheus | Metrics collection and storage |
| Blackbox Exporter | Application availability monitoring |
| Node Exporter | Infrastructure metrics |
| Kube State Metrics | Kubernetes resource metrics |
| Grafana | Monitoring dashboards and alerting |

## Repository Structure

```text
OpsGuard/
├── .github/
│   └── workflows/
│       └── ci.yaml
├── application/
│   ├── app.py
│   └── Dockerfile
├── k8s/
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
│   ├── system-health-monitor.sh
│   └── application-health-checker.sh
├── docs/
├── screenshots/
│   ├── application/
│   ├── kubernetes/
│   ├── monitoring/
│   ├── alerting/
│   └── cicd/
├── .gitignore
├── LICENSE
└── README.md
```

## Prerequisites

Install the following tools before running the project:

- Git
- Docker
- Kubernetes CLI (kubectl)
- Minikube
- Helm
- OpenSSL
- Python 3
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

### 4. Deploy to Kubernetes

Create the application namespace:

```bash
kubectl create namespace opsguard \
  --dry-run=client -o yaml | kubectl apply -f -
```

Deploy the Kubernetes manifests:

```bash
kubectl apply -f k8s/
```

Verify the deployment:

```bash
kubectl get deployment,pods,svc -n opsguard
```

Access the application:

```bash
kubectl port-forward -n opsguard \
  svc/opsguard-service 8086:80
```

Open:

```text
http://localhost:8086
```

## Application Deployment

The application runs inside Kubernetes with two replicas.

The deployment includes:

- Readiness probes
- Liveness probes
- CPU resource requests and limits
- Memory resource requests and limits
- ClusterIP service
- Dedicated application namespace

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

Enable the Minikube ingress addon:

```bash
minikube addons enable ingress
```

Generate a self-signed TLS certificate:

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

Add the following entry to the local hosts file:

```text
127.0.0.1 opsguard.local
```

Start ingress port forwarding:

```bash
kubectl port-forward -n ingress-nginx \
  svc/ingress-nginx-controller 8443:443
```

Verify HTTPS connectivity:

```bash
curl --cacert tls/tls.crt \
  --resolve opsguard.local:8443:127.0.0.1 \
  https://opsguard.local:8443/health
```

### HTTPS Application

![HTTPS Application](screenshots/application/opsguard-https.png)

The project uses a self-signed certificate for local development. A publicly trusted certificate is recommended for production environments.

## GitHub Actions Workflow

The GitHub Actions workflow is configured to automate application validation, Docker image building, and image publishing.

### Workflow Stages

1. Checkout source code
2. Validate Python syntax
3. Validate Bash scripts
4. Configure Docker Buildx
5. Authenticate with Docker Hub
6. Build Docker image
7. Publish Docker image

```mermaid
flowchart LR
    A[Git Push] --> B[GitHub Actions]
    B --> C[Code Validation]
    C --> D[Docker Build]
    D --> E[Docker Hub]
```

### Required GitHub Secrets

| Secret | Purpose |
|--------|---------|
| DOCKERHUB_USERNAME | Docker Hub username |
| DOCKERHUB_TOKEN | Docker Hub access token |

Docker Hub Repository:

https://hub.docker.com/r/strsau/opsguard

The workflow automates continuous integration and container image publishing. Kubernetes deployment is currently performed manually.

## Monitoring Stack

The monitoring stack is deployed in a dedicated Kubernetes namespace using Helm.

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

Prometheus collects metrics from Kubernetes infrastructure and Blackbox Exporter.

Access Prometheus:

```bash
kubectl port-forward -n monitoring \
  svc/prometheus-server 9090:80
```

Open:

```text
http://localhost:9090
```

### Prometheus Targets

![Prometheus Targets](screenshots/monitoring/prometheus-targets.png)

## Blackbox Exporter

Blackbox Exporter performs HTTP health checks against the OpsGuard application.

Monitored parameters include:

- Application availability
- HTTP response status
- Probe duration
- DNS lookup duration
- Connection duration
- HTTP protocol version

### Application Health Probe

![Blackbox Health Probe](screenshots/monitoring/blackbox-health-probe.png)

A successful application probe returns:

```text
probe_http_status_code 200
probe_success 1
```

## Grafana Monitoring Dashboard

Grafana provides centralized visualization of infrastructure and application metrics.

Access Grafana:

```bash
kubectl port-forward -n monitoring \
  svc/grafana 3000:80
```

Open:

```text
http://localhost:3000
```

Retrieve the Grafana administrator password locally:

```bash
kubectl get secret grafana -n monitoring \
  -o jsonpath="{.data.admin-password}" | base64 --decode

echo
```

### Dashboard Metrics

| Metric | Purpose |
|--------|---------|
| CPU Usage | Monitor infrastructure CPU utilization |
| Memory Usage | Monitor available system memory |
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

### Application Response Time

```promql
probe_duration_seconds{job="opsguard-blackbox"} * 1000
```

### HTTP Status Code

```promql
probe_http_status_code{job="opsguard-blackbox"}
```

### Application Uptime

```promql
100 * avg_over_time(probe_success{job="opsguard-blackbox"}[1h])
```

The uptime metric represents the percentage of successful recorded probes within the selected one-hour window.

## Automated Alerting

Grafana Alerting continuously evaluates application health metrics and detects application failures.

### Alert Configuration

| Parameter | Configuration |
|-----------|---------------|
| Alert Name | OpsGuard Application Down |
| Data Source | Prometheus |
| Metric | probe_success |
| Condition | Below 1 |
| Evaluation Interval | 30 seconds |
| Pending Period | 1 minute |
| Severity | Critical |

### Alert Lifecycle

```mermaid
flowchart LR
    A[Normal] -->|Health Check Fails| B[Pending]
    B -->|Failure Persists| C[Firing]
    C -->|Application Recovers| D[Normal]
```

### Failure Simulation

Application failure was simulated by temporarily scaling the Kubernetes deployment to zero replicas.

```bash
kubectl scale deployment opsguard-deployment \
  --replicas=0 -n opsguard
```

Grafana detected the failed health probes and transitioned the alert from Normal to Pending and Firing.

### Pending Alert

![Pending Alert](screenshots/alerting/opsguard-alert-pending.png)

### Firing Alert

![Firing Alert](screenshots/alerting/opsguard-alert-firing.png)

The firing screenshot captures the alert before its state was resolved following application recovery.

### Application Recovery

The application was restored by scaling the deployment back to two replicas.

```bash
kubectl scale deployment opsguard-deployment \
  --replicas=2 -n opsguard
```

Verify deployment recovery:

```bash
kubectl rollout status deployment/opsguard-deployment \
  -n opsguard
```

Grafana automatically returned the alert to Normal after successful health checks.

![Recovered Alert](screenshots/alerting/opsguard-alert-recovered.png)

Internal alert detection and recovery have been tested successfully. External email and Slack notification delivery are not configured.

## Bash Health Monitoring Scripts

The project also includes standalone Bash scripts for system and application health monitoring.

### System Health Monitor

```bash
bash scripts/system-health-monitor.sh
```

Monitors:

- CPU utilization
- Memory utilization
- Disk utilization
- Running processes
- Configurable health thresholds

### Application Health Checker

```bash
bash scripts/application-health-checker.sh
```

Checks application availability, HTTP status codes, and response time using configurable application endpoints.

## Configuration Backups

Grafana dashboard and alert configurations are stored in the repository.

| Configuration | Location |
|---------------|----------|
| Grafana Dashboard | monitoring/grafana/dashboards/opsguard-dashboard.json |
| Grafana Alert Rules | monitoring/grafana/alerting/opsguard-alert-rules.yaml |

These files can be used to restore or provision monitoring configurations.

Dashboard import and alert provisioning may require matching data source identifiers.

Automatic provisioning of these exported files is not currently configured.

## Security Practices

- Dedicated Kubernetes namespaces
- TLS-encrypted ingress communication
- Kubernetes resource requests and limits
- GitHub Secrets for registry authentication
- TLS private keys excluded from version control
- Environment files excluded from version control
- Application health and readiness checks
- Restricted GitHub Actions repository permissions

## Challenges and Solutions

| Challenge | Solution |
|-----------|----------|
| Application connection instability | Migrated to a Python HTTP server |
| HTTP protocol mismatch | Configured Blackbox Exporter to accept HTTP/1.0 |
| Application metrics unavailable | Verified Prometheus scrape configuration and Grafana queries |
| Incorrect alert threshold | Configured alert condition below 1 |
| Application failure detection | Implemented Grafana-managed alert rules |
| Monitoring configuration loss | Exported dashboard and alert configurations |

## Current Limitations

- The project runs in a local Minikube environment.
- HTTPS uses a self-signed TLS certificate.
- Kubernetes deployment is manual.
- Prometheus and Grafana persistence are disabled to reduce local resource usage.
- Filesystem metrics may require adjustment for different environments.
- External alert notification delivery is not configured.

## Future Enhancements

- Automated Kubernetes deployment
- Argo CD and GitOps integration
- Terraform-based infrastructure provisioning
- AWS EKS deployment
- Persistent monitoring storage
- Email and Slack alert notifications
- Container vulnerability scanning using Trivy
- Centralized logging using Loki
- Horizontal Pod Autoscaling
- Automated Grafana dashboard provisioning

## Learning Outcomes

This project demonstrates practical experience in:

- Linux administration
- Docker containerization
- Kubernetes orchestration
- Infrastructure monitoring
- Application observability
- Continuous integration
- Container registry management
- TLS configuration
- Automated alerting
- Application failure troubleshooting
- Infrastructure reliability

## Author

**Saurabh Pawar**

B.Tech - Electronics and Telecommunication Engineering

DevOps | Cloud Computing | Kubernetes | Infrastructure Monitoring

GitHub: https://github.com/saurabh17-7

## Acknowledgements

OpsGuard was developed as an extended DevOps portfolio project based on the original Wisecow application.

Original project:

https://github.com/nyrahul/wisecow

The application and deployment architecture have been extended with Python, Kubernetes health probes, infrastructure monitoring, Grafana dashboards, and automated alerting.

## License

This project retains the original Apache License 2.0.

See the [LICENSE](LICENSE) file for details.

---

**OpsGuard — Deploy. Monitor. Detect. Recover.**
