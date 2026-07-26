EVAL_CASES = [
    {"query": "What is your refund policy?", "expected_source": "Support FAQ"},
    {"query": "What are your support hours?", "expected_source": "Support FAQ"},
    {"query": "How long does shipping take?", "expected_source": "Support FAQ"},
    {"query": "How many vacation days do I get per year?", "expected_source": "Employee Handbook"},
    {"query": "Can I work from home?", "expected_source": "Employee Handbook"},
    {"query": "How do I get reimbursed for a business expense?", "expected_source": "Employee Handbook"},
    {"query": "How much does the device weigh?", "expected_source": "Product Specs"},
    {"query": "Does it support Bluetooth?", "expected_source": "Product Specs"},
    # Deliberately included, not cherry-picked out - numeric-lookup facts are
    # a known weak spot for semantic embedding search (see evals/RESULTS.md).
    {"query": "How much storage does the device have?", "expected_source": "Product Specs"},
]
