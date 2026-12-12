from fastapi import FastAPI

app = FastAPI()

@app.get("/invoices/")
def get_invoices():
    invoices = read_invoices()
    return invoices

@app.get("/invoices/{id}")
def get_invoice(id: str):
    invoice = read_invoices(id)
    return invoice

def read_invoices():
    import csv

    invoices = []
    with open('data/invoices.csv', mode='r', newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            invoices.append(row)

    return invoices

def read_invoices(id):
    import csv

    with open('data/invoices.csv', mode='r', newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        try:
            for row in reader:
                    if row['invoice_id'] == id:
                        return row
        except Exception as e:
                print(f"Error occurred while reading CSV: {e}")
    return None


@app.post("/invoices")
def create_invoice(invoice: dict):
    invoices = post_invoices(invoice)
    return invoices


def post_invoices(invoice: dict):
    import csv

    fieldnames = ['invoice_id', 'vendor_name', 'amount', 'status']
    with open('data/invoices.csv', mode='a', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writerow(invoice)

    return {"message": "Invoice created successfully", "invoice": invoice}

@app.delete("/invoices/{id}")
def delete_invoice(id: str):
    invoice_deleted = delete_invoice_by_id(id)
    return invoice_deleted


def delete_invoice_by_id(id: str):
    import csv

    with open('data/invoices.csv', mode='r', newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            if row['invoice_id'] == id:
                invoices = [r for r in reader if r['invoice_id'] != id]
                with open('data/invoices.csv', mode='w', newline='') as writefile:
                    writer = csv.DictWriter(writefile, fieldnames=reader.fieldnames)
                    writer.writeheader()
                    writer.writerows(invoices)
                return {"message": "Invoice deleted successfully", "invoice_id": id}

    return {"message": "Invoice not found", "invoice_id": id}

