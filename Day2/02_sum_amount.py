def sum_amount_with_vendor_s(invoice_list):

    import csv 

    with open(file = invoice_list, mode='r', newline='') as csvfile:

        reader = csv.DictReader(csvfile)

        total_by_vendor = {}

        for row in reader:
            try:
                    if row["vendor_name"] in total_by_vendor:
                        if row["vendor_name"].contains("s"):
                            print(row["vendor_name"])
                            total_by_vendor[row["vendor_name"]] += float(row["amount"])
                        else:
                            total_by_vendor[row["vendor_name"]] = float(row["amount"])
            except ValueError:
                print(f"Invalid amount value: {row['amount']} for vendor: {row['vendor_name']}. Skipping this entry.")

        return total_by_vendor


amount_sum = sum_amount_with_vendor_s("data/invoices.csv")

print("Vendor Spend Report:")
for vendor, total in amount_sum.items():
    print(f"Vendor: {vendor}, Total: {total}")




