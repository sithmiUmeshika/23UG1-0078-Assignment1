#!/bin/bash

echo "Running app..."

# Start Redis container with persistent volume
docker run -d \
  --name redis \
  --network app-network \
  -v redis-data:/data \
  -p 6379:6379 \
  --restart unless-stopped \
  redis:7-alpine redis-server --appendonly yes

# Start Flask app container
docker run -d \
  --name flask-app \
  --network app-network \
  -e REDIS_HOST=redis \
  -e REDIS_PORT=6379 \
  -p 5000:5000 \
  --restart unless-stopped \
  flask-app

echo "The app is available at http://localhost:5000"#!/bin/bash

echo "Running app..."

# Start Redis container with persistent volume
docker run -d \
  --name redis \
  --network app-network \
  -v redis-data:/data \
  -p 6379:6379 \
  --restart unless-stopped \
  redis:7-alpine redis-server --appendonly yes

# Start Flask app container
docker run -d \
  --name flask-app \
  --network app-network \
  -e REDIS_HOST=redis \
  -e REDIS_PORT=6379 \
  -p 5000:5000 \
  --restart unless-stopped \
  flask-app

echo "The app is available at http://localhost:5000"#!/bin/bash

echo "Running app..."

# Start Redis container with persistent volume
docker run -d \
  --name redis \
  --network app-network \
  -v redis-data:/data \
  -p 6379:6379 \
  --restart unless-stopped \
  redis:7-alpine redis-server --appendonly yes

# Start Flask app container
docker run -d \
  --name flask-app \
  --network app-network \
  -e REDIS_HOST=redis \
  -e REDIS_PORT=6379 \
  -p 5000:5000 \
  --restart unless-stopped \
  flask-app

echo "The app is available at http://localhost:5000"#!/bin/bash
echo "Running app ..."

# Start database service on port 8080
docker run -d --name app-database --network app-network --restart unless-stopped -p 8080:8080 -v app-data:/data database:latest

# Wait for database to start
sleep 3

# Start web application on port 5000
docker run -d --name app-web --network app-network --restart unless-stopped -p 5000:5000 webapp:latest

echo "The app is available at http://localhost:5000"
#!/bin/bash
echo "Running app ..."

# Start database service on port 8080
docker run -d \
  --name app-database \
  --network app-network \
  --restart unless-stopped \
  -p 8080:8080 \
  -v app-data:/data \
  database:latest

# Wait for database to start
sleep 3

# Start web application on port 5000
docker run -d \
  --name app-web \
  --network app-network \
  --restart unless-stopped \
  -p 5000:5000 \
  webapp:latest

echo "The app is available at http://localhost:5000"
