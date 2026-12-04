pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo 'Compilando codigo'
                sh 'python3 -m py_compile app.py test_app.py'
            }
        }
        stage('Test') {
            steps {
                echo 'Ejecutando tests'
                sh 'python3 -m unittest test_app.py'
            }
        }
        stage('Deploy') {
            steps {
                echo 'Desplegando app'
                sh '''
                    pkill -f "python3 app.py" || true
                    nohup python3 app.py > app.log 2>&1 &
                    sleep 2
                    curl -s "http://localhost:5000/hello?name=usuario"
                '''
            }
        }
    }
}