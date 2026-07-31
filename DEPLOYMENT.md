# Deployment Guide

This guide covers deploying the Price Tracker application using Docker, CI/CD pipelines, and various environments.

## Prerequisites

- Docker and Docker Compose installed
- Git
- Access to a Docker registry (Docker Hub, AWS ECR, etc.)
- Jenkins server (for Jenkins CI/CD)
- GitHub repository (for GitHub Actions)

## Environment Setup

### 1. Development Environment

```bash
# Clone the repository
git clone <repository-url>
cd price-tracker

# Copy environment template
cp env.example .env

# Edit .env with your configuration
# Set DB_PASSWORD, SECRET_KEY, etc.

# Start development environment
docker-compose up -d --build
```

### 2. Staging Environment

```bash
# Set environment variables
export DB_PASSWORD=staging_password
export DOCKER_REGISTRY=your-registry.com

# Deploy to staging
docker-compose -f docker-compose.staging.yml up -d
```

### 3. Production Environment

```bash
# Set environment variables
export DB_PASSWORD=your_secure_production_password
export SECRET_KEY=your_django_secret_key
export DOCKER_REGISTRY=your-registry.com
export API_URL=https://your-domain.com/api

# Deploy to production
docker-compose -f docker-compose.prod.yml up -d
```

## CI/CD Setup

### GitHub Actions

1. **Set up secrets in your GitHub repository:**
   - `DOCKER_HUB_USERNAME`: Your Docker Hub username
   - `DOCKER_HUB_TOKEN`: Your Docker Hub access token
   - `AWS_ACCESS_KEY_ID`: AWS access key (if using AWS)
   - `AWS_SECRET_ACCESS_KEY`: AWS secret key (if using AWS)

2. **The workflow will automatically:**
   - Run tests on push to main/develop branches
   - Build and push Docker images on main branch
   - Deploy to production on main branch

### Jenkins Setup

1. **Install required Jenkins plugins:**
   - Docker Pipeline
   - Docker plugin
   - Pipeline
   - Git
   - Email Extension

2. **Configure credentials:**
   - Add Docker Hub credentials as `docker-hub-credentials`
   - Configure email settings for notifications

3. **Create a new pipeline job:**
   - Point to your repository
   - Use the provided `Jenkinsfile`

## Docker Registry Setup

### Docker Hub

```bash
# Login to Docker Hub
docker login

# Build and push images
docker build -t your-username/price-tracker-backend:latest .
docker build -t your-username/price-tracker-frontend:latest ./frontend

docker push your-username/price-tracker-backend:latest
docker push your-username/price-tracker-frontend:latest
```

### AWS ECR

```bash
# Login to ECR
aws ecr get-login-password --region us-west-1 | docker login --username AWS --password-stdin your-account.dkr.ecr.us-west-1.amazonaws.com

# Create repositories
aws ecr create-repository --repository-name price-tracker-backend
aws ecr create-repository --repository-name price-tracker-frontend

# Tag and push images
docker tag price-tracker-backend:latest your-account.dkr.ecr.us-west-1.amazonaws.com/price-tracker-backend:latest
docker tag price-tracker-frontend:latest your-account.dkr.ecr.us-west-1.amazonaws.com/price-tracker-frontend:latest

docker push your-account.dkr.ecr.us-west-1.amazonaws.com/price-tracker-backend:latest
docker push your-account.dkr.ecr.us-west-1.amazonaws.com/price-tracker-frontend:latest
```

## SSL Certificate Setup

For production HTTPS:

1. **Generate SSL certificates:**
```bash
mkdir -p nginx/ssl
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout nginx/ssl/key.pem \
  -out nginx/ssl/cert.pem
```

2. **Or use Let's Encrypt:**
```bash
# Install certbot
sudo apt-get install certbot

# Generate certificate
sudo certbot certonly --standalone -d your-domain.com

# Copy certificates
sudo cp /etc/letsencrypt/live/your-domain.com/fullchain.pem nginx/ssl/cert.pem
sudo cp /etc/letsencrypt/live/your-domain.com/privkey.pem nginx/ssl/key.pem
```

## Monitoring and Logging

### Health Checks

```bash
# Check application health
curl http://localhost/health

# Check container status
docker-compose ps

# View logs
docker-compose logs -f
```

### Backup Database

```bash
# Create backup
docker-compose exec db pg_dump -U postgres pricetrackerdb > backup.sql

# Restore backup
docker-compose exec -T db psql -U postgres pricetrackerdb < backup.sql
```

## Troubleshooting

### Common Issues

1. **Port conflicts:**
   - Change ports in docker-compose.yml
   - Check if ports are already in use: `netstat -tulpn | grep :8000`

2. **Database connection issues:**
   - Ensure PostgreSQL is running: `docker-compose ps db`
   - Check logs: `docker-compose logs db`

3. **Build failures:**
   - Clear Docker cache: `docker system prune -a`
   - Rebuild without cache: `docker-compose build --no-cache`

4. **Permission issues:**
   - Ensure Docker has proper permissions
   - Run with sudo if necessary (not recommended for production)

### Performance Optimization

1. **Database optimization:**
   - Add database indexes
   - Configure connection pooling
   - Monitor query performance

2. **Application optimization:**
   - Enable Django caching
   - Use CDN for static files
   - Implement rate limiting

## Security Considerations

1. **Environment variables:**
   - Never commit secrets to version control
   - Use secure secret management
   - Rotate credentials regularly

2. **Network security:**
   - Use internal Docker networks
   - Restrict external access
   - Implement proper firewall rules

3. **Container security:**
   - Run containers as non-root users
   - Keep base images updated
   - Scan images for vulnerabilities

## Scaling

### Horizontal Scaling

```bash
# Scale backend services
docker-compose up -d --scale backend=3

# Use load balancer
docker-compose -f docker-compose.prod.yml up -d --scale backend=3
```

### Vertical Scaling

```bash
# Increase container resources
docker-compose up -d --scale backend=1
# Edit docker-compose.yml to add resource limits
```

## Maintenance

### Regular Tasks

1. **Update dependencies:**
   - Update requirements.txt
   - Update package.json
   - Rebuild images

2. **Database maintenance:**
   - Regular backups
   - Vacuum and analyze
   - Monitor disk usage

3. **Log rotation:**
   - Configure log rotation
   - Archive old logs
   - Monitor log sizes

### Rollback Procedures

```bash
# Rollback to previous version
docker-compose down
docker-compose up -d --scale backend=1

# Or use specific image tag
docker-compose -f docker-compose.prod.yml up -d --scale backend=1
``` 