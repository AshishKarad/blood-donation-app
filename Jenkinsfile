pipeline {
    agent any

    environment {
        IMAGE = "blood-app"
        CONTAINER = "blood-container"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Image') {
            steps {
                sh 'docker build -t $IMAGE .'
            }
        }

        stage('Stop Old Container') {
            steps {
                sh 'docker rm -f $CONTAINER || true'
            }
        }

        stage('Run Container') {
            steps {
                withCredentials([string(credentialsId: 'openai-key', variable: 'OPENAI_API_KEY')]) {
                    sh '''
                    docker run -d \
                    --name $CONTAINER \
                    -p 5000:5000 \
                    -e OPENAI_API_KEY=$OPENAI_API_KEY \
                    $IMAGE
                    '''
                }
            }
        }

        stage('Restart Nginx') {
            steps {
                sh 'sudo systemctl restart nginx'
            }
        }
    }
}
