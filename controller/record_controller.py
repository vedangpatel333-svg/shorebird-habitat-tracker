"""
Course: CST8002 – Programming Language Research Project
Author: Vedang Patel
Professor: Stanley Pieda
Due Date: 12-04-2026
Description: This module defines all Flask routes for the MVC web application.
It keeps the earlier CRUD, reload, and save features and adds the Project 4
vertical bar chart feature with runtime customization.
References:
[1] N.A, "Flask Intro," N.A N.A N.A. [Online]. Available: https://python-adv-web-apps.readthedocs.io/en/latest/flask.html. [Accessed 27 March 2026].
[2] N.A, "HTTP request methods," N.A N.A N.A. [Online]. Available: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods. [Accessed 27 March 2026].
[3] N.A, "Python Tutorial," N.A N.A N.A. [Online]. Available: https://www.w3schools.com/python/. [Accessed 27 March 2026].
"""

from flask import flash, redirect, render_template, request, url_for


TOP_N_OPTIONS = [5, 10, 15, 20, 25]


def init_routes(app, service, full_name, student_number):
    """
    Register all application routes.
    """

    @app.route("/")
    def home():
        """
        Display the home page with project actions and current record count.
        """
        records = service.get_all_records()
        return render_template(
            "index.html",
            full_name=full_name,
            student_number=student_number,
            records=records,
        )

    @app.route("/records")
    def records():
        """
        Display all in-memory records.
        """
        all_records = service.get_all_records()
        return render_template(
            "records.html",
            full_name=full_name,
            student_number=student_number,
            records=all_records,
        )

    @app.route("/record/<int:index>")
    def record_detail(index):
        """
        Display one record in detail.
        """
        record = service.get_record(index)
        if record is None:
            flash("Record not found.")
            return redirect(url_for("records"))

        return render_template(
            "record_detail.html",
            full_name=full_name,
            student_number=student_number,
            record=record,
            index=index,
        )

    @app.route("/create", methods=["GET", "POST"])
    def create():
        """
        Create a new record.
        """
        columns = service.get_column_names()

        if request.method == "POST":
            data = {column_name: request.form.get(column_name, "").strip() for column_name in columns}
            service.add_record(data)
            flash("Record created successfully.")
            return redirect(url_for("records"))

        return render_template(
            "create.html",
            full_name=full_name,
            student_number=student_number,
            columns=columns,
        )

    @app.route("/edit/<int:index>", methods=["GET", "POST"])
    def edit(index):
        """
        Edit an existing record.
        """
        record = service.get_record(index)
        if record is None:
            flash("Record not found.")
            return redirect(url_for("records"))

        columns = service.get_column_names()

        if request.method == "POST":
            updates = {column_name: request.form.get(column_name, "").strip() for column_name in columns}
            if service.update_record(index, updates):
                flash("Record updated successfully.")
            else:
                flash("Update failed.")
            return redirect(url_for("record_detail", index=index))

        return render_template(
            "edit.html",
            full_name=full_name,
            student_number=student_number,
            columns=columns,
            record=record,
            index=index,
        )

    @app.route("/delete/<int:index>", methods=["POST"])
    def delete(index):
        """
        Delete a record.
        """
        if service.delete_record(index):
            flash("Record deleted successfully.")
        else:
            flash("Invalid index. Delete failed.")
        return redirect(url_for("records"))

    @app.route("/reload", methods=["POST"])
    def reload_data():
        """
        Reload the original dataset into memory.
        """
        service.reload_data()
        count = len(service.get_all_records())
        flash(f"Dataset reloaded successfully. {count} record(s) loaded.")
        return redirect(url_for("home"))

    @app.route("/save", methods=["POST"])
    def save():
        """
        Save the current in-memory records to a new UUID CSV file.
        """
        filename = service.save_to_new_file()
        flash(f"In-memory records saved successfully to output/{filename}.")
        return redirect(url_for("home"))

    @app.route("/chart")
    def chart():
        """
        Display the Project 4 vertical bar chart page.
        """
        group_by = request.args.get("group_by", "Species code")
        area_filter = request.args.get("area", "").strip()

        top_n_value = request.args.get("top_n", "10").strip()
        try:
            top_n = int(top_n_value)
        except ValueError:
            top_n = 10

        chart_data = service.build_chart_data(
            group_by=group_by,
            area_filter=area_filter,
            top_n=top_n,
        )

        return render_template(
            "chart.html",
            full_name=full_name,
            student_number=student_number,
            chart_data=chart_data,
            chart_group_options=service.CHART_GROUP_OPTIONS,
            area_options=service.get_distinct_values("Area"),
            top_n_options=TOP_N_OPTIONS,
        )