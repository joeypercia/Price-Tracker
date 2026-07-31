# 🚀 Jenkins & GitHub Secrets Setup Checklist

## ✅ **Step 1: Jenkins Server Setup (COMPLETED)**

- ✅ Docker Desktop is running
- ✅ Jenkins container is started
- ✅ Jenkins is accessible at: **http://localhost:8080**
- ✅ Initial admin password: **6f7f648348214b77b59de933730c37c2**

## 🔧 **Step 2: Configure Jenkins (DO THIS NOW)**

### **2.1 Initial Jenkins Setup**
1. **Open Jenkins**: Go to http://localhost:8080
2. **Unlock Jenkins**: Use password: `6f7f648348214b77b59de933730c37c2`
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

### **2.5 Set Environment Variables**
Go to **Manage Jenkins** → **Configure System** → **Global properties**:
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

## 🌐 **Step 4: Expose Jenkins for GitHub Access**

Since you're using local Jenkins, you need to expose it:

### **Option A: ngrok (Recommended for Testing)**
1. Download ngrok from https://ngrok.com/
2. Install and authenticate
3. Run: `ngrok http 8080`
4. Use the ngrok URL as `JENKINS_URL` in GitHub secrets
   - Example: `https://abc123.ngrok.io`

### **Option B: Port Forwarding**
If you have a remote server:
```bash
ssh -L 8080:localhost:8080 user@your-server.com
```

## 🧪 **Step 5: Test the Integration**

### **5.1 Test Jenkins Setup**
Run the test script:
```powershell
.\scripts\test-integration.ps1
```

### **5.2 Test GitHub Actions Trigger**
1. Make a small change to your code
2. Push to the `main` or `develop` branch
3. Check GitHub Actions tab
4. Verify Jenkins build is triggered
5. Check Jenkins dashboard for build status

## 🔍 **Step 6: Verify Configuration**

### **6.1 Check Jenkins Job**
1. Go to Jenkins dashboard
2. Click on `price-tracker` job
3. Verify the job exists and is configured correctly
4. Check that parameters are defined

### **6.2 Check GitHub Actions**
1. Go to your GitHub repository
2. Click **Actions** tab
3. Verify workflows are running
4. Check that Jenkins is being triggered

## 📋 **Quick Reference**

### **Jenkins Access:**
- **URL**: http://localhost:8080
- **Admin Password**: `6f7f648348214b77b59de933730c37c2`

### **Required GitHub Secrets:**
- `JENKINS_URL`: Your Jenkins server URL
- `JENKINS_TOKEN`: Jenkins API token

### **Required Jenkins Credentials:**
- `docker-hub-credentials`: Docker Hub username/password
- `github-token`: GitHub personal access token

## 🚨 **Troubleshooting**

### **Common Issues:**
1. **Jenkins not accessible**: Check Docker container is running
2. **GitHub can't trigger Jenkins**: Verify JENKINS_URL and JENKINS_TOKEN
3. **Docker build failures**: Check Docker credentials and disk space
4. **GitHub status updates not working**: Verify GitHub token permissions

### **Debug Commands:**
```bash
# Check Jenkins container
docker ps | findstr jenkins

# Check Jenkins logs
docker logs jenkins-server

# Test Jenkins API
curl -X GET -H "Authorization: Bearer YOUR_JENKINS_TOKEN" http://localhost:8080/api/json
```

---

**🎯 Next Steps:**
1. ✅ Complete Jenkins configuration (Steps 2.1-2.5)
2. ✅ Generate and configure GitHub secrets (Steps 3.1-3.3)
3. ✅ Expose Jenkins for remote access (Step 4)
4. ✅ Test the integration (Step 5)
5. ✅ Verify everything works (Step 6)

**📞 Need Help?**
- Check the detailed guide: `JENKINS_SETUP_GUIDE.md`
- Run test scripts: `.\scripts\test-integration.ps1`
- Review troubleshooting section in the setup guide 