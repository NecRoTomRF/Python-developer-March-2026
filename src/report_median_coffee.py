from csv import DictReader
from dataclasses import dataclass
from typing import TypedDict
from pathlib import Path
from statistics import median
from collections import defaultdict
from .logger import logger


class RawData(TypedDict):
    student: str
    coffee_spent: list[int]


class ReportData(TypedDict):
    student: str
    median_coffee: float


@dataclass
class MedianCoffee:
    path_list: list[Path]

    def report(self) -> list[ReportData]:
        raw_result: defaultdict[str, RawData] = defaultdict(
            lambda: {"student": "", "coffee_spent": []}
        )
        for path in self.path_list:
            with open(path, mode="r", encoding="utf-8") as csv_file:
                iterable_csv_file = DictReader(csv_file)
                for row in iterable_csv_file:
                    name = str(row["student"])

                    try:
                        coffee_spent = int(row["coffee_spent"])
                    except ValueError as e:
                        logger.warning(
                            f'Значение "coffee_spent": {row["coffee_spent"]} {e}'
                        )
                        continue

                    if not raw_result[name]["student"]:
                        raw_result[name]["student"] = name
                    raw_result[name]["coffee_spent"].append(coffee_spent)

                    logger.debug(f"{raw_result[name]}")

        result: list[ReportData] = [
            ReportData(
                student=item["student"],
                median_coffee=median(item["coffee_spent"]),
            )
            for item in raw_result.values()
        ]
        result = sorted(result, key=lambda x: x["median_coffee"], reverse=True)
        return result
