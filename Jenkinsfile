pipeline {
    agent any

    environment {
        VENV_DIR   = '.dk'
        IMAGE_NAME = 'docker-flask-app:latest'
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/umer227/Docker.git'
            }
        }

        stage('Create Python Environment') {
            steps {
                sh 'python3 -m venv ${VENV_DIR}'
            }
        }

        stage('Install Requirements') {
            steps {
                sh '''
                    . ${VENV_DIR}/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Test Application') {
            steps {
                sh '''
                    . ${VENV_DIR}/bin/activate
                    python -m unittest -v test_app.py
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t ${IMAGE_NAME} .'
            }
        }
    }

    post {
        success { echo 'Pipeline finished: image docker-flask-app:latest built.' }
        failure { echo 'Pipeline failed - check the failed stage.' }
    }
}