# Jenkins Setup and GitHub Secrets Configuration Guide

This guide walks you through setting up Jenkins server and configuring GitHub secrets for the integrated CI/CD pipeline.

## 🚀 **Step 1: Set Up Jenkins Server**

### **Option A: Local Jenkins (Recommended for Development)**

#### **Using the Setup Script**

**Linux/macOS:**
```bash
# Make script executable
chmod +x scripts/setup-jenkins.sh

# Run setup script
./scripts/setup-jenkins.sh
```

**Windows PowerShell:**
```powershell
# Run setup script
.\scripts\setup-jenkins.ps1
```

#### **Manual Setup (Alternative)**

If you prefer manual setup:

```bash
# Create Jenkins data directory
mkdir jenkins-data

# Start Jenkins container
docker run -d \
    --name jenkins-server \
    --restart unless-stopped \
    -p 8080:8080 \
    -p 50000:50000 \
    -v ./jenkins-data:/var/jenkins_home \
    -v /var/run/docker.sock:/var/run/docker.sock \
    jenkins/jenkins:lts-jdk17
```

### **Option B: Cloud Jenkins (Production)**

For production environments, consider:
- **AWS EC2** with Jenkins
- **Google Cloud Compute Engine**
- **Azure Virtual Machine**
- **Managed Jenkins services** (CloudBees, etc.)

## 🔧 **Step 2: Configure Jenkins**

### **2.1 Initial Setup**

1. **Access Jenkins**: Open `http://localhost:8080` in your browser
2. **Unlock Jenkins**: Use the initial admin password (shown by setup script)
3. **Install Plugins**: Choose "Install suggested plugins"
4. **Create Admin User**: Set up your admin account

### **2.2 Install Required Plugins**

Go to **Manage Jenkins** → **Manage Plugins** → **Available** and install:

- ✅ **GitHub Integration**
- ✅ **Docker Pipeline**
- ✅ **Email Extension Plugin**
- ✅ **HTML Publisher Plugin**
- ✅ **Parameterized Trigger Plugin**
- ✅ **Pipeline: GitHub**
- ✅ **Credentials Plugin**

### **2.3 Configure Credentials**

Go to **Manage Jenkins** → **Manage Credentials** → **System** → **Global credentials**:

#### **A. Docker Hub Credentials**
1. Click **Add Credentials**
2. **Kind**: Username with password
3. **Scope**: Global
4. **ID**: `docker-hub-credentials`
5. **Username**: Your Docker Hub username
6. **Password**: Your Docker Hub access token
7. **Description**: Docker Hub credentials

#### **B. GitHub Token**
1. Click **Add Credentials**
2. **Kind**: Secret text
3. **Scope**: Global
4. **ID**: `github-token`
5. **Secret**: Your GitHub personal access token
6. **Description**: GitHub token for status updates

### **2.4 Create Jenkins Job**

1. **Create New Job**: Click "New Item"
2. **Job Name**: `price-tracker`
3. **Job Type**: Pipeline
4. **Click OK**

#### **Configure the Job:**

**General Settings:**
- ✅ **Discard old builds**: Keep only the last 10 builds
- ✅ **This project is parameterized**: Add these parameters:
  - `GITHUB_SHA` (String parameter)
  - `GITHUB_REF` (String parameter)  
  - `GITHUB_REPOSITORY` (String parameter)

**Pipeline Configuration:**
- **Definition**: Pipeline script from SCM
- **SCM**: Git
- **Repository URL**: `https://github.com/YOUR_USERNAME/price-tracker.git`
- **Branch**: `*/main`
- **Script Path**: `Jenkinsfile`

**Build Triggers:**
- ✅ **GitHub hook trigger for GITScm polling** (optional)

### **2.5 Set Environment Variables**

Go to **Manage Jenkins** → **Configure System** → **Global properties**:

Add these environment variables:
```bash
GITHUB_TOKEN=your-github-token
BUILD_USER_EMAIL=your-email@example.com
```

## 🔐 **Step 3: Configure GitHub Secrets**

### **3.1 Generate GitHub Personal Access Token**

1. Go to **GitHub** → **Settings** → **Developer settings** → **Personal access tokens**
2. Click **Generate new token** → **Generate new token (classic)**
3. **Note**: `price-tracker-jenkins-integration`
4. **Expiration**: Choose appropriate expiration
5. **Scopes**: Select:
   - ✅ `repo` (Full control of private repositories)
   - ✅ `admin:repo_hook` (Full control of repository hooks)
