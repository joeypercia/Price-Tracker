pipeline {
    agent any
    
    environment {
        DOCKER_IMAGE_BACKEND = 'price-tracker-backend'
        DOCKER_IMAGE_FRONTEND = 'price-tracker-frontend'
        DOCKER_TAG = "${env.BUILD_NUMBER}"
        GITHUB_SHA = "${params.GITHUB_SHA ?: ''}"
        GITHUB_REF = "${params.GITHUB_REF ?: ''}"
        GITHUB_REPOSITORY = "${params.GITHUB_REPOSITORY ?: ''}"
    }
    
    parameters {
        string(name: 'GITHUB_SHA', defaultValue: '', description: 'GitHub commit SHA')
        string(name: 'GITHUB_REF', defaultValue: '', description: 'GitHub branch/ref')
        string(name: 'GITHUB_REPOSITORY', defaultValue: '', description: 'GitHub repository')
    }
    
    stages {
        stage('Checkout') {
            steps {
                checkout scm
                script {
                    if (params.GITHUB_SHA) {
                        sh "git checkout ${params.GITHUB_SHA}"
                    }
                }
            }
        }
        
        stage('Build Docker Images') {
            steps {
                script {
                    docker.build("${DOCKER_IMAGE_BACKEND}:${DOCKER_TAG}")
                    docker.build("${DOCKER_IMAGE_FRONTEND}:${DOCKER_TAG}", "./frontend")
                }
            }
        }
        
        stage('Security Scan') {
            steps {
                sh '''
                    # Run security scans
                    docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
                        aquasec/trivy image ${DOCKER_IMAGE_BACKEND}:${DOCKER_TAG}
                    docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
                        aquasec/trivy image ${DOCKER_IMAGE_FRONTEND}:${DOCKER_TAG}
                '''
            }
        }
        
        stage('Push to Registry') {
            when {
                anyOf {
                    branch 'main'
                    expression { params.GITHUB_REF == 'refs/heads/main' }
                }
            }
            steps {
                script {
                    docker.withRegistry('https://registry.hub.docker.com', 'docker-hub-credentials') {
                        docker.image("${DOCKER_IMAGE_BACKEND}:${DOCKER_TAG}").push()
                        docker.image("${DOCKER_IMAGE_FRONTEND}:${DOCKER_TAG}").push()
                        docker.image("${DOCKER_IMAGE_BACKEND}:${DOCKER_TAG}").push('latest')
                        docker.image("${DOCKER_IMAGE_FRONTEND}:${DOCKER_TAG}").push('latest')
                    }
                }
            }
        }
        
        stage('Deploy to Staging') {
            when {
                anyOf {
                    branch 'develop'
                    expression { params.GITHUB_REF == 'refs/heads/develop' }
                }
            }
            steps {
                sh '''
                    # Deploy to staging environment
                    docker-compose -f docker-compose.staging.yml up -d
                '''
            }
        }
        
        stage('Deploy to Production') {
            when {
                anyOf {
                    branch 'main'
                    expression { params.GITHUB_REF == 'refs/heads/main' }
                }
            }
            steps {
                sh '''
                    # Deploy to production environment
                    docker-compose -f docker-compose.prod.yml up -d
                '''
            }
        }
        
        stage('Notify GitHub') {
            steps {
                script {
                    def status = currentBuild.result == 'SUCCESS' ? 'success' : 'failure'
                    def context = 'jenkins/price-tracker'
                    def description = "Jenkins build #${env.BUILD_NUMBER} ${status}"
                    
                    sh """
                        curl -X POST \
                          -H "Authorization: token ${env.GITHUB_TOKEN}" \
                          -H "Accept: application/vnd.github.v3+json" \
                          -d '{"state":"${status}","context":"${context}","description":"${description}"}' \
                          https://api.github.com/repos/${params.GITHUB_REPOSITORY}/statuses/${params.GITHUB_SHA}
                    """
                }
            }
        }
    }
    
    post {
        always {
            cleanWs()
        }
        success {
            emailext (
                subject: "Pipeline Successful: ${currentBuild.fullDisplayName}",
                body: "Pipeline ${currentBuild.fullDisplayName} completed successfully. Triggered by GitHub Actions.",
                to: "${env.BUILD_USER_EMAIL}"
            )
        }
        failure {
            emailext (
                subject: "Pipeline Failed: ${currentBuild.fullDisplayName}",
                body: "Pipeline ${currentBuild.fullDisplayName} failed. Please check the console output.",
                to: "${env.BUILD_USER_EMAIL}"
            )
        }
    }
} 