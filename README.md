# Code Review Agent

A command-line code review agent powered by the Anthropic API. Reviews Python, JavaScript, 
and Java files against a defined skill and outputs the findings to the console or saves them 
as a timestamped report.

## Features

- Reviews a single file or an entire directory
- Uses a customizable review skill (prompt) to guide the review
- Output to console or saved as a timestamped report in `reports/`
- Restricts file access to a configurable base directory for security

## Prerequisites

- Python 3.12+
- An Anthropic API key

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/viraj/code-review-agent.git
   cd code-review-agent
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root:
   ```
   ANTHROPIC_API_KEY=your_api_key_here
   SKILL_PATH=/path/to/your/skill.md
   ALLOWED_BASE_DIR=/path/to/directory/you/want/to/review
   ```

## Usage

**Print review to console:**
```bash
python -m src.review /path/to/file_or_directory
```

**Save review as a report:**
```bash
python -m src.review /path/to/file_or_directory --save
```

Reports are saved to the `reports/` folder with a timestamp in the filename.

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `ANTHROPIC_API_KEY` | Yes | Your Anthropic API key |
| `SKILL_PATH` | Yes | Path to the review skill (prompt) file |
| `ALLOWED_BASE_DIR` | No | Restricts file access to this directory (defaults to current working directory) |

## Project Structure

```
code-review-agent/
    src/
        review.py         # Entry point — orchestrates the review
        file_reader.py    # Reads files/directories safely
        report_writer.py  # Outputs results to console or file
    tests/                # Unit tests
    reports/              # Generated review reports (git ignored)
```
