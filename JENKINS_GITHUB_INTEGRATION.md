# Jenkins-GitHub Actions Integration Guide

This guide explains how to set up the integrated CI/CD pipeline where GitHub Actions handles testing and Jenkins handles building, security scanning, and deployment.

## Architecture Overview

```
GitHub Push → GitHub Actions (Tests) → Jenkins (Build & Deploy) → GitHub Status Update
```

### Responsibilities:

**GitHub Actions:**
- ✅ Run unit tests (Django + React)
- ✅ Validate code quality
- ✅ Trigger Jenkins builds
- ✅ Provide fast feedback

**Jenkins:**
- ✅ Build Docker images
- ✅ Security scanning with Trivy
- ✅ Push to Docker registry
- ✅ Deploy to staging/production
- ✅ Send email notifications
- ✅ Update GitHub commit status

## Setup Instructions

### 1. GitHub Repository Secrets

Add these secrets to your GitHub repository:

```bash
# Jenkins Configuration
JENKINS_URL=https://your-jenkins-server.com
JENKINS_TOKEN=your-jenkins-api-token

# Docker Registry (if needed)
DOCKER_HUB_USERNAME=your-dockerhub-username
DOCKER_HUB_TOKEN=your-dockerhub-token
```

### 2. Jenkins Configuration

#### A. Install Required Plugins
- **GitHub Integration**
- **Parameterized Trigger**
- **Docker Pipeline**
- **Email Extension**
- **HTML Publisher**

#### B. Configure Credentials
1. Go to **Manage Jenkins** → **Manage Credentials**
2. Add credentials:
   - **Docker Hub**: `docker-hub-credentials`
   - **GitHub Token**: `github-token` (for status updates)

#### C. Create Jenkins Job
1. Create a new **Pipeline** job named `price-tracker`
2. Configure the job:
   - **Pipeline**: Definition from SCM
   - **SCM**: Git
   - **Repository URL**: Your GitHub repo URL
   - **Branch**: `*/main`
   - **Script Path**: `Jenkinsfile`

#### D. Set Environment Variables
Add these environment variables to the Jenkins job:
```bash
GITHUB_TOKEN=your-github-token
BUILD_USER_EMAIL=your-email@example.com
```

### 3. Jenkins API Token Setup

#### A. Generate Jenkins API Token
1. Go to **User** → **Configure**
2. Click **Add new Token**
3. Generate a token with appropriate permissions
4. Copy the token for GitHub secrets

#### B. Configure Jenkins for Remote Triggers
1. Go to **Manage Jenkins** → **Configure Global Security**
2. Enable **CSRF Protection** but allow API tokens
3. Configure **Job DSL** if needed

### 4. GitHub Webhook (Optional)

For real-time triggers, set up a GitHub webhook:

1. Go to your GitHub repository → **Settings** → **Webhooks**
2. Add webhook:
   - **Payload URL**: `https://your-jenkins-server.com/github-webhook/`
   - **Content type**: `application/json`
   - **Events**: `Just the push event`

## Workflow Explanation

### 1. GitHub Actions Workflow

```yaml
# .github/workflows/ci-cd.yml
jobs:
  test:
    # Runs tests quickly in parallel
    # Uses GitHub's hosted runners
    
  trigger-jenkins:
    # Triggers Jenkins build with parameters
    # Passes commit SHA, branch, and repo info
```

### 2. Jenkins Pipeline

```groovy
// Jenkinsfile
pipeline {
    parameters {
        string(name: 'GITHUB_SHA', description: 'GitHub commit SHA')
        string(name: 'GITHUB_REF', description: 'GitHub branch/ref')
        string(name: 'GITHUB_REPOSITORY', description: 'GitHub repository')
    }
    
    stages {
        stage('Build Docker Images') {
            // Build and tag images
        }
        
        stage('Security Scan') {
            // Run Trivy vulnerability scans
        }
        
        stage('Deploy') {
            // Deploy based on branch
        }
        
        stage('Notify GitHub') {
            // Update commit status
        }
    }
}
```

## Benefits of This Integration

### ✅ **Efficiency**
- No duplicate testing
- GitHub Actions handles fast feedback
- Jenkins handles heavy lifting

### ✅ **Cost Optimization**
- GitHub Actions: Free for public repos
- Jenkins: Only runs when needed
- Reduced cloud costs

### ✅ **Best of Both Worlds**
- GitHub Actions: Easy setup, fast tests
- Jenkins: Advanced features, security scanning

### ✅ **Scalability**
- GitHub Actions scales automatically
- Jenkins can use powerful on-premise resources

## Troubleshooting

### Common Issues

#### 1. Jenkins Build Not Triggered
```bash
# Check GitHub Actions logs
# Verify JENKINS_URL and JENKINS_TOKEN secrets
# Test curl command manually
```

#### 2. Jenkins Can't Access GitHub
```bash
# Verify GitHub token permissions
# Check network connectivity
# Ensure webhook is configured correctly
```

#### 3. Docker Build Failures
```bash
# Check Docker daemon is running
# Verify Docker credentials
# Ensure sufficient disk space
```

### Debug Commands

#### Test Jenkins API
```bash
curl -X GET \
  -H "Authorization: Bearer YOUR_JENKINS_TOKEN" \
  https://your-jenkins-server.com/api/json
```

#### Test GitHub Status Update
```bash
curl -X POST \
  -H "Authorization: token YOUR_GITHUB_TOKEN" \
  -H "Accept: application/vnd.github.v3+json" \
  -d '{"state":"success","context":"test","description":"Test status"}' \
  https://api.github.com/repos/OWNER/REPO/statuses/COMMIT_SHA
```

## Monitoring

### GitHub Actions
- Check Actions tab for test results
- Monitor workflow execution times
- Review test coverage reports

### Jenkins
- Monitor build queue and execution
- Check security scan results
- Review deployment logs
- Monitor email notifications

## Security Considerations

1. **Token Security**: Use least-privilege tokens
2. **Network Security**: Secure Jenkins server
3. **Docker Security**: Scan images before deployment
4. **Access Control**: Limit who can trigger builds

## Performance Optimization

1. **Caching**: Use Docker layer caching
2. **Parallel Execution**: Run independent stages in parallel
3. **Resource Allocation**: Optimize Jenkins resources
4. **Cleanup**: Regular workspace cleanup

## Next Steps

1. Set up the integration following this guide
2. Test with a small change
3. Monitor the first few builds
4. Optimize based on your specific needs
5. Add additional security measures as needed 