# Price Tracker

A web application for tracking product prices across multiple e-commerce platforms.

## Features

- Web scraping from Amazon and NewEgg
- Price tracking and history
- React frontend with Django REST API backend
- Docker containerization
- CI/CD with GitHub Actions and Jenkins

## Quick Start with Docker

### Prerequisites
- Docker and Docker Compose installed
- Git

### Development Environment

1. Clone the repository:
```bash
git clone <repository-url>
cd price-tracker
```

2. Create environment file:
```bash
cp .env.example .env
# Edit .env with your configuration
```

3. Start the development environment:
```bash
docker-compose up -d
```

4. Access the application:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Database: localhost:5432

### Production Deployment

1. Set environment variables:
```bash
export DB_PASSWORD=your_secure_password
export SECRET_KEY=your_django_secret_key
export DOCKER_REGISTRY=your-registry.com
export API_URL=https://your-domain.com/api
```

2. Deploy with production compose:
```bash
docker-compose -f docker-compose.prod.yml up -d
```

## CI/CD Pipeline Architecture

### 🚀 **Integrated Workflow**
```
GitHub Push → GitHub Actions (Tests) → Jenkins (Build & Deploy) → GitHub Status Update
```

### **GitHub Actions Responsibilities**
- ✅ **Fast Testing**: Unit tests for Django + React
- ✅ **Code Quality**: Linting and validation
- ✅ **Trigger Jenkins**: Pass commit info to Jenkins
- ✅ **Quick Feedback**: Immediate test results

### **Jenkins Responsibilities**
- ✅ **Docker Building**: Multi-stage image builds
- ✅ **Security Scanning**: Trivy vulnerability scans
- ✅ **Registry Push**: Docker Hub/ECR integration
- ✅ **Deployment**: Staging and production environments
- ✅ **Notifications**: Email alerts and GitHub status updates

## Setup CI/CD Integration

### 1. GitHub Repository Secrets
```bash
JENKINS_URL=https://your-jenkins-server.com
JENKINS_TOKEN=your-jenkins-api-token
DOCKER_HUB_USERNAME=your-dockerhub-username
DOCKER_HUB_TOKEN=your-dockerhub-token
```

### 2. Jenkins Configuration
- Install required plugins (GitHub Integration, Docker Pipeline, etc.)
- Create `price-tracker` pipeline job
- Configure credentials for Docker Hub and GitHub
- Set environment variables

### 3. Test Integration
```bash
# Linux/macOS
./scripts/test-integration.sh

# Windows PowerShell
.\scripts\test-integration.ps1
```

**📖 Detailed setup guide**: See [JENKINS_GITHUB_INTEGRATION.md](JENKINS_GITHUB_INTEGRATION.md)

## Development

### Backend (Django)
```bash
# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Start development server
python manage.py runserver
```

### Frontend (React)
```bash
cd frontend
npm install
npm start
```

## Docker Commands

### Build Images
```bash
# Backend
docker build -t price-tracker-backend .

# Frontend
docker build -t price-tracker-frontend ./frontend
```

### Run Containers
```bash
# Development
docker-compose up -d

# Staging
docker-compose -f docker-compose.staging.yml up -d

# Production
docker-compose -f docker-compose.prod.yml up -d
```

## Environment Variables

Create a `.env` file with the following variables:

```env
DB_PASSWORD=your_database_password
SECRET_KEY=your_django_secret_key
DOCKER_REGISTRY=your-registry.com
API_URL=https://your-domain.com/api
DEBUG=False
```

## Testing

```bash
# Backend tests
python manage.py test --settings=pricecheck.test_settings

# Frontend tests
cd frontend && npm test -- --watchAll=false
```

## Benefits of Integration

### ✅ **Efficiency**
- No duplicate testing
- GitHub Actions: Fast feedback (2-3 minutes)
- Jenkins: Heavy lifting (builds, security, deployment)

### ✅ **Cost Optimization**
- GitHub Actions: Free for public repos
- Jenkins: Only runs when needed
- Reduced cloud costs

### ✅ **Best of Both Worlds**
- GitHub Actions: Easy setup, hosted runners
- Jenkins: Advanced features, security scanning

### ✅ **Scalability**
- GitHub Actions: Auto-scaling
- Jenkins: Powerful on-premise resources

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

MIT License
