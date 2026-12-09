pipeline {
    agent any
    options {
        skipDefaultCheckout(true)
        timestamps()
    }
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        stage('Inspect Python') {
            steps {
                sh '''
                    set -eu
                    printf 'User: '; id -un
                    printf 'Workspace: %s\\n' "$WORKSPACE"
                    command -v python3
                    python3 --version
                '''
            }
        }
        stage('Install') {
            steps {
                sh '''
                    set -eu
                    python3 -m venv .venv
                    .venv/bin/python -m pip install --upgrade pip
                    if [ -f requirements.txt ]; then
                        .venv/bin/python -m pip install -r requirements.txt
                    fi
                '''
            }
        }
        stage('Smoke test') {
            steps {
                sh '.venv/bin/python smoke.py'
            }
        }
    }
    post {
        success { echo 'Python pipeline succeeded.' }
        failure { echo 'Python pipeline failed; inspect the stage log.' }
        always { echo "Finished build ${env.BUILD_NUMBER}." }
    }
}