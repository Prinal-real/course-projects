# Docker + Kubernetes Microservices Lab

A minimal Flask API with Redis. Containerized via Docker and deployable to Kubernetes.
Includes scaling, service, and rolling update manifests.

## Local (Docker Compose)
```bash
docker compose up --build
curl http://localhost:8000/ping
```

## Kubernetes
```bash
kubectl apply -f k8s/
kubectl get deploy,svc,hpa
```
