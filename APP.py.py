from flask import Flask, request, render_template_string
from module import *
from cred import *

app = Flask(**name**)

html_page = """

<!DOCTYPE html>

<html>
<head
    <title>{{ app }}</title>

```
<style>
    body{
        background: linear-gradient(135deg,#6dd5ed,#2193b0);
        font-family: Verdana, sans-serif;
        display:flex;
        justify-content:center;
        align-items:center;
        height:100vh;
        margin:0;
    }

    .card{
        background:white;
        width:500px;
        padding:30px;
        border-radius:15px;
        text-align:center;
        box-shadow:0px 5px 20px rgba(0,0,0,0.3);
    }

    input, select{
        width:90%;
        padding:12px;
        margin:10px;
        border:1px solid #ccc;
        border-radius:8px;
    }

    button{
        background:#28a745;
        color:white;
        padding:12px 25px;
        border:none;
        border-radius:8px;
        cursor:pointer;
    }

    button:hover{
        background:#1e7e34;
    }

    .output{
        margin-top:20px;
        color:#006400;
        font-size:22px;
        font-weight:bold;
    }
</style>
```

</head>

<body>

<div class="card">

```
<h1>{{ app }}</h1>
<h3>{{ dev }}</h3>
<h4>Version {{ version }}</h4>

<form method="POST">

    <input type="number" step="any" name="num1"
           placeholder="Enter First Number" required>

    <input type="number" step="any" name="num2"
           placeholder="Enter Second Number">

    <select name="operation">
        <option value="add">Addition</option>
        <option value="sub">Subtraction</option>
        <option value="mul">Multiplication</option>
        <option value="div">Division</option>
        <option value="square">Square</option>
        <option value="cube">Cube</option>
        <option value="sqrt">Square Root</option>
        <option value="fact">Factorial</option>
    </select>

    <br><br>

    <button type="submit">Submit</button>

</form>

{% if result is not none %}
    <div class="output">
        Answer : {{ result }}
    </div>
{% endif %}
```

</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def calculator():

```
result = None

if request.method == "POST":

    num1 = float(request.form["num1"])
    operation = request.form["operation"]

    if operation in ["add", "sub", "mul", "div"]:
        num2 = float(request.form["num2"])

    if operation == "add":
        result = add(num1, num2)

    elif operation == "sub":
        result = subtract(num1, num2)

    elif operation == "mul":
        result = multiply(num1, num2)

    elif operation == "div":
        result = divide(num1, num2)

    elif operation == "square":
        result = square(num1)

    elif operation == "cube":
        result = cube(num1)

    elif operation == "sqrt":
        result = square_root(num1)

    elif operation == "fact":
        result = factorial(num1)

return render_template_string(
    html_page,
    result=result,
    app=APP_NAME,
    dev=DEVELOPER,
    version=VERSION
)
```

if **name** == "**main**":
app.run(debug=True)