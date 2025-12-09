# Project: Scientific Paper (Education Journal)

## Overview
This repository contains a scientific paper targeting education research journals. The venue has not been finalized, so style files and bibliography templates will be applied from an external source once determined.

## Directory Structure
- `figures/` - Generated figures for the paper (PDF/PNG output)
- `code/` - Python scripts that generate figures from data
- `data/` - Raw data files for analysis
- `internal/` - Internal Claude documentation and notes

## LaTeX Files
- `main.tex` - Main paper document
- `references.bib` - Bibliography database
- `preamble.tex` - Shared packages and macros

## Figure Generation Workflow
1. Place raw data in `data/`
2. Run analysis scripts in `code/`
3. Scripts output figures to `figures/`
4. Include figures in LaTeX with `\includegraphics{figures/...}`

## Python Environment
This project uses `uv` for Python environment management.
- Run `uv sync` to install dependencies
- Key packages: pandas, matplotlib

## Build Instructions
```bash
# Compile the paper
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

## Style Files
Journal style files (.sty, .cls) and bibliography styles (.bst) should be placed in the root directory once the target venue is selected. Update the documentclass and bibliography style in `main.tex` accordingly.

## Conventions
- Use `\label{fig:name}` for figure labels
- Use `\label{tab:name}` for table labels
- Use `\label{sec:name}` for section labels
- Citation keys in `references.bib` use format: `AuthorYear` (e.g., `Smith2024`)
