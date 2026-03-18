# Mini Performance Lab

A small local performance lab built with Flask and a browser test page.

## What it does

- Simulates poor performance patterns in a browser page
- Collects RUM-style metrics with the Performance API
- Stores results in a local JSONL log file
- Shows a simple dashboard for trends and summary statistics

## Project structure

```text
mini-performance-lab/
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
├── data/
│   └── rum_logs.jsonl
└── static/
    ├── index.html
    └── dashboard.html
```

## Metrics captured

- TTFB
- DOM Content Loaded
- Page Load
- FCP
- LCP
- CLS
- INP-style interaction delay

## Run locally

### 1. Create and activate a virtual environment

#### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

#### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the Flask app

```bash
python app.py
```

### 4. Open the lab

- Test page: `http://127.0.0.1:5000/`
- Dashboard: `http://127.0.0.1:5000/dashboard`
- Raw results: `http://127.0.0.1:5000/results`
- Summary: `http://127.0.0.1:5000/summary`

## How to use it

1. Open the test page.
2. Reload a few times.
3. Click the heavy interaction button.
4. Open the dashboard.
5. Observe how LCP, CLS, and INP change across samples.

## GitHub setup

Create a new empty repo on GitHub, then run:

```bash
git init
git add .
git commit -m "Initial commit: mini performance lab"
git branch -M main
git remote add origin <YOUR_GITHUB_REPO_URL>
git push -u origin main
```

## Ideas for v2

- Store samples in SQLite
- Add histograms and percentile views
- Group metrics by page URL
- Add Lighthouse synthetic runs
- Compare lab and field data side by side
