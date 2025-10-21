from flask import Flask
from web_api.routes import web_api

app = Flask(__name__)

# Enregistrement du blueprint
app.register_blueprint(web_api)

if __name__ == "__main__":
    # L’interface web tourne sur un autre port que mon API
    app.run(debug=True, host="0.0.0.0", port=5001)
