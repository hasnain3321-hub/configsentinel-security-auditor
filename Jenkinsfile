pipeline {
    agent any

    options {
        skipDefaultCheckout(false)
    }

    stages {
        stage('Security Verification') {
            steps {
                sh 'mkdir -p reports/configsentinel && bash scripts/config-verify.sh'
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
