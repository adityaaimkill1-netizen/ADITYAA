from flask import Flask

app = Flask(__name__)

html_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Python Only Website</title>
    <style>
        body {
            margin: 0;
            padding: 0;
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #4a90e2, #9013fe);
            color: white;
            text-align: center;
        }
        header {
            padding: 40px;
            font-size: 40px;
            font-weight: bold;
        }
        .card {
            background: rgba(255,255,255,0.15);
            backdrop-filter: blur(10px);
            margin: 50px auto;
            width: 80%;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 0 20px rgba(0,0,0,0.3);
            font-size: 22px;
        }
        button {
            padding: 15px 30px;
            margin-top: 20px;
            border: none;
            border-radius: 12px;
            font-size: 20px;
            cursor: pointer;
            background: white;
            color: #9013fe;
            font-weight: bold;
        }
        button:hover {
            background: #ddd;
        }
    </style>
</head>
<body>
    <header>Welcome to My Python Website</header>
    <div class="card">
        This entire website is created using Python + Flask!<br>
        Fully designed using HTML & CSS inside Python.
        <br><br>
        <button>Click Me</button>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return html_page

if __name__ == "_main_":
    app.run(debug=True)