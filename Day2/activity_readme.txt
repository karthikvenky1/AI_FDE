Babu Manickam 12/6/2026 5:09 AM • 
Classroom Activity

1) create a package/folder for day2
2) create a folder by name data
3) create a csv file for invoices

Activity 1
4) write a function to read from csv (using relative path)
and print all the records from csv

Activity 2
5) write a function to read from csv
- only those records with amount > 50000 and from vendor having character 's' in the name 
- sum the amount and return it
- handle the try except to avoid any blank or invalid values
- print the sum outside the function

Activity 3
6) write a function to append a new record in csv
- read all the values
- add a new record to the existing csv file at the end


----


Activity Goal:

Build read api using FASTAPI library
	1.	create requirements.txt inside main/root folder of the project

uvicorn
fastapi
requests

	2.	open the terminal (switch to .venv) - move back to root folder
		run the command: pip install -r requirements.txt
		note: see the installed libraries inside .venv (lib)rary folder
	3.	create a new .py file (name it meaningfully) >> read_csv_expose_api.py


write a logic to create @app.get call to read the invoices from csv and return as json
	•	2 functions (one for api and other for csv)

	4.	open the terminal and run with uvicorn server


uvicorn filename:app --port 8001 --reload
	5.	open the swagger document (http://localhost:8001/docs)
		execute the get call


Additional activity

add another get to find a specific invoice.


Activity 1:

Create a new invoice with same pattern using post
Confirm the .csv is appended with new recorded
return the completed invoices including the new one 

Activity 2:

Delete an existing invoice using invoice_id
return 200 status code if deleted else 404 with response message in detail
