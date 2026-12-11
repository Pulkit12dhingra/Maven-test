pipeline {
    agent any

    tools {
        maven "maven3"
        jdk 'java'
    }

    stages {
        stage('Build') {
            steps {
                git credentialsId: 'gitlab', url: 'https://git.nagarro.com/freshertraining2022/pulkitdhingra01.git'
                sh "mvn -f java_test_1/java_test_1/pom.xml -Dmaven.test.failure.ignore=true clean package"
            }
            post {
                success {
                    junit '**/target/surefire-reports/TEST-*.xml'
                    archiveArtifacts 'java_test_1/java_test_1/target/*.war'
                }
            }
        }

        stage("sonar") {
            tools {
                jdk 'jdk11'
            }
            environment {
                scannerHome = tool 'sonar1'
            }
            steps {
                withSonarQubeEnv("sonar") {
                    sh 'mvn -f java_test_1/java_test_1/pom.xml sonar:sonar -Dsonar.projectKey=test-pulkit'
                    echo 'sonar'
                }
            }
        }

        stage('Publish Artifacts') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'artifactory-credentials',
                    usernameVariable: 'ARTIFACTORY_USERNAME',
                    passwordVariable: 'ARTIFACTORY_PASSWORD'
                )]) {
                    rtServer(
                        id: "Artifactory",
                        url: 'http://192.168.56.102:8082/artifactory',
                        username: env.ARTIFACTORY_USERNAME,
                        password: env.ARTIFACTORY_PASSWORD,
                        bypassProxy: true,
                        timeout: 300
                    )
                    rtUpload(
                        serverId: "Artifactory",
                        spec: [
                            files: [[
                                pattern: "*.war",
                                target: "libs-snapshot-local"
                            ]]
                        ]
                    )
                    rtPublishBuildInfo(serverId: "Artifactory")
                }
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t calculator_java java_test_1/java_test_1/'
            }
        }
    }
}
