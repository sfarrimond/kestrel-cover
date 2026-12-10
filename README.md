# Kestrel Cover

![CI](https://github.com/sfarrimond/kestrel-cover/actions/workflows/ci.yml/badge.svg)

Simple renters insurance for college students.

This repository holds:

- the public website (HTML and CSS)
- the quote tool that prices a policy (Python, from Module 7)

**Launching fall semester.**

## Working on the website

Open `site/index.html` in a browser. There is no build step.

Contact: hello@kestrelcover.example

## Quote tool

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python3 quote.py 10000 --bike
pytest
```