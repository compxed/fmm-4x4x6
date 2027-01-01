"""Check the cyclic cuts and block sums without loading the generator, its inputs or its plans."""

from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(HERE.parents[1]))

from construction.window_derivatives.verify import main  # noqa: E402


if __name__ == "__main__":
    main(HERE)
