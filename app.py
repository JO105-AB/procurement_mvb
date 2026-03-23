from flask import Flask, render_template, request, send_file, flash, redirect, url_for
import sqlite3
from pdf_generator import generate_rfq

app = Flask(__name__)
app.secret_key = "abc123"

# Home page: Add a new PR
@app.route('/')
def home():
    return render_template('form.html')

# Save PR to the database with auto-numbering

@app.route('/submit', methods=['POST'])
def submit():
    data = request.form
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

  # Automatically generate PR number

    cursor.execute("SELECT COUNT(*) FROM purchase_requests")
    count = cursor.fetchone()[0]
    pr_number = f"PR-{count + 1:03d}"

    cursor.execute('''
        INSERT INTO purchase_requests 
        (pr_number, product_name, material, quantity, unit, requester)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (
        pr_number,
        data['product_name'],
        data['material'],
        data['quantity'],
        data['unit'],
        data['requester']
    ))

    conn.commit()
    conn.close()
    # Display success page after saving PR
    return render_template('success.html', pr_number=pr_number)

# Display all PRs with a "Generate PDF" button
@app.route('/prs')
def list_prs():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM purchase_requests")
    rows = cursor.fetchall()
    conn.close()
    return render_template('prs.html', prs=rows)

# Generate RFQ PDF
@app.route('/generate', methods=['GET'])
def generate():
    pr_id = request.args.get('id')
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM purchase_requests WHERE id=?", (pr_id,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return "PR not found!"

    pr = {
        "id": row[0],
        "pr_number": row[1],
        "product_name": row[2],
        "material": row[3],
        "quantity": row[4],
        "unit": row[5],
        "requester": row[6]
    }

    pdf_file = generate_rfq(pr)
    return send_file(pdf_file, as_attachment=True)

@app.route('/delete', methods=['GET'])
def delete_pr():
    pr_id = request.args.get('id')
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM purchase_requests WHERE id=?", (pr_id,))
    conn.commit()
    conn.close()

    # Flash message
    flash(f"PR-{pr_id} has been deleted successfully!", "danger")
    return redirect(url_for('list_prs'))

if __name__ == '__main__':
    app.run(debug=True)