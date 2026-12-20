# QuickTasks

A tiny, dependency-free command-line task manager. Tasks are stored locally as JSON.

## Requirements

- Python 3.10 or newer
- No runtime dependencies

## Install

From the repository root:

```bash
python -m pip install .
```

## Usage

```bash
quicktasks add "Read a book"
quicktasks add "Finish homework"
quicktasks list
quicktasks done 1
quicktasks remove 2
```

You can also run it without installing:

```bash
PYTHONPATH=src python -m quicktasks add "Try QuickTasks"
PYTHONPATH=src python -m quicktasks list
```

On Windows PowerShell, use `$env:PYTHONPATH = "src"` before the `python -m quicktasks` commands.

## Data location

By default, tasks are saved to `~/.quicktasks/tasks.json`. To use another file, set
the `QUICKTASKS_DATA` environment variable to its path.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Safety and privacy

- No network access, telemetry, accounts, or external services.
- Task data stays in a local JSON file.
- The app does not execute task titles or interpret them as commands.

## License

MIT. See [LICENSE](LICENSE).
