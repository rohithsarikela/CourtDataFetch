🏛️ Court Case Data Fetcher — Project Report
👤 Developer
Name: Rohith Sarikela
Domain: Full Stack Web Development
Tech Stack: Python, Flask, SQLite, HTML, CSS

📌 Project Overview
The Court Case Data Fetcher is a Flask-based web application that allows users to input court case details and simulate fetching the latest order or judgment. This application saves each request to a local SQLite database for tracking purposes.

🎯 Features
User form to enter Case Type, Case Number, and Filing Year

Simulated backend that returns dummy data for demonstration

All queries logged into an SQLite database

Clean UI with HTML and Bootstrap styling

Simulated download button for latest order/judgment

Input validations and response display included

🖥️ Technologies Used
Category	Tools / Libraries
Backend	Python, Flask, requests
Frontend	HTML, CSS (Bootstrap optional)
Database	SQLite3
Environment	venv (Python Virtual Environment)

📂 Project Structure
bash
Copy
Edit
court_data_fetcher_project/
│
├── app.py                  # Main Flask app
├── templates/
│   └── index.html          # HTML form and response template
├── court_queries.db        # SQLite database file
├── requirements.txt        # Required packages
└── README.md               # This file
🚀 How to Run the Project
1. Clone or Download the Project
bash
Copy
Edit
git clone <repo-link>
cd court_data_fetcher_project
2. Set Up Virtual Environment
bash
Copy
Edit
python -m venv venv
venv\Scripts\activate  # For Windows
3. Install Required Packages
bash
Copy
Edit
pip install flask requests
Or:

bash
Copy
Edit
pip install -r requirements.txt
4. Run the Application
bash
Copy
Edit
python app.py
Then open your browser and go to: http://127.0.0.1:5000

📝 Example Input
Field	Example
Case Type	cr
Case Number	1234
Filing Year	2023

Expected output:

yaml
Copy
Edit
Case Details:
Case Type: cr
Case Number: 1234
Filing Year: 2023
Latest Orders/Judgments:
Raw Response: Dummy response for cr/1234/2023
📦 Output & Storage
User inputs are inserted into court_queries.db under the queries table.

Each row stores:

Case type

Case number

Filing year

Timestamp

Raw simulated response

✅ Conclusion
This project demonstrates integration of web forms, simulated data fetching, and database operations using Flask and Python. It serves as a foundation for future enhancements like real-time court data scraping or API integration.