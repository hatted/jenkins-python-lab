pipeline {
    agent any
    options {
        skipDefaultCheckout(true)
        timestamps()
    }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Setup') {
            steps {
                sh '''
                    set -eu
                    /opt/homebrew/opt/python@3.15/bin/python3.15 --version
                    /opt/homebrew/opt/python@3.15/bin/python3.15 -m venv --clear .venv
                    .venv/bin/python --version
                    .venv/bin/python -m pip install --upgrade pip
                    .venv/bin/python -m pip install -e '.[dev]'
                '''
            }
        }
        stage('Lint') {
            steps {
                sh '''
                    set -eu
                    .venv/bin/python -m ruff check .
                    .venv/bin/python -m ruff format --check .
                '''
            }
        }
        stage('Test') {
            steps {
                sh '''
                    set -eu
                    mkdir -p reports
                    .venv/bin/python -m pytest \\
                      --junitxml=reports/junit.xml \\
                      --cov=app \\
                      --cov-report=term-missing \\
                      --cov-report=html:reports/coverage
                '''
            }
        }
        stage('Build wheel') {
            steps {
                sh '''
                    set -eu
                    .venv/bin/python -m build --wheel --outdir dist
                    ls -lh dist
                '''
                archiveArtifacts artifacts: 'dist/*.whl', fingerprint: true
            }
        }
    }
    post {
        always {
            junit testResults: 'reports/junit.xml', allowEmptyResults: true
            archiveArtifacts artifacts: 'reports/**', allowEmptyArchive: true
        }
        success { echo 'Quality gates passed.' }
        failure { echo 'A quality gate failed; open its stage log.' }
    }
}