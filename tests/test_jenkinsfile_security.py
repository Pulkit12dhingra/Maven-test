import re
import unittest
from pathlib import Path


class JenkinsfileCredentialSafetyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pipeline = (Path(__file__).resolve().parents[1] / "Jenkinsfile").read_text()

    def test_artifactory_credentials_come_from_jenkins_credentials_store(self):
        self.assertIn("withCredentials", self.pipeline)
        self.assertIn("usernamePassword(", self.pipeline)
        self.assertIn("credentialsId: 'artifactory-credentials'", self.pipeline)
        self.assertIn("username: env.ARTIFACTORY_USERNAME", self.pipeline)
        self.assertIn("password: env.ARTIFACTORY_PASSWORD", self.pipeline)

    def test_pipeline_has_no_inline_credential_literals(self):
        inline_assignment = re.compile(
            r"""(?im)^\s*(?:username|password|token|apiKey)\s*:\s*['"][^'"]+['"]"""
        )
        self.assertIsNone(inline_assignment.search(self.pipeline))

    def test_scanner_token_is_not_embedded_in_comments(self):
        for line in self.pipeline.splitlines():
            if line.lstrip().startswith("//") or line.lstrip().startswith("#"):
                self.assertNotRegex(
                    line,
                    r"""(?i)(?:password|token|secret)\s*[:=]\s*['"][^'"]+['"]"""
                )


if __name__ == "__main__":
    unittest.main()
