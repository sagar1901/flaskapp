from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__)

# ---------- MongoDB Atlas Connection ----------
# Replace with your own Atlas connection string
client = MongoClient("mongodb+srv://sagar1901:sagar%4012345@cluster0.shqim8w.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
db = client["mydatabase"]
collection = db["users"]

# ---------- Home Page (Form) ----------
@app.route("/")
def home():
    return render_template("index.html")

# ---------- Form Submission ----------
@app.route("/submit", methods=["POST"])
def submit():
    try:
        name = request.form.get("name")
        email = request.form.get("email")

        if not name or not email:
            return render_template("index.html", error="Both Name and Email are required")

        # Insert into MongoDB
        collection.insert_one({"name": name, "email": email})

        # Redirect to success page
        return redirect(url_for("success"))
    except Exception as e:
        return render_template("index.html", error=f"Error: {str(e)}")

# ---------- Success Page ----------
@app.route("/success")
def success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)
