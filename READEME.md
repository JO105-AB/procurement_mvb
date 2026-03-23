# Procurement Process Digitalization MVP

1. Introduction

This project is a **Minimum Viable Product (MVP)** to digitize part of the manual procurement process in a manufacturing factory.  
The main goals are:

- Create **Purchase Requests (PRs)** digitally.
- Generate **RFQ PDFs** ready to send to vendors.
- Improve speed, traceability, and reduce manual errors.

---

2. Project Scope

### Features:

1. **Create PR**: Users can enter PR information (PR Number, Product, Material, Quantity, Unit, Requester).
2. **View All PRs**: Display all submitted PRs in a table.
3. **Generate RFQ PDF**: Generate a PDF for each PR with all required details.
4. **Delete PR**: Delete any PR with a **Flash notification** without leaving the page.

---

3. System Requirements

- Python 3.x
- Python libraries:

```bash
pip install flask
pip install reportlab

---

4. Project Structure

project/
│
├─ app.py                 # Main Flask application
├─ pdf_generator.py       # RFQ PDF generator
├─ database.db            # SQLite database
├─ templates/             # HTML templates
│   ├─ form.html          # PR creation form
│   ├─ prs.html           # View all PRs table
│   └─ success.html       # Success page (optional)
└─ README.md              # This file

---

5. Database

SQLite3 is used. Main table:

purchase_requests

| Column       | Type    | Description                  |
| ------------ | ------- | ---------------------------- |
| id           | INTEGER | Primary key (Auto-increment) |
| pr_number    | TEXT    | Auto-generated PR number     |
| product_name | TEXT    | Name of the product          |
| material     | TEXT    | Raw material                 |
| quantity     | INTEGER | Quantity requested           |
| unit         | TEXT    | Unit of measure              |
| requester    | TEXT    | Name of requester            |
```

---

6. Running the Application

1- Create the database:

import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS purchase_requests (
id INTEGER PRIMARY KEY AUTOINCREMENT,
pr_number TEXT,
product_name TEXT,
material TEXT,
quantity INTEGER,
unit TEXT,
requester TEXT
)
''')
conn.commit()
conn.close()

2- Start the app:
python app.py

3- python app.py
http://127.0.0.1:5000/

---

7. Pages

7.1 form.html

- Form to create a new PR
- Fields: Product Name, Material, Quantity, Unit,Requester
- On submit, saves PR and shows a success message

  7.2 prs.html

- Table of all PRs
- Buttons per row:
  - Generate RFQ PDF
  - Delete PR (shows Flash notification on top of the page)

    7.3 success.html

- Optional page to show success after creating a PR
- Can be replaced entirely by Flash notifications in prs.html

---

8.  RFQ PDF Generation

pdf_generator.py generates a PDF with PR information:
PR Number, Product, Material, Quantity, Unit, Requester, Vendor instructions

9. Features

- Auto-numbering: PR numbers are generated automatically (PR-001, PR-002…)
- Flash Notifications: Inform the user about successful deletion or creation
- Bootstrap 5: Clean UI design for tables and button

---

10. Example Usage

1. Create a PR:

- Product: Product A
- Material: Material X
- Quantity: 50
- Unit: Kg
- Requester: John Doe

2. Success message appears: "PR-001 has been saved successfully!"
3. Go to /prs:

- Click Generate RFQ PDF to download PDF
- Click Delete to remove PR, a notification appears at the top: "PR-001 has been deleted successfully!"

11. Notes

- Future improvements:
- Send RFQ PDFs directly via email
- Add fields like request date, quote deadline, vendor selection
- This MVP is for training or evaluation purposes and is not production-ready

12. Author

Developed as an educational example of digitalizing the procurement process using Python, Flask, SQLite, and Bootstrap 5.
