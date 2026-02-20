from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/productos")
def productos():
    lista_productos = [
        {"nombre": "Laptop", "precio": 800},
        {"nombre": "Mouse", "precio": 20},
        {"nombre": "Teclado", "precio": 50},
        {"nombre": "Monitor", "precio": 200}
    ]
    return render_template("productos.html", productos=lista_productos)

if __name__ == "__main__":
    app.run(debug=True)