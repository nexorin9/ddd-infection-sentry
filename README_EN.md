# DDD-Infection Sentry: Antimicrobial DDD Early Warning System

## Project Overview

Integrates inpatient antimicrobial DDD (Defined Daily Dose) time-series data, uses EWMA control charts to establish historical baselines, and issues early warning signals before infection control data is generated—enabling the infection control department and clinical pharmacy to intervene proactively.

## Core Features
- Antimicrobial DDD time-series data simulation
- EWMA control chart baseline engine
- Leading indicator detection (DDD spike → infection risk)
- CLI color-coded alert reports
- Web visualization dashboard

## Tech Stack
- Python (core engine)
- TypeScript/Node.js (CLI + Web visualization)

## Quick Start
```bash
# Install dependencies
pip install -r requirements.txt
npm install

# Run CLI
node dist/cli/index.js analyze --input data/ddd_data.csv

# Start Web service
npm run web
```

## Usage

### Dependency Installation

```bash
# Python dependencies
pip install -r requirements.txt

# Node.js dependencies
npm install
```

### Data Simulation

```bash
python src/python/data_simulator.py
```

### CLI Analysis

```bash
# Build TypeScript
npm run build

# Run analysis
node dist/cli/index.js analyze --input data/ddd_data.csv
```

### Web Service

```bash
npm run web
# Visit http://localhost:3000
```

### Testing

```bash
# EWMA algorithm test
python tests/test_ewma.py

# Alert engine test
python tests/test_alerter.py
```

---

## Support the Author

If you find this project helpful, feel free to buy me a coffee! ☕

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| Chain | Address |
|-------|---------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
