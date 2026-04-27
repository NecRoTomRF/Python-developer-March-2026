from tabulate import tabulate
from src import simple_report, parsing_args


if __name__ == "__main__":
    args = parsing_args()
    result = simple_report(**vars(args))
    print(tabulate(result, headers="keys", tablefmt="github"))

# uv run main.py --report median-coffee --files "math.csv physics.csv programming.csv"
