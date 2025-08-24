# Docker Web Application - 23ug1-0078

## Deployment Requirements
- Docker Engine (version 20.10.0 or higher)
- Docker Compose (optional, for docker-compose.yaml)

## Application Description
This is a simple web application that counts page visits. It consists of:
1. A Python Flask web service that serves a web page
2. A Redis database that stores the visit count

## Network and Volume Details
- Network: `app-network` (bridge network for container communication)
- Volume: `redis-data` (persistent storage for Redis data)

## Container Configuration
- **flask-app**: Custom Python Flask application, exposed on port 5000
- **redis**: Official Redis image with persistence enabled, exposed on port 6379

## Container List
1. flask-app: Web frontend service
2. redis: Database service with persistent storage

## Instructions

### Using the scripts:
1. Prepare the application:
   ```bash
   chmod +x *.sh
   ./prepare-app.sh# Docker Multi-Service Web Application
**Student Registration Number: 23ug1-0078**

## Deployment Requirements
- Docker (version 20.0+)
- Ubuntu 18.04+ or similar Linux distribution
- Minimum 2GB RAM
- Ports 5000 and 8080 available

## Application Description
A multi-service web application demonstrating:
- **Two separate services** running in different containers
- **Service communication** between containers
- **Persistent data storage** using named volumes
- **Custom network** for inter-container communication
- **Restart policies** for high availability

## Network and Volume Details
- **Network**: `app-network` - Custom bridge network enabling service communication
- **Volume**: `app-data` - Named volume mounted at `/data` for persistent JSON data storage

## Container Configuration
### Service 1: Web Application (app-web)
- **Port**: 5000 (exposed to host)
- **Network**: app-network
- **Restart Policy**: unless-stopped
- **Function**: Serves web interface and handles user requests

### Service 2: Database Service (app-database)
- **Port**: 8080 (exposed to host for debugging)
- **Network**: app-network
- **Volume**: app-data mounted at /data
- **Restart Policy**: unless-stopped
- **Function**: Stores and retrieves task data persistently

## Container List
1. **app-web**: Flask web server (Port 5000)
2. **app-database**: Data storage service (Port 8080)

## Service Communication
- Web service communicates with database service via HTTP requests
- Services discover each other using container names as hostnames
- All communication happens through the custom `app-network`

## Instructions

### Prepare the application:
```bash
./prepare-app.sh
