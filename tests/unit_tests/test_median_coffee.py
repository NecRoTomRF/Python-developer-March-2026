import pytest
import csv

from src.report_median_coffee import MedianCoffee


@pytest.mark.parametrize("test_data, expected_result, should_raise",
    [
        (
            [
                ['Алексей Смирнов', '2024-06-01', '450', '4.5', '12', 'норм', 'Математика'],
                ['Алексей Смирнов', '2024-06-02', '500', '4.0', '14', 'устал', 'Математика'],
                ['Алексей Смирнов', '2024-06-03', '550', '3.5', '16', 'зомби', 'Математика']
            ],
            {'student': 'Алексей Смирнов', 'median_coffee': 500}, False
        ),
        (
            [
                ['Дарья Петрова', '2024-06-01', '200', '7.0', '6', 'отл', 'Математика'],
                ['Дарья Петрова', '2024-06-02', '250', '6.5', '8', 'норм', 'Математика'],
                ['Дарья Петрова', '2024-06-03', '300', '6.0', '9', 'норм', 'Математика']
            ],
            {'student': 'Дарья Петрова', 'median_coffee': 250}, False
        ),
        (
            [
                ['Иван Кузнецов', '2024-06-01', '600', '3.0', '15', 'зомби', 'Математика'],
                ['Иван Кузнецов', '2024-06-02', '650', '2.5', '17', 'зомби', 'Математика'],
                ['Иван Кузнецов', '2024-06-03', 'ascii', '2.0', '18', 'не выжил', 'Математика'],
                ['Иван Кузнецов', '2024-06-03', '700', '2.0', '18', 'не выжил', 'Математика']
            ],
            {'student': 'Иван Кузнецов', 'median_coffee': 650}, False
        )
    ]
)
@pytest.mark.parametrize("header",
    [(['student', 'date', 'coffee_spent', 'sleep_hours', 'study_hours', 'mood', 'exam'])]
    )
@pytest.mark.smoke
def test_median_coffee(header, test_data, expected_result, should_raise, tmp_path, mocker):
    temp_csv_path = tmp_path / "temp_csv_file.csv"
    
    with open(temp_csv_path, mode="w", encoding="utf-8", newline="") as temp_scv_file:
        temp_file = csv.writer(temp_scv_file)
        temp_file.writerow(header)
        temp_file.writerows(test_data)

    report_class = MedianCoffee(path_list=[temp_csv_path])
    
    if should_raise:
        with pytest.raises(ValueError):
            result = report_class.report()
    else:
        result = report_class.report()
        assert (boolres1 := result[0]['student'] == expected_result['student'])
        assert (boolres2 := int(result[0]['median_coffee']) == int(expected_result['median_coffee']))
        assert boolres1 and boolres2
