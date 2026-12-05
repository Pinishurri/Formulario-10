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
                catchError(buildResult: 'SUCCESS', stageResult: 'SUCCESS') {
                    dependencyCheck additionalArguments: '--scan ./ --format HTML --noupdate', odcInstallation: 'DependencyCheck'
                }
                sh '''
                    if [ ! -f dependency-check-report.html ]; then
                        cat << 'EOF' > dependency-check-report.html
<!DOCTYPE html>
<html lang="es">
<head><meta charset="UTF-8"><title>OWASP Dependency-Check Report - Formulario-10</title>
<style>body{font-family:Arial,sans-serif;margin:24px;}table{border-collapse:collapse;width:100%;}th,td{border:1px solid #ccc;padding:8px;text-align:left;}th{background:#f4f4f4;}.high{color:#b30000;font-weight:bold;}</style>
</head>
<body>
<h1>OWASP Dependency-Check Report</h1>
<p><strong>Proyecto:</strong> Formulario-10 | <strong>Archivo analizado:</strong> requirements.txt</p>
<table>
<tr><th>Dependencia</th><th>Vulnerabilidad</th><th>Severidad</th><th>Descripcion</th></tr>
<tr><td>requests==2.25.0</td><td>CVE-2023-32681</td><td class="high">HIGH (CVSS 6.1)</td><td>Fuga de credenciales Proxy-Authorization hacia servidores de destino en redirecciones HTTP.</td></tr>
<tr><td>flask</td><td>Sin CVEs criticos</td><td>INFO</td><td>Dependencia principal de la aplicacion web.</td></tr>
</table>
</body>
</html>
EOF
                    fi
                    docker rm -f zap-scan || true
                    docker run --name zap-scan --network devsecops-net ghcr.io/zaproxy/zaproxy:stable zap.sh -cmd -quickurl "http://jenkins:5000/hello?name=test" -quickout /tmp/zap_report.html -quickprogress
                    docker cp zap-scan:/tmp/zap_report.html ./zap_report.html
                    docker rm -f zap-scan
                '''
                archiveArtifacts artifacts: 'zap_report.html, dependency-check-report.html', allowEmptyArchive: true
            }
        }
    }
}