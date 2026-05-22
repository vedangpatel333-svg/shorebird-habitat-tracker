

from dataclasses import dataclass


@dataclass
class Record:
    """
    Represent one bird observation record.
    """

    site_identification: str = ""
    area: str = ""
    visit_date: str = ""
    start_time: str = ""
    species_code: str = ""
    count: str = ""

    def get(self, key: str, default: str = "") -> str:
        """
        Return a value by dataset column name.
        """
        mapping = {
            "Site identification": self.site_identification,
            "Area": self.area,
            "Visit date": self.visit_date,
            "Start time": self.start_time,
            "Species code": self.species_code,
            "Count": self.count,
        }
        return mapping.get(key, default)

    def to_dict(self) -> dict:
        """
        Convert the record into a dictionary using dataset column names.
        """
        return {
            "Site identification": self.site_identification,
            "Area": self.area,
            "Visit date": self.visit_date,
            "Start time": self.start_time,
            "Species code": self.species_code,
            "Count": self.count,
        }