from flask import Blueprint

web_api = Blueprint(
    "web_api",
    __name__,
    template_folder="templates",
    static_folder="static"
)
