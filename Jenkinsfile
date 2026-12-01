// Declarative Jenkins pipeline: the same quality gates as .github/workflows/ci.yml.
// Assumes a Linux build agent with Python 3.12 on the PATH.
pipeline {
    agent any

    options {
        timestamps()
        timeout(time: 15, unit: 'MINUTES')
        buildDiscarder(logRotator(numToKeepStr: '20'))
    }

    environment {
        VENV = "${WORKSPACE}/.venv"
        PIP_DISABLE_PIP_VERSION_CHECK = '1'
    }

    stages {
        stage('Set up environment') {
            steps {
                sh '''
                    python3.12 -m venv "$VENV"
                    . "$VENV/bin/activate"
                    pip install --upgrade pip
                    pip install -e ".[dev]"
                '''
            }
        }

        stage('Lint') {
            steps {
                sh '. "$VENV/bin/activate" && ruff check . && ruff format --check .'
            }
        }

        stage('Type check') {
            steps {
                sh '. "$VENV/bin/activate" && mypy'
            }
        }

        stage('Test') {
            steps {
                sh '. "$VENV/bin/activate" && pytest --cov --cov-report=xml --junitxml=test-results.xml'
            }
        }

        stage('Build package') {
            when { branch 'main' }
            steps {
                sh '''
                    . "$VENV/bin/activate"
                    pip install build
                    python -m build
                '''
                archiveArtifacts artifacts: 'dist/*', fingerprint: true
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'test-results.xml'
        }
        cleanup {
            cleanWs()
        }
    }
}
