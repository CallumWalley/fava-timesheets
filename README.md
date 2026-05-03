# fava-timesheets

A Fava extension for integrating beancount-timesheets, providing a GUI for timesheet filing and config editing.

## Installation

1. Clone this repository and the beancount-timesheets package should be present as a subdirectory or symlink:

    ```sh
    git clone <this-repo-url>
    cd fava-timesheets
    # Ensure beancount-timesheets/ is present in this directory
    ```

2. (Recommended) Create and activate a virtual environment:

    ```sh
    python -m venv .venv
    source .venv/bin/activate
    ```

3. Install the extension and dependencies:

    ```sh
    pip install -e .
    ```

    This installs this package's Python dependencies.

4. Install beancount-timesheets from local source (required):

     ```sh
     pip install -e ./beancount-timesheets
     ```

## Usage

1. Add the extension to your Beancount file:

    ```beancount
    1900-01-01 custom "fava-extension" "fava_timesheets.extension"
    ```

2. Start Fava as usual:

    ```sh
    fava your-ledger.beancount
    ```

3. Open the Timesheets extension from Fava's sidebar (URL shape: `/<bfile>/extension/Timesheets/`).

## Debugging Quick Start

This repository now includes a minimal fixture under `example/`:

- `example/debug-ledger.beancount`: ledger to open in Fava
- `example/beancount-timesheets-config.yml`: config discovered by the extension
- `example/timesheet.beancount`: sample hours to file
- `example/generated-ledger.beancount`: target file for generated invoice summary entries

Run Fava against the fixture:

```sh
fava example/debug-ledger.beancount
```

Or use the included VS Code launch configuration named `Fava example ledger`.

To exercise the filing flow:

1. Open the Timesheets extension in Fava.
2. Confirm `timesheetPath` is `example/timesheet.beancount`.
3. Click `File Timesheet`.

After filing:

- the original entry is archived under `example/filed/`
- a summary entry is appended to `example/generated-ledger.beancount`
- `example/timesheet.beancount` is reset to the default template

## Development & Testing

- To run tests:

    ```sh
    python -m pytest
    ```

- To update dependencies, edit `pyproject.toml` and reinstall with pip.

## Requirements
- Python 3.8+
- Fava
- beancount-timesheets (local directory)

---

For more details, see the code and templates in this repository.
