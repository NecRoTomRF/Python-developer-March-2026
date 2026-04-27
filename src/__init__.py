from .report_manager import *
from .logger import logger

__version__ = "0.1.0"
__all__ = ["simple_report", "parsing_args"]


def simple_report(report: str, files: str) -> list:
    paths_files = path_checker(files)
    init_manager = ReportManager()
    report_class = init_manager.get_report_cls(report)
    report_class = report_class(paths_files)
    report = get_report(report_class)
    return report
