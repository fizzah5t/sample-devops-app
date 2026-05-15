pipeline {
    agent any

    stages {

        stage('Build') {
            steps {
                sh 'docker build -t flask-app .'
            }
        }

        stage('Unit Test') {
            steps {
                sh 'docker run --rm flask-app pytest test_app.py -v'
            }
        }

        stage('Deploy Container') {
            steps {
                sh 'docker rm -f flask-container || true'
                sh 'docker run -d -p 5000:5000 --name flask-container flask-app'
            }
        }

        stage('Selenium Test') {
            steps {
                dir('selenium') {
                    sh 'docker build -t selenium-test .'
                    sh 'docker run --network="host" selenium-test'
                }
            }
        }
    }
}