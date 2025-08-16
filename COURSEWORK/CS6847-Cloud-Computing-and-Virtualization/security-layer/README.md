# Security Layer: Nginx Reverse Proxy + JWT-secured API

- Nginx TLS termination with OWASP headers.
- Flask API protected with JWT.
- Docker Compose for local run.

## Run
```bash
# Generate self-signed certs
bash nginx/generate_certs.sh
docker compose up --build
curl -k https://localhost/api/ping -H "Authorization: Bearer <token>"
```
