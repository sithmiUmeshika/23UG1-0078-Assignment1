#!/bin/bash

echo "Preparing app..."

# Build the custom Flask image
docker build -t flask-app .

# Create a network for the containers to communicate
docker network create app-network

# Create a named volume for Redis persistence
docker volume create redis-data

echo "Application resources created successfully!"#!/bin/bash

echo "Preparing app..."

# Build the custom Flask image
docker build -t flask-app .

# Create a network for the containers to communicate
docker network create app-network

# Create a named volume for Redis persistence
docker volume create redis-data

echo "Application resources created successfully!"#!/bin/bash

echo "Preparing app..."

# Build the custom Flask image
docker build -t flask-app .

# Create a network for the containers to communicate
docker network create app-network

# Create a named volume for Redis persistence
docker volume create redis-data

echo "Application resources created successfully!"#!/bin/bash
echo "Preparing app ..."

# Build custom images
docker build -t webapp:latest ./webapp
docker build -t database:latest ./database

# Create network for communication
docker network create app-network 2>/dev/null || true

# Create named volume for persistent storage
docker volume create app-data 2>/dev/null || true

echo "App preparation complete!"
