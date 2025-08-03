from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)
app.secret_key = 'secret-key'
DATABASE = 'queries.db'

def init_db():
    with sqlite3.connect(DATABASE) as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS queries (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            case_type TEXT,
                            case_number TEXT,
                            filing_year TEXT,
                            timestamp TEXT,
                            raw_response TEXT
                        )''')

def fetch_real_case_data(case_type, case_number, filing_year, captcha_text):
    url = "https://services.ecourts.gov.in/ecourtindia_v6/"  # You must update with actual endpoint
    payload = {
        'case_type': case_type,
        'case_number': case_number,
        'filing_year': filing_year,
        'captcha': captcha_text
    }

    headers = {
        'User-Agent': 'Mozilla/5.0'
    }

    try:
        response = requests.post(url, data=payload, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')

        court_status = soup.text.strip()  # Placeholder: Replace with real parsing logic

        return court_status

    except Exception as e:
        return f"Error fetching real data: {str(e)}"

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        case_type = request.form.get('case_type')
        case_number = request.form.get('case_number')
        filing_year = request.form.get('filing_year')
        captcha_code = request.form.get('captcha')
        data_source = request.form.get('data_source')

        if not (case_type and case_number and filing_year and captcha_code):
            flash('All fields including CAPTCHA are required.', 'error')
            return redirect(url_for('index'))

        if data_source == 'real':
            raw_response = fetch_real_case_data(case_type, case_number, filing_year, captcha_code)
        else:
            raw_response = f"Dummy response for {case_type}/{case_number}/{filing_year}"

        with sqlite3.connect(DATABASE) as conn:
            conn.execute('''INSERT INTO queries (case_type, case_number, filing_year, timestamp, raw_response)
                            VALUES (?, ?, ?, ?, ?)''',
                         (case_type, case_number, filing_year, datetime.now(), raw_response))

        return render_template('result.html',
                               case_type=case_type,
                               case_number=case_number,
                               filing_year=filing_year,
                               raw_response=raw_response)

    return render_template('index.html')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
