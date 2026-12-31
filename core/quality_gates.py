class QualityGates:

    REQUIRED_CHECKS = {
        "build",
        "tests",
        "review"
    }

    def evaluate(self, results):

        missing = self.REQUIRED_CHECKS - set(results)

        if missing:
            return {
                "passed": False,
                "reason": f"Missing checks: {sorted(missing)}"
            }

        failed = [
            name
            for name in self.REQUIRED_CHECKS
            if results[name] != "passed"
        ]

        if failed:
            return {
                "passed": False,
                "reason": f"Failed checks: {failed}"
            }

        return {
            "passed": True,
            "reason": "All required checks passed."
        }