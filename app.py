from flask import Flask, render_template, request, redirect
from openai import OpenAI   # ⭐ NEW

app = Flask(__name__)
client = OpenAI()           # ⭐ NEW

donors = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/donate', methods=['GET','POST'])
def donate():
    if request.method == 'POST':
        donor = {
            "name": request.form['name'],
            "blood": request.form['blood'],
            "city": request.form['city'],
            "phone": request.form['phone']
        }
        donors.append(donor)
        return redirect('/donors')
    return render_template('donate.html')

@app.route('/request', methods=['GET','POST'])
def blood_request():
    if request.method == 'POST':
        return "<h2>Request submitted! Donors will contact you.</h2><a href='/'>Home</a>"
    return render_template('request.html')

@app.route('/donors')
def show_donors():
    return render_template('donors.html', donors=donors)

# 🤖 NEW ROUTE — AI Assistant
@app.route("/assistant", methods=["GET","POST"])
def assistant():
    if request.method == "POST":
        user_msg = request.form["message"]

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful Blood Donation Assistant. Give short answers about eligibility, tips, and blood donation guidance."
                },
                {"role": "user", "content": user_msg}
            ]
        )

        reply = response.choices[0].message.content
        return render_template("assistant.html", reply=reply)

    return render_template("assistant.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
