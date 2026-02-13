

import ast
from typing import Protocol
from services.retrieval.utlis.utils import compute_next_intake_month

class RetrieverFilter(Protocol):
    key: str
    def apply(self, val, row) -> bool:
        pass

class NextIntakeFilter:
    key = "next_intake_month"

    def apply(self, val, row) -> bool:
        intake_raw = row.get("intake_list", "[]")

        try:
            intake_list = (
                ast.literal_eval(intake_raw)
                if isinstance(intake_raw, str)
                else intake_raw
            )
        except Exception:
            intake_list = []

        next_intake = compute_next_intake_month(
            intake_list,
            row.get("intake_type", "fixed")
        )

        row["next_intake"] = next_intake

        return not (
            (next_intake is None or next_intake < int(val))
            and row.get("is_rolling_intake", 0) != 1
        )


class CourseLevelFilter:
    key = "course_level"

    def apply(self, val, row) -> bool:
        return row.get(self.key, 0) in val
    

class FreeEducationFilter:
    key = "free_education"

    def apply(self, val, row) -> bool:
        return row.get(self.key, 0) in val

    
class GeneralFilter:
    def apply(self, key, val, row) -> bool:
        return (
            str(row.get(key, "")).strip().lower()
            == str(val).strip().lower()
        )

class FilterRegistry:
    def __init__(self, filters):
        self.filters = {f.key: f for f in filters}
        self.general = GeneralFilter()

    def apply(self, key, val, row) -> bool:
        if key in self.filters:
            return self.filters[key].apply(val, row)
        return self.general.apply(key, val, row)
    


class WithoutIELTSFilter:
    key = "without_ielts"

    def apply(self, val, row):
        if not val:
            return True

        text = str(row.get("ielts_tofel", "")).lower()

        return any(x in text for x in [
            "not mandatory",
            "no ielts",
            "without ielts",
            "medium of instruction",
            "moi"
        ])


class FullyFundedFilter:
    key = "fully_funded"

    def apply(self, val, row):
        if not val:
            return True

        if row.get("free_edu_country") == 1:
            return True

        try:
            if float(row.get("course_fees", 0)) == 0:
                return True
        except:
            pass

        scholarship = str(row.get("scholarship", "")).lower()
        return "full" in scholarship


class UniversityNameFilter:
    key = "university"

    def apply(self, val, row) -> bool:
        return (
            str(row.get("university", "")).strip().lower()
            == str(val).strip().lower()
        )
