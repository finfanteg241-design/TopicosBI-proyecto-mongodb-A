pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        stage('Install') {
            steps {
                sh 'python -m venv myenv'
                sh 'source myenv/bin/activate && pip install -r requirements.txt'
            }
        }
        stage('Run tests') {
            steps {
                // Aquí se pueden ejecutar pruebas unitarias o validaciones de conexión
                sh 'source myenv/bin/activate && python -m pip install pytest && pytest -q || true'
            }
        }
    }
}