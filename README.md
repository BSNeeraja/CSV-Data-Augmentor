# CSV Data Augmentor Web App

A Flask-based web application that lets you augment CSV data using OpenAI’s GPT API.
Simply upload a CSV, specify how many additional rows you want, and download a new CSV with synthetic data generated following the patterns of your original file.

This app is perfect for data professionals, analysts, and engineers who want to simulate larger datasets or experiment with data augmentation for testing, training, or analytics.

### Features

Upload CSV files directly from your browser.

Specify the number of additional rows to generate.

Generates new rows that maintain patterns from the original data.

Handles 0 rows gracefully (returns original CSV).

Download the augmented CSV file instantly.

Clean and minimal web interface with CSS styling.

Validates input to prevent errors.

### Prerequisites

Python 3.10+

Flask

pandas

openai

### Installation and Setup

1. **Clone the repository (after creating it on GitHub):**

git clone https://github.com/YOUR_USERNAME/csv-data-augmentor.git
cd csv-data-augmentor


2. **Create a virtual environment:**

python -m venv venv


3. **Activate the virtual environment:**

Windows (PowerShell):

.\venv\Scripts\activate


Mac/Linux:

source venv/bin/activate


4. **Install dependencies:**

pip install -r requirements.txt


5. **Set your OpenAI API key (keep it secret!):**

Windows:

setx OPENAI_API_KEY "YOUR_API_KEY"


Mac/Linux:

export OPENAI_API_KEY="YOUR_API_KEY"

**Running the App**

1. Start the Flask app:

python app.py


2. Open your browser at:

http://127.0.0.1:5000


3. Use the interface:

Upload your CSV file

Enter the number of rows to augment

Click Upload and Process

Download the resulting CSV

### Folder Structure
```
csv-data-augmentor/
│
├─ app.py               # Main Flask app
├─ requirements.txt     # Python dependencies
├─ templates/
│   └─ index.html       # HTML template
└─ static/
    └─ style.css        # CSS styling
```

### Notes

API Key Security: **Never commit your API key**. Use environment variables.

Number of Rows: Enter 0 to keep the original CSV unchanged.

Performance: Large CSVs or high row counts may take longer to process.
