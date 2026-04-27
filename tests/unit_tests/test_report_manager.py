import pytest
import sys
from src.report_manager import ReportManager, path_checker, parsing_args


class TestClass():
    ...


@pytest.mark.parametrize("test_reports_dict", [({"median-coffee": ReportManager, "test-class": TestClass})])
@pytest.mark.parametrize("report_name, expected_value, expect_error", [
    pytest.param("median-coffee", ReportManager, False, id="valid_name"),
    pytest.param("test-class", TestClass, False, id="valid_name"),
    pytest.param("uncorrected-report", None, True, id="non_valid_name"),
    pytest.param("", None, True, id="empty_name")
])
@pytest.mark.unit
def test_report_manager(report_name, expected_value, expect_error, test_reports_dict, mocker):
    
    mocker.patch.object(ReportManager, "_reports_dict", test_reports_dict)

    if expect_error:
        with pytest.raises(KeyError):
            ReportManager.get_report_cls(report_name)
    else:
        assert ReportManager.get_report_cls(report_name) is expected_value


@pytest.mark.parametrize("input_paths, expected_filenames, expect_error", [
    pytest.param("file0.csv file1.csv file2.csv",
                ["file0.csv", "file1.csv", "file2.csv"],
                False, id="full_correct_paths"),
    pytest.param("file1.csv file4.csv file2.csv",
                ["file1.csv", "file2.csv"],
                False, id="non_full_correct_paths"),
    pytest.param("file7.csv file8.csv file9.csv",
                [],
                True, id="uncorrect_paths"),
    pytest.param(" ",
                [],
                True, id="char_paths"),
])
@pytest.mark.unit
def test_path_checker(input_paths, expected_filenames, expect_error, temporary_dir_with_csv_files, mocker):
    fake_paths = temporary_dir_with_csv_files
    fake_filenames = {f.name for f in fake_paths}

    mocker.patch("pathlib.Path.cwd", return_value=fake_paths[0].parent)
    
    if expect_error:
        with pytest.raises(FileNotFoundError):
            path_checker(input_paths)
    else:
        result = path_checker(input_paths)
        result_filenames = [path.name for path in result]
        assert set(result_filenames) == set(expected_filenames)


@pytest.mark.parametrize("input_command, expected_value, expect_error",[
    pytest.param(["--report", "median-coffee", "--files", "file0 file1 file2"],
                 {"--report": "median-coffee", "--files": "file0 file1 file2"},
                  0, id="valid_command"),
    pytest.param(["--files", "file0 file1 file2"],
                 {"--report": "median-coffee", "--files": "file0 file1 file2"},
                  "AssertionError", id="no_value_after_flag"),
    pytest.param(["--report", "--files", "file0 file1 file2"],
                 {"--report": "median-coffee", "--files": "file0 file1 file2"},
                  "SystemExit", id="no_flag"),
    pytest.param([],
                 {"--report": "median-coffee", "--files": "file0 file1 file2"},
                  "AssertionError", id="no_flag"),
])
@pytest.mark.unit
def test_parsing_args(input_command, expected_value, expect_error, mock_argv):
    sys.argv = ["myscript.py"] + input_command

    match expect_error:
        case "SystemExit":
            with pytest.raises(SystemExit):
                parsing_args()
        case "AssertionError":
            with pytest.raises(AssertionError):
                parsing_args()
        case 0:
            result = parsing_args()
            assert result.files == expected_value["--files"]
            assert result.report == expected_value["--report"]
