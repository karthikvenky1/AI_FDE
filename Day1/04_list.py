invoice = [ 
    {
        "customer": "John Smith",
        "amount": 500,
        "status": "unpaid",
        "due_date": "2023-12-31"
    },
    {
        "customer": "Jane Doe",
        "amount": 1000,
        "status": "unpaid",
        "due_date": "2023-11-30"
    },
]

print("Invoice Details:")
for inv in invoice:
    print("Customer:", inv["customer"])
    print("Amount:", inv["amount"])
    print("Status:", inv["status"])
    print("Due Date:", inv["due_date"])
    print()  # Print a blank line for better readability
    