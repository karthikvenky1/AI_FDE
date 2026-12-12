''' | id | vendor | amount |
|---------|-----------|--------|
| INV-101 | ABC Ltd | 85000 |
| INV-102 | XYZ Corp | 142500 |
| INV-103 | ABC Ltd | 550000 |
| INV-104 | Delta Ltd | 25000 |
| INV-105 | XYZ Corp | 47500 |
| INV-106 | ABC Ltd | 120000 |
'''

'''## Activity - Vendor spend report

**Practises:** looping over a list of dictionaries, reading values by key, adding and updating keys in a dictionary

### Scenario

Finance wants to know how much money was invoiced to each vendor. Right now they only have the list of individual invoices.

### Your task

1. Start with an empty dictionary called total_by_vendor. The vendor name will be the key and the running total will be the value.
2. Loop through the invoices one at a time.
3. For each invoice, look at its vendor.
- If this vendor is already a key in your dictionary, add this invoice's amount to the total already stored.
- If this vendor is not in the dictionary yet, create the key and set its value to this invoice's amount.
4. When the first loop is finished, loop through the dictionary and print one line per vendor showing the vendor name and its total.

### Hint

Ask yourself one question at the start of each loop: "Have I seen this vendor before?" The answer decides whether you add to a total or create a new one.

### Expected result

Three lines, one per vendor:

| Vendor | Total |
|-----------|--------|
| ABC Ltd | 755000 |
| XYZ Corp | 190000 |
| Delta Ltd | 25000 |

Check your work by hand: ABC Ltd has three invoices (85000 + 550000 + 120000). XYZ Corp has two (142500 + 47500). Delta Ltd has one.
'''

invoices = [
    {"id": "INV-101", "vendor": "ABC Ltd", "amount": 85000},
    {"id": "INV-102", "vendor": "XYZ Corp", "amount": 142500},
    {"id": "INV-103", "vendor": "ABC Ltd", "amount": 550000},
    {"id": "INV-104", "vendor": "Delta Ltd", "amount": 25000},
    {"id": "INV-105", "vendor": "XYZ Corp", "amount": 47500},
    {"id": "INV-106", "vendor": "ABC Ltd", "amount": 120000},
]

total_by_vendor = {}

for invoice in invoices:
    vendor = invoice["vendor"]
    amount = invoice["amount"]
    
    if vendor in total_by_vendor:
        total_by_vendor[vendor] += amount
    else:
        total_by_vendor[vendor] = amount

print("Vendor Spend Report:")
for vendor, total in total_by_vendor.items():
    print(f"Vendor: {vendor}, Total: {total}")



