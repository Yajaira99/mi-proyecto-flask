# rutas en flask
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return 'Hola, Flask está funcionando!'
@app.route('/about')
def about():
    return 'About Page'
if __name__ == '__main__':
    app.run(debug=True)

# rutas en flask
