from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)

@app.route("/", methods=["POST","GET"])
def index():
    return render_template("calculo.html")

@app.route("/resultado")
def resultado():
    error = None
    IMC = 0 
    if request.method == "POST":
        peso = float(request.form.get["peso"])
        altura = float(request.form.get["cm"])
        
        IMC = altura * altura / peso
        return render_template("calculo.html")
    else:
        flash('Informacion incorrecta','error')
        return render_template("calculo.html")


if __name__ == "__main__":
    app.run(debug=True)