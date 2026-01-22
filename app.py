from flask import Flask, render_template, request, send_file
import pandas as pd
import io
import json
import os
from openai import OpenAI

# Initialize Flask app
app = Flask(__name__)

# Initialize OpenAI client
# Make sure your API key is available in your environment
client = OpenAI(api_key="ADD_Your_Own_API")

def clean(response_dict):
    """Extract the first value from a JSON object returned by the model"""
    return next(iter(response_dict.values()))

def create_sample_rows(df, rows):
    """
    Generate additional rows using Gen-AI.
    If rows == 0, return original dataframe unchanged.
    """

    if rows == 0:
        return df

    prompt = f"""
    Given the following tabular data:
    {df.to_dict('records')}

    Generate exactly {rows} additional rows in the same format.
    Maintain similar patterns but use different values.
    Return ONLY valid JSON.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"}
    )

    new_rows = pd.DataFrame(
        clean(json.loads(response.choices[0].message.content))
    )

    # Ensure exact number of generated rows
    new_rows = new_rows.head(rows)

    return pd.concat([df, new_rows], ignore_index=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":

        if "file" not in request.files:
            return "No file uploaded", 400

        file = request.files["file"]

        if file.filename == "":
            return "No file selected", 400

        try:
            number_of_rows = int(request.form.get("number_of_rows", 0))
        except ValueError:
            return "Invalid number of rows", 400

        if number_of_rows < 0:
            return "Number of rows cannot be negative", 400

        if file and file.filename.endswith(".csv"):
            df = pd.read_csv(file)

            df_augmented = create_sample_rows(df, rows=number_of_rows)

            output = io.BytesIO()
            df_augmented.to_csv(output, index=False)
            output.seek(0)

            return send_file(
                output,
                as_attachment=True,
                download_name=f"augmented_{file.filename}",
                mimetype="text/csv"
            )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
