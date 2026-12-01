import importlib
import typer

def main(day: int, part: int, sample: bool = False):
    module = importlib.import_module(f'day{day:02d}')
    func = getattr(module, f'part{part}')
    filename = 'sample_input.txt' if sample else 'input.txt'
    input_file = f'day{day:02d}/{filename}'
    func(input_file)

if __name__ == '__main__':
    typer.run(main)
