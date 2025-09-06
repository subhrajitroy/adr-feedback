Schema = {
    "compliant": "true",
    "feedback": ["positive feedback items"],
    "violations": ["violation items"],
    "principle_compliance": {
        "Separation of Concerns": {"compliant": "false", "feedback": "explanation"},
        "Fail Fast and Gracefully": {"compliant": "false", "feedback": "explanation"},
        "Scalability by Design": {"compliant": "false", "feedback": "explanation"},
        "Security by Default": {"compliant": "true", "feedback": "explanation"},
        "Observability and Monitoring": {"compliant": "false", "feedback": "explanation"}
    },
    "nfr_analysis": {
        "has_clear_nfr": "false",
        "nfr_feedback": "explanation of NFR coverage"
    }
}