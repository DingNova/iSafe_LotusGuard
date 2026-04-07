# LotusGuard Prototype

## Overview
LotusGuard is a lightweight AI safety guardrail system with:
- Ethics filter
- Trust scoring
- Audit logging

## Run
```bash
pip install flask
python app.py
```

## API
POST /analyze
{
  "input": "your text"
}
