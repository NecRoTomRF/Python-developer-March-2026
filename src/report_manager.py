import argparse
from typing import Protocol, Type
from pathlib import Path
from .report_median_coffee import MedianCoffee
from .logger import logger


class Report(Protocol):
    def report(self): ...


class ReportManager:
    """Возвращает экземпляр класса отчёта"""

    _reports_dict: dict[str, Type[Report]] = {"median-coffee": MedianCoffee}

    @classmethod
    def get_report_cls(cls, report_name: str) -> Type[Report]:

        logger.debug(f"Принято имя отчёта {report_name}")

        try:
            retcls = cls._reports_dict[report_name]
            logger.debug(
                f"Имя отчёта ({report_name}) валидно , return {retcls}"
            )
            return retcls
        except KeyError:
            logger.error(
                f"Имя отчёта ({report_name}) не найдено в:\n{[' | '.join(cls._reports_dict.keys())]}"
            )
            raise


def get_report(report_name: Report):
    return report_name.report()


def path_checker(csv_files: str) -> list[Path]:
    csv_files_list = csv_files.split()

    project_path = Path.cwd()
    logger.debug(f"Текущая корневая директория {project_path}")

    returned_paths: list[Path] = []
    for csv_file in csv_files_list:
        absolute_path = (project_path / csv_file).resolve()

        if absolute_path.exists() and absolute_path.is_file():
            returned_paths.append(absolute_path)
            logger.info(f"Файл найден {csv_file}")
        else:
            logger.warning(f"Файл не найден {csv_file}")

    if not returned_paths:
        logger.error(f"Файлы {csv_files_list} не найдены")
        raise FileNotFoundError(f"Файлы {csv_files_list} не найдены")

    logger.info(
        f"Найдены файлы:\n{'\n'.join(str(path) for path in returned_paths)}"
    )
    return returned_paths


def parsing_args():
    get_script = argparse.ArgumentParser(
        description="Парсинг аргументов для получения отчёта",
        epilog='Пример: --report median-coffee --files "math.csv physics.csv programming.csv"',
    )
    get_script.add_argument(
        "-r", "--report", type=str, default=None, help="Название отчёта"
    )
    get_script.add_argument(
        "-f",
        "--files",
        type=str,
        default=None,
        help="Названия csv-файлов для чтения",
    )

    try:
        args = get_script.parse_args()
        assert all(arg is not None for arg in vars(args).values())
        return args
    except SystemExit:
        logger.error(
            'Неуказанный элемент, ожидается:\n--report <имя отчёта> --files "<имена файлов>"'
        )
        raise
    except AssertionError:
        logger.error(
            'Неуказанный элемент, ожидается:\n--report <имя отчёта> --files "<имена файлов>"'
        )
        raise
