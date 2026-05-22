

from collections import defaultdict
from typing import Dict, List, Optional

from model.csv_repository import CSVRepository
from model.record import Record


class RecordService:
    """
    Business logic for managing dataset records in memory.
    """

    COLUMN_NAMES = [
        "Site identification",
        "Area",
        "Visit date",
        "Start time",
        "Species code",
        "Count",
    ]

    CHART_GROUP_OPTIONS = [
        "Species code",
        "Area",
        "Site identification",
        "Visit date",
    ]

    def __init__(self, repository: CSVRepository):
        """
        Initialize the service with a repository dependency.
        """
        self._repo = repository
        self._records: List[Record] = []

    def get_column_names(self) -> List[str]:
        """
        Return a copy of the dataset column names.
        """
        return self.COLUMN_NAMES.copy()

    def reload_data(self) -> None:
        """
        Reload all dataset records into memory.
        """
        self._records = self._repo.load_records()

    def save_to_new_file(self) -> str:
        """
        Save the current in-memory records to a new UUID CSV file.
        """
        return self._repo.save_records_to_new_uuid_file(self._records)

    def get_all_records(self) -> List[Record]:
        """
        Return all records currently stored in memory.
        """
        return list(self._records)

    def get_record(self, index: int) -> Optional[Record]:
        """
        Return one record by index or None if the index is invalid.
        """
        if 0 <= index < len(self._records):
            return self._records[index]
        return None

    def add_record(self, record_data: Dict[str, str]) -> None:
        """
        Add a new record using the dataset column names from the UI form.
        """
        self._records.append(
            Record(
                site_identification=record_data.get("Site identification", ""),
                area=record_data.get("Area", ""),
                visit_date=record_data.get("Visit date", ""),
                start_time=record_data.get("Start time", ""),
                species_code=record_data.get("Species code", ""),
                count=record_data.get("Count", ""),
            )
        )

    def update_record(self, index: int, updates: Dict[str, str]) -> bool:
        """
        Update one record. Empty submitted values keep the old value.
        """
        if not (0 <= index < len(self._records)):
            return False

        record = self._records[index]

        def choose(new_value: str, old_value: str) -> str:
            return old_value if new_value == "" else new_value

        record.site_identification = choose(updates.get("Site identification", ""), record.site_identification)
        record.area = choose(updates.get("Area", ""), record.area)
        record.visit_date = choose(updates.get("Visit date", ""), record.visit_date)
        record.start_time = choose(updates.get("Start time", ""), record.start_time)
        record.species_code = choose(updates.get("Species code", ""), record.species_code)
        record.count = choose(updates.get("Count", ""), record.count)
        return True

    def delete_record(self, index: int) -> bool:
        """
        Delete a record by index.
        """
        if 0 <= index < len(self._records):
            del self._records[index]
            return True
        return False

    def get_distinct_values(self, column_name: str) -> List[str]:
        """
        Return sorted distinct non-empty values for one dataset column.
        """
        if column_name not in self.COLUMN_NAMES:
            return []

        values = {
            record.get(column_name, "").strip()
            for record in self._records
            if record.get(column_name, "").strip()
        }
        return sorted(values)

    def build_chart_data(
        self,
        group_by: str,
        area_filter: str = "",
        top_n: int = 10,
    ) -> Dict[str, object]:
        """
        Build vertical bar chart data by grouping matching records and summing Count.
        """
        if group_by not in self.CHART_GROUP_OPTIONS:
            group_by = "Species code"

        if top_n < 1:
            top_n = 10
        if top_n > 25:
            top_n = 25

        filtered_records: List[Record] = []
        for record in self._records:
            if area_filter and record.area != area_filter:
                continue
            filtered_records.append(record)

        totals = defaultdict(int)
        for record in filtered_records:
            group_value = record.get(group_by, "Unknown") or "Unknown"
            totals[group_value] += self._safe_count(record.count)

        sorted_totals = sorted(totals.items(), key=lambda item: (-item[1], item[0]))[:top_n]

        return {
            "labels": [label for label, _ in sorted_totals],
            "values": [value for _, value in sorted_totals],
            "filtered_record_count": len(filtered_records),
            "group_by": group_by,
            "top_n": top_n,
            "area_filter": area_filter,
        }

    @staticmethod
    def _safe_count(value: str) -> int:
        """
        Convert Count to an integer. Invalid values become zero.
        """
        try:
            return int(str(value).strip())
        except (TypeError, ValueError):
            return 0