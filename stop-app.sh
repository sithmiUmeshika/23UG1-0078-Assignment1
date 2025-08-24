#!/bin/bash

echo "Stopping app..."

docker stop flask-app redis 2>/dev/null || true

echo "App stopped. Persistent data preserved."#!/bin/bash

echo "Stopping app..."

docker stop flask-app redis 2>/dev/null || true
docker rm flask-app redis 2>/dev/null || true

echo "App stopped. Persistent data preserved."#!/bin/bash
echo "Removing app ..."

# Stop and remove containers
docker stop app-web app-database 2>/dev/null || true
docker rm app-web app-database 2>/dev/null || true

# Remove images
docker rmi webapp:latest database:latest 2>/dev/null || true

# Remove network
docker network rm app-network 2>/dev/null || true

# Remove volume (this deletes persistent data)
docker volume rm app-data 2>/dev/null || true

echo "Removed app."
