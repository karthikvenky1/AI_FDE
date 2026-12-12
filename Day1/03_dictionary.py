invoice = {
    "customer": "John Smith",
    "amount": 500,
    "status": "unpaid",
    "due_date": "2023-12-31"
}


print ("Invoice Details:")
print("Customer:", invoice["customer"])
print("Amount:", invoice["amount"])
print("Status:", invoice["status"])
print("Due Date:", invoice["due_date"]) 

invoice["status"] = "paid"
print("Updated Status:", invoice["status"])
