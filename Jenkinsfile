pipeline {
    agent any
    stages {
        stage('Build Image') {
            steps {
                sh 'docker build -t monitor-app:v1 .'
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker stop my-monitor || true'
                sh 'docker rm my-monitor || true'
                sh 'docker run -d --name my-monitor -p 5001:5001 monitor-app:v1'
            }
        }
    }
}
