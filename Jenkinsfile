pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Security Verification') {
            steps {
                sh 'bash scripts/config-verify.sh'
            }
        }

        stage('Archive Reports') {
            steps {
                archiveArtifacts(
                    artifacts: 'reports/configsentinel/*',
                    fingerprint: true
                )
            }
        }
    }

    post {
        success {
            echo 'ConfigSentinel security gate passed'
        }

        failure {
            echo 'Security verification failed'
        }
    }
}
