pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                sh 'python3 -m py_compile app.py test_app.py'
            }
        }
        stage('Test') {
            steps {
                sh 'python3 -m unittest test_app.py'
            }
        }
        stage('Analyze') {
            steps {
                script {
                    def scannerHome = tool 'SonarScanner'
                    withSonarQubeEnv('SonarQube') {
                        sh "${scannerHome}/bin/sonar-scanner"
                    }
                }
            }
        }
        stage('Deploy') {
            steps {
                sh '''
                    pkill -f "python3 app.py" || true
                    nohup python3 app.py > app.log 2>&1 &
                    sleep 3
                    curl -s "http://localhost:5000/hello?name=usuario"
                '''
            }
        }
        stage('Security Test') {
            steps {
                dependencyCheck additionalArguments: '--scan ./ --format HTML', odcInstallation: 'DependencyCheck'
                sh '''
                    docker rm -f zap-scan || true
                    docker run --name zap-scan --network devsecops-net ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t "http://jenkins:5000/hello?name=test" -r zap_report.html -I
                    docker cp zap-scan:/zap/wrk/zap_report.html ./zap_report.html
                    docker rm -f zap-scan
                '''
                archiveArtifacts artifacts: 'zap_report.html, dependency-check-report.html', allowEmptyArchive: true
            }
        }
    }
}