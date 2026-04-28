from flask import Flask, render_template, request

app = Flask(__name__)

def predict_weather(temp, humidity, wind):
    if humidity > 80 and temp < 30:
        return "Rainy"
    elif temp > 30 and humidity < 60:
        return "Sunny"
    elif wind > 20:
        return "Windy"
    else:
        return "Cloudy"

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        try:
            temp = float(request.form["temp"])
            humidity = float(request.form["humidity"])
            wind = float(request.form["wind"])

            result = predict_weather(temp, humidity, wind)
        except:
            result = "Invalid Input!"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)