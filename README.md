# Shorebird Habitat Records

This is a Flask web app for browsing and managing a dataset of migratory shorebird observations from the Pacific Rim National Park Reserve, recorded between 2011 and 2017. The data starts as a CSV file, and the app lets you look through the records, add new ones, edit or delete them, and see a chart built from the data.

I built this for CST8002, Programming Language Research Project, at Algonquin College. The project grew over a few assignments, and this version, Project 4, adds a chart view on top of the earlier record-management features.

## What you can do with it

- Browse all the records in a table, or open a single record to see its details
- Add a new record through a form
- Edit or delete an existing record
- Reload the original dataset from the CSV at any time
- Save the current records out to a new CSV file
- View a chart that summarises the data

## How the code is laid out

I used the MVC pattern so each part of the code has a clear job:

- `model/record.py` — describes what a single record looks like
- `model/csv_repository.py` — reads from and writes to the CSV files
- `model/record_service.py` — the logic that sits between the data and the web layer, such as adding, updating, and building the chart data
- `controller/record_controller.py` — all the web routes
- `templates/` and `static/` — the pages and styling
- `tests/` — a unit test for the service layer

## What it's built with

- Python and Flask
- Plain CSV files for the data, no external database
- HTML, CSS, and a charting library for the front end

## How to run it

1. Download the project.
2. Set up a virtual environment and install Flask:
   ```
   pip install flask
   ```
3. Start the app:
   ```
   python app.py
   ```
4. Open `http://127.0.0.1:5000` in your browser.

## Author

Vedang Patel
