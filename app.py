"""
Course: CST8002 – Programming Language Research Project
Author: Vedang Patel
Professor: Stanley Pieda
Due Date: 12-04-2026
Description: This file starts the Flask web application. It creates the app,
loads the CSV dataset through the repository and service layers, and registers
all MVC routes including the Project 4 chart feature.
References:
[1] N.A, "Flask Intro," N.A N.A N.A. [Online]. Available: https://python-adv-web-apps.readthedocs.io/en/latest/flask.html. [Accessed 27 March 2026].
[2] N.A, "os — Miscellaneous operating system interfaces," N.A N.A N.A. [Online]. Available: https://docs.python.org/3/library/os.html. [Accessed 27 March 2026].
"""

import os
from flask import Flask

from controller.record_controller import init_routes
from model.csv_repository import CSVRepository
from model.record_service import RecordService


def create_app():
    """
    Create and configure the Flask application.
    """
    app = Flask(__name__)
    app.secret_key = "project4-secret-key"

    full_name = "Vedang Patel"
    student_number = "041146497"

    project_root = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(
        project_root,
        "data",
        "pacific_rim_npr_coastalmarine_migratory_shorebird_habitat_use_2011-2017_data.csv",
    )
    output_dir = os.path.join(project_root, "output")
    os.makedirs(output_dir, exist_ok=True)

    repository = CSVRepository(dataset_path=dataset_path, output_dir=output_dir)
    service = RecordService(repository=repository)
    service.reload_data()

    init_routes(app, service, full_name=full_name, student_number=student_number)
    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)