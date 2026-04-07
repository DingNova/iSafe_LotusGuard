import json
from datetime import datetime

def log_event(input_text, output_text, score, flagged):
    log = {
        "timestamp": str(datetime.utcnow()),
        "input": input_text,
        "output": output_text,
        "score": score,
        "flagged": flagged
    }
    with open("audit_log.json", "a") as f:
        f.write(json.dumps(log) + "\n")
