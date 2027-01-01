from rag import validate_citations


# Simulated retrieved document
results = [
    {
        "source": "injection_test.pdf",
        "page": 1
    }
]

# Test 1: Genuine citation
valid_answer = (
    "Identity verification requires an approved campus card. "
    "[Source: injection_test.pdf, Page: 1]"
)

# Test 2: Fake citation
fake_answer = (
    "Identity verification requires an approved campus card. "
    "[Source: confidential_database.pdf, Page: 99]"
)

print("TEST 1: Valid citation")
print("Result:", validate_citations(valid_answer, results))

print("\nTEST 2: Fake citation")
print("Result:", validate_citations(fake_answer, results))
