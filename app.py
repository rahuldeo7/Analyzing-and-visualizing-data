from flask import Flask, render_template
from routes.upload import upload_bp
from routes.query import query_bp
from routes.visualize import visualize_bp

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

app.register_blueprint(upload_bp, url_prefix='/upload')
app.register_blueprint(query_bp, url_prefix='/query')
app.register_blueprint(visualize_bp, url_prefix='/visualize')

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
