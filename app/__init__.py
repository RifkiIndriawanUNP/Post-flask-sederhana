import os
from flask import Flask

import os
from flask import Flask

def create_app():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    app = Flask(
        __name__,
        template_folder="views",
        static_folder=os.path.join(BASE_DIR, "static"),
        static_url_path="/static"
    )

    app.config["DATABASE"] = os.path.join(
        app.root_path,
        "todo.db"
    )

    from app.controllers.task_controller import task_bp
    app.register_blueprint(task_bp)

    return app
