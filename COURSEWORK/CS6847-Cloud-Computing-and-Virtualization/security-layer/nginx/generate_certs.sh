#!/usr/bin/env bash
set -e
mkdir -p certs
openssl req -x509 -newkey rsa:2048 -nodes -keyout certs/server.key -out certs/server.crt -days 365 -subj "/CN=localhost"
echo "Self-signed certs generated in nginx/certs/"
