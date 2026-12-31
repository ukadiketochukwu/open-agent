class AutonomyPolicy:

    SAFE_ACTIONS = {
        "read_file",
        "list_files",
        "write_file",
        "run_tests",
        "run_build",
        "read_memory",
        "save_memory"
    }

    PROTECTED_ACTIONS = {
        "production_deployment",
        "external_data_deletion",
        "financial_transaction",
        "credential_access",
        "public_information_release"
    }

    @classmethod
    def can_execute(cls, action):

        if action in cls.SAFE_ACTIONS:
            return True

        if action in cls.PROTECTED_ACTIONS:
            return False

        return False

    @classmethod
    def explain(cls, action):

        if cls.can_execute(action):
            return "Automatically permitted."

        return (
            "Action requires additional authorization "
            "or is outside the agent's permissions."
        )