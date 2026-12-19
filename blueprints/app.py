from flask import Blueprint, render_template, request, redirect, url_for, flash, Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://root:password@localhost:3306/task_manager_db"
    app.config['SECRET_KEY'] = 'secret_key'

    db.init_app(app)

    #blueprint for main routes
    from blueprints.core.routes import core
    from blueprints.tasks.routes import tasks

    app.register_blueprint(core, url_prefix='/')
    app.register_blueprint(tasks, url_prefix='/tasks')

    migrate = Migrate(app, db)

    return app