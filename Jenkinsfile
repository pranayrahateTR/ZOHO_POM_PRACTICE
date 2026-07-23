pipeline {
    agent any

    environment {
        // Python virtual environment path
        VENV_PATH = "${WORKSPACE}/.venv"
        PYTHON_BIN = "${VENV_PATH}/Scripts/python.exe"
        PIP_BIN = "${VENV_PATH}/Scripts/pip.exe"
        PYTEST_BIN = "${VENV_PATH}/Scripts/pytest.exe"
        // Test configuration
        HEADLESS_MODE = "${params.HEADLESS}"
        BROWSER_TYPE = "${params.BROWSER}"
    }

    parameters {
        choice(name: 'BROWSER', choices: ['edge', 'chromium', 'firefox'], description: 'Select browser for test execution')
        choice(name: 'TEST_ENV', choices: ['staging', 'production', 'dev'], description: 'Select test environment')
        string(name: 'TEST_PATH', defaultValue: 'testcases/', description: 'Path to tests (e.g., testcases/ or testcases/logintest.py)')
        booleanParam(name: 'HEADLESS', defaultValue: false, description: 'Run tests in headless mode')
    }

    options {
        buildDiscarder(logRotator(numToKeepStr: '10', artifactNumToKeepStr: '10'))
        timestamps()
        timeout(time: 1, unit: 'HOURS')
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out code from repository...'
                checkout scm
            }
        }

        stage('Setup Python Environment') {
            steps {
                echo 'Setting up Python virtual environment...'
                bat '''
                    if exist .venv rmdir /s /q .venv
                    python -m venv .venv
                    %PYTHON_BIN% -m pip install --upgrade pip
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Installing project dependencies...'
                bat '''
                    %PIP_BIN% install -r requirements.txt
                    %PIP_BIN% install allure-pytest pytest-html
                '''
            }
        }

        stage('Install Playwright Browsers') {
            steps {
                echo 'Installing Playwright browsers...'
                bat '''
                    %PYTHON_BIN% -m playwright install
                    %PYTHON_BIN% -m playwright install-deps
                '''
            }
        }

        stage('Run Tests') {
            steps {
                echo "Running tests on ${params.BROWSER} browser in ${params.TEST_ENV} environment..."
                bat """
                    %PYTEST_BIN% %TEST_PATH% ^
                        -v ^
                        --tb=short ^
                        --alluredir=allure-results ^
                        --junit-xml=test-results.xml ^
                        --html=report.html ^
                        --self-contained-html
                """
            }
        }

        stage('Generate Allure Report') {
            steps {
                echo 'Generating Allure report...'
                script {
                    allure([
                        includeProperties: false,
                        jdk: '',
                        properties: [],
                        reportBuildPolicy: 'ALWAYS',
                        results: [[path: 'allure-results']]
                    ])
                }
            }
        }
    }

    post {
        always {
            echo 'Archiving test results and screenshots...'

            // Archive test results
            junit allowEmptyResults: true, testResults: 'test-results.xml'

            // Archive HTML report
            publishHTML([
                allowMissing: true,
                alwaysLinkToLastBuild: true,
                keepAll: true,
                reportDir: './',
                reportFiles: 'report.html',
                reportName: 'HTML Test Report',
                reportTitles: 'Test Execution Report'
            ])

            // Archive screenshots on failure
            archiveArtifacts artifacts: 'screenshot/**/*.png', allowEmptyArchive: true

            // Archive logs
            archiveArtifacts artifacts: 'logs/**/*.log', allowEmptyArchive: true

            // Clean workspace
            echo 'Cleaning workspace...'
        }

        success {
            echo 'Build succeeded! All tests passed.'
            script {
                try {
                    emailext (
                        subject: "SUCCESS: Job '${env.JOB_NAME} [${env.BUILD_NUMBER}]'",
                        body: """
                            <p><b>Build Status: SUCCESS ✅</b></p>
                            <p>Job: ${env.JOB_NAME}</p>
                            <p>Build Number: ${env.BUILD_NUMBER}</p>
                            <p>Browser: ${params.BROWSER}</p>
                            <p>Environment: ${params.TEST_ENV}</p>
                            <p>Check console output at: <a href="${env.BUILD_URL}">${env.BUILD_URL}</a></p>
                            <p>View Allure Report: <a href="${env.BUILD_URL}allure">${env.BUILD_URL}allure</a></p>
                        """,
                        to: 'pranay.rahate@thomsonreuters.com',
                        mimeType: 'text/html'
                    )
                } catch (Exception e) {
                    echo "Failed to send email notification: ${e.message}"
                }
            }
        }

        failure {
            echo 'Build failed! Some tests did not pass.'
            script {
                try {
                    emailext (
                        subject: "FAILURE: Job '${env.JOB_NAME} [${env.BUILD_NUMBER}]'",
                        body: """
                            <p><b>Build Status: FAILURE ❌</b></p>
                            <p>Job: ${env.JOB_NAME}</p>
                            <p>Build Number: ${env.BUILD_NUMBER}</p>
                            <p>Browser: ${params.BROWSER}</p>
                            <p>Environment: ${params.TEST_ENV}</p>
                            <p>Check console output at: <a href="${env.BUILD_URL}">${env.BUILD_URL}</a></p>
                            <p>View Test Report: <a href="${env.BUILD_URL}HTML_20Test_20Report">${env.BUILD_URL}HTML_20Test_20Report</a></p>
                            <p>Screenshots: <a href="${env.BUILD_URL}artifact/screenshot">${env.BUILD_URL}artifact/screenshot</a></p>
                        """,
                        to: 'pranay.rahate@thomsonreuters.com',
                        mimeType: 'text/html',
                        attachLog: true
                    )
                } catch (Exception e) {
                    echo "Failed to send email notification: ${e.message}"
                }
            }
        }

        unstable {
            echo 'Build is unstable. Some tests may have failed.'
        }

        cleanup {
            echo 'Performing final cleanup...'
            // Clean up virtual environment to save space
            bat 'if exist .venv rmdir /s /q .venv || exit 0'
        }
    }
}