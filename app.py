from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route("/")
def home():

    jobs = pd.read_csv("jobs.csv")

    data = jobs.to_dict(
        orient="records"
    )

    return render_template(
        "index.html",
        jobs=data
    )

if __name__ == "__main__":
    app.run(debug=True)