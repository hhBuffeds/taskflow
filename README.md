# TaskFlow

TaskFlow is a simple command-line task management application developed in Python.

It allows users to create, list, complete, delete, and search tasks, as well as display task statistics.

## Features

- Add new tasks.
- List existing tasks.
- Mark tasks as completed.
- Delete tasks.
- Search tasks by keyword (case-insensitive).
- Display task statistics.

## Requirements

- Python 3.10 or later
- pytest

## Installation

Clone the repository:

```bash
git clone https://github.com/hhBuffeds/taskflow.git
cd taskflow
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
pip install pytest
```

## Usage

Add a task:

```bash
python -m taskflow.cli add "Learn Git"
```

List tasks:

```bash
python -m taskflow.cli list
```

Complete a task:

```bash
python -m taskflow.cli done 1
```

Delete a task:

```bash
python -m taskflow.cli delete 1
```

Search tasks:

```bash
python -m taskflow.cli search Git
```

Display statistics:

```bash
python -m taskflow.cli stats
```

## Tests

Run the automated tests with:

```bash
pytest
```

## Project Structure

```text
TaskFlow/
├── taskflow/
│   ├── __init__.py
│   ├── cli.py
│   ├── storage.py
│   └── tasks.py
├── tests/
│   ├── __init__.py
│   └── test_tasks.py
├── .gitignore
├── requirements.txt
├── README.md
└── tasks.json
```

## License

This project was developed as part of a DevOps course assignment.
