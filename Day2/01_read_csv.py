def read_csv(file_path):
    """
    Reads a CSV file and returns its content as a list of dictionaries.
    
    :param file_path: Path to the CSV file.
    :return: List of dictionaries representing the rows in the CSV file.
    """
    import csv

    print(f"Reading CSV file from: {file_path}")
    
    data = []

    with open(file=file_path, mode='r', newline='') as csvfile:
       reader = csv.DictReader(csvfile)
       for row in reader:
           data.append(row)

    return data


csv_data = read_csv('data/invoices.csv')

for row in csv_data:
    print(row)
