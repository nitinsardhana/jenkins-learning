pipeline {
    agent any

    stages {
        stage("Checkout") {
            steps {
                echo "Checking out the source code"
                checkout scm
            }
        }

        stage("Build") {
            steps {
                echo "Building the application"
                sh "python3 -m py_compile app/app.py"
            }
        }

        stage("Test") {
            steps {
                echo "Testing the application"
                sh "python3 -m unittest discover -s tests -p test_*.py"
            }
        }
    }
}
