from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route("/")
def home():
    # Load your dataset
    df = pd.read_excel("data.xlsx")

    # Convert data to dictionary (for frontend use)
    data = df.to_dict(orient="records")

    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)