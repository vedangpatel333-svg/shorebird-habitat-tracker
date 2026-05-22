

from __future__ import annotations

import csv
import os
import uuid
from typing import List, Optional

from model.record import Record


class CSVRepository:
    """
    Load records from the dataset and save records to a new output file.
    """

    DATASET_HEADERS = [
        "Site identification",
        "Area",
        "Visit date",
        "Start time",
        "Species code",
        "Count",
    ]

    def __init__(self, dataset_path: str, output_dir: str):
        """
        Initialize dataset and output file paths.
        """
        self.dataset_path = dataset_path
        self.output_dir = output_dir

    def load_records(self, limit: Optional[int] = None) -> List[Record]:
        """
        Load records from the dataset.

        Row 1 is the English header.
        Row 2 is the French duplicate header and is skipped.
        """
        def _read(encoding_name: str) -> List[Record]:
            records: List[Record] = []

            with open(self.dataset_path, newline="", encoding=encoding_name) as csv_file:
                reader = csv.reader(csv_file)

                # Skip English header row
                next(reader, None)

                # Skip French duplicate header row
                next(reader, None)

                for row in reader:
                    if not row:
                        continue
                    if len(row) < 6:
                        continue

                    records.append(
                        Record(
                            site_identification=row[0].strip(),
                            area=row[1].strip(),
                            visit_date=row[2].strip(),
                            start_time=row[3].strip(),
                            species_code=row[4].strip(),
                            count=row[5].strip(),
                        )
                    )

                    if limit is not None and len(records) >= limit:
                        break

            return records

        try:
            return _read("utf-8-sig")
        except UnicodeDecodeError:
            return _read("latin-1")
        except FileNotFoundError as exc:
            raise FileNotFoundError(f"Dataset not found: {self.dataset_path}") from exc

    def save_records_to_new_uuid_file(self, records: List[Record]) -> str:
        """
        Save records to output/<uuid>.csv and return the generated filename.
        """
        os.makedirs(self.output_dir, exist_ok=True)

        filename = f"{uuid.uuid4()}.csv"
        file_path = os.path.join(self.output_dir, filename)

        with open(file_path, "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(self.DATASET_HEADERS)

            for record in records:
                writer.writerow([
                    record.site_identification,
                    record.area,
                    record.visit_date,
                    record.start_time,
                    record.species_code,
                    record.count,
                ])

        return filename