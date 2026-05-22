"""
Course: CST8002 – Programming Language Research Project
Author: Vedang Patel
Professor: Stanley Pieda
Due Date: 12-04-2026
Description: This file contains unit tests for the RecordService class. It checks
that records can be loaded from the dataset and that the in-memory record count
is valid after reload.
References:
[10] N.A, "pytest: helps you write better programs," N.A N.A N.A. [Online]. Available: https://docs.pytest.org/en/stable/. [Accessed 28 March 2026].
[5] N.A, "csv — CSV File Reading and Writing," N.A N.A N.A. [Online]. Available: https://docs.python.org/3/library/csv.html. [Accessed 27 March 2026].
[6] N.A, "os — Miscellaneous operating system interfaces," N.A N.A N.A. [Online]. Available: https://docs.python.org/3/library/os.html. [Accessed 27 March 2026].
"""

import os
from model.csv_repository import CSVRepository
from model.record_service import RecordService
from model.record import Record


def test_reload_loads_records():
    """
    Test that reload_data() correctly loads records into memory.
    """
    dataset_path = "data/pacific_rim_npr_coastalmarine_migratory_shorebird_habitat_use_2011-2017_data.csv"
    output_dir = "output"
    assert os.path.exists(dataset_path)

    repo = CSVRepository(dataset_path=dataset_path, output_dir=output_dir)
    service = RecordService(repository=repo)

    service.reload_data()
    records = service.get_all_records()

    assert len(records) > 0
    assert isinstance(records[0], Record)


def test_reload_record_count_not_negative():
    """
    Verify that record count is never negative after reload.
    """
    dataset_path = "data/pacific_rim_npr_coastalmarine_migratory_shorebird_habitat_use_2011-2017_data.csv"
    output_dir = "output"

    repo = CSVRepository(dataset_path=dataset_path, output_dir=output_dir)
    service = RecordService(repository=repo)

    service.reload_data()
    records = service.get_all_records()

    assert len(records) >= 0