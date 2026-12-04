
pipeline {
    agent any

    stages {
        stage('Checkout Verification') {
            steps {
                echo 'SecureGate: Checking out source code'
                sh 'git rev-parse --short HEAD'
            }
        }

        stage('Application File Check') {
            steps {
                echo 'Checking Employee Portal files'
                sh '''
                    test -f app.py
                    test -f requirements.txt
                    test -f Dockerfile
                    echo "All required application files are present."
                '''
            }
        }

        stage('Secret Scanning - Gitleaks') {
            steps {
                echo 'Scanning repository for exposed secrets'
                sh 'gitleaks git --redact --no-banner .'
            }
        }

        stage('Pipeline Complete') {
            steps {
                echo 'SecureGate CI pipeline completed successfully!'
            }
        }
    }
}
