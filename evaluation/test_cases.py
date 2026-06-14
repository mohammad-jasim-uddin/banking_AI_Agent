TEST_CASES = [
    {
        "input": "Thanks for resolving my credit card issue.",
        "expected_class": "Positive Feedback",
    },
    {
        "input": "My debit card replacement still hasn’t arrived.",
        "expected_class": "Negative Feedback",
    },
    {
        "input": "Could you check the status of ticket 650932?",
        "expected_class": "Query",
    },
    {
        "input": "Thank you for your support team.",
        "expected_class": "Positive Feedback",
    },
    {
        "input": "I am disappointed that my loan request is still pending.",
        "expected_class": "Negative Feedback",
    },
    {
        "input": "Can you give me an update on ticket 123456?",
        "expected_class": "Query",
    },
]