6. Click **Generate token**
7. **Copy the token** (you won't see it again!)

### **3.2 Generate Jenkins API Token**

1. Go to **Jenkins** → **User** → **Configure**
2. Click **Add new Token** → **Generate**
3. **Token name**: `github-actions-trigger`
4. Click **Generate**
5. **Copy the token**

### **3.3 Add GitHub Repository Secrets**

Go to your GitHub repository → **Settings** → **Secrets and variables** → **Actions**:

Add these secrets:

#### **Required Secrets:**
```bash
JENKINS_URL=https://your-jenkins-server.com
JENKINS_TOKEN=your-jenkins-api-token
```

#### **Optional Secrets (for Docker Hub):**
```bash
DOCKER_HUB_USERNAME=your-dockerhub-username
DOCKER_HUB_TOKEN=your-dockerhub-access-token
```

### **3.4 Configure Jenkins for Remote Access**

If using local Jenkins, you'll need to expose it:

#### **Option A: ngrok (Recommended for Testing)**
```bash
# Install ngrok
# Download from https://ngrok.com/

# Expose Jenkins
ngrok http 8080

# Use the ngrok URL as JENKINS_URL
# Example: https://abc123.ngrok.io
```

#### **Option B: Port Forwarding**
```bash
# If using SSH to a remote server
ssh -L 8080:localhost:8080 user@your-server.com
```

## 🧪 **Step 4: Test the Integration**

### **4.1 Test Jenkins Setup**

Run the test script:

**Linux/macOS:**
```bash
chmod +x scripts/test-integration.sh
./scripts/test-integration.sh
```

**Windows PowerShell:**
```powershell
.\scripts\test-integration.ps1
```

### **4.2 Test GitHub Actions Trigger**

1. Make a small change to your code
2. Push to the `main` or `develop` branch
3. Check GitHub Actions tab
4. Verify Jenkins build is triggered
5. Check Jenkins dashboard for build status

## 🔍 **Step 5: Verify Configuration**

### **5.1 Check Jenkins Job**

1. Go to Jenkins dashboard
2. Click on `price-tracker` job
3. Verify the job exists and is configured correctly
4. Check that parameters are defined

### **5.2 Check GitHub Actions**

1. Go to your GitHub repository
2. Click **Actions** tab
3. Verify workflows are running
4. Check that Jenkins is being triggered

### **5.3 Test Manual Trigger**

1. Go to Jenkins dashboard
2. Click on `price-tracker` job
3. Click **Build with Parameters**
4. Fill in the parameters:
   - `GITHUB_SHA`: `test-sha`
   - `GITHUB_REF`: `refs/heads/main`
   - `GITHUB_REPOSITORY`: `your-username/price-tracker`
5. Click **Build**
6. Monitor the build progress

## 🚨 **Troubleshooting**

### **Common Issues**

#### **1. Jenkins Not Accessible**
```bash
# Check if Jenkins is running
docker ps | grep jenkins

# Check Jenkins logs
docker logs jenkins-server

# Restart Jenkins if needed
docker restart jenkins-server
```

#### **2. GitHub Actions Can't Trigger Jenkins**
```bash
# Check JENKINS_URL and JENKINS_TOKEN secrets
# Verify Jenkins is accessible from GitHub Actions
# Test with curl command manually
```

#### **3. Docker Build Failures**
```bash
# Check Docker daemon
docker info

# Verify Docker credentials
docker login

# Check disk space
df -h
```

#### **4. GitHub Status Updates Not Working**
```bash
# Verify GitHub token permissions
# Check network connectivity
# Ensure webhook is configured correctly
```

### **Debug Commands**

#### **Test Jenkins API**
```bash
curl -X GET \
  -H "Authorization: Bearer YOUR_JENKINS_TOKEN" \
  https://your-jenkins-server.com/api/json
```

#### **Test GitHub Status Update**
```bash
curl -X POST \
  -H "Authorization: token YOUR_GITHUB_TOKEN" \
  -H "Accept: application/vnd.github.v3+json" \
  -d '{"state":"success","context":"test","description":"Test status"}' \
  https://api.github.com/repos/OWNER/REPO/statuses/COMMIT_SHA
```

## 📊 **Monitoring**

### **Jenkins Monitoring**
- **Build Queue**: Monitor build queue length
- **Build History**: Review build success/failure rates
- **Security Scans**: Check Trivy scan results
- **Email Notifications**: Verify email delivery

### **GitHub Actions Monitoring**
- **Workflow Runs**: Check execution times
- **Test Results**: Monitor test pass/fail rates
- **Trigger Success**: Verify Jenkins triggers

## 🔒 **Security Best Practices**

1. **Use HTTPS**: Always use HTTPS for Jenkins URLs
2. **Token Security**: Use least-privilege tokens
3. **Network Security**: Secure Jenkins server with firewall
4. **Access Control**: Limit who can trigger builds
5. **Regular Updates**: Keep Jenkins and plugins updated

## 🎯 **Next Steps**

1. ✅ Set up Jenkins server
2. ✅ Configure GitHub secrets
3. ✅ Test the integration
4. 🔄 Monitor the first few builds
5. 🔄 Optimize based on your needs
6. 🔄 Add additional security measures

## 📞 **Support**

If you encounter issues:

1. **Check logs**: Jenkins and GitHub Actions logs
2. **Verify configuration**: All secrets and settings
3. **Test manually**: Use the test scripts
4. **Review documentation**: Check the integration guide

---

**🎉 Congratulations!** Your Jenkins-GitHub Actions integration is now set up and ready to use! 