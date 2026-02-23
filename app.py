from flask import Flask, request

app = Flask(__name__)

class Student:

    def __init__(self, name, score):
        self.name = name
        self.score = score

    def get_grade(self):

        if self.score >= 80:
            return "A", "🎉 Excellent!", "#28a745"

        elif self.score >= 70:
            return "B", "😊 Good job!", "#17a2b8"

        elif self.score >= 60:
            return "C", "🙂 Not bad!", "#ffc107"

        else:
            return "F", "😢 Try again!", "#dc3545"


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    sound = ""
    message = ""
    grade_color = "#333"
    progress = 0

    if request.method == "POST":

        name = request.form["name"]
        score = int(request.form["score"])

        student = Student(name, score)

        grade, message, grade_color = student.get_grade()

        result = f"{name} got grade {grade}"

        progress = score

        if grade == "F":
            sound = "https://www.soundjay.com/human/sounds/boo-01.mp3"
        else:
            sound = "https://www.soundjay.com/human/sounds/applause-01.mp3"


    return f"""
<!DOCTYPE html>
<html>
<head>

<title>Pj_leeping Grade Checker</title>

<style>

body {{

    font-family: Arial;
    background: linear-gradient(135deg, #667eea, #764ba2);
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh;
    margin: 0;
}}

.box {{

    background: white;
    padding: 40px;
    border-radius: 20px;
    box-shadow: 0 0 25px rgba(0,0,0,0.3);
    text-align: center;
    width: 380px;

    animation: fadeIn 1s;
}}

@keyframes fadeIn {{

    from {{opacity:0; transform:translateY(20px);}}
    to {{opacity:1; transform:translateY(0);}}
}}

h1 {{

    margin-bottom: 20px;
}}

input {{

    width: 90%;
    padding: 12px;
    margin: 10px;
    border-radius: 10px;
    border: 1px solid #ccc;
    font-size: 16px;
}}

button {{

    background: linear-gradient(to right, #ff7e5f, #feb47b);
    color: white;
    border: none;
    padding: 12px 25px;
    border-radius: 25px;
    font-size: 16px;
    cursor: pointer;
    margin: 10px;
}}

button:hover {{

    background: linear-gradient(to right, #43cea2, #185a9d);
}}

.result {{

    font-size: 24px;
    font-weight: bold;
    color: {grade_color};
    margin-top: 15px;
}}

.message {{

    font-size: 18px;
    margin-top: 10px;
}}

.progress-bar {{

    width: 100%;
    background: #ddd;
    border-radius: 20px;
    margin-top: 15px;
}}

.progress {{

    height: 20px;
    width: {progress}%;
    background: {grade_color};
    border-radius: 20px;
    transition: 1s;
}}

.reset-btn {{

    background: linear-gradient(to right, #ff4e50, #f9d423);
}}

.reset-btn:hover {{

    background: linear-gradient(to right, #11998e, #38ef7d);
}}

</style>

</head>

<body>

<div class="box">

<h1>🎓 Grade Checker</h1>

<form method="POST">

<input type="text" name="name" placeholder="Enter your name" required>

<input type="number" name="score" placeholder="Enter score (0-100)" required>

<br>

<button type="submit">Check Grade</button>

<button type="button" class="reset-btn" onclick="resetForm()">Reset</button>

</form>

<div class="result">{result}</div>

<div class="message">{message}</div>

<div class="progress-bar">
<div class="progress"></div>
</div>

</div>

<script>

function resetForm() {{

    window.location.href = "/";
}}

var sound = "{sound}";

if (sound != "") {{

    var audio = new Audio(sound);
    audio.play();
}}

</script>

</body>
</html>
"""


if __name__ == "__main__":
    app.run(debug=True)