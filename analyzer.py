import json


clean_content = {}

with open("app.log", "r", encoding="utf-8") as app_file:
    for line in app_file:
        line = line.strip()
        if ":" not in line:
            continue
        parts = line.split(":", 1)
        log_level = parts[0]
        if log_level in clean_content:
            clean_content[log_level] += 1
        else:
            clean_content[log_level] = 1
with open("report.json", "w", encoding="utf-8") as f:
    json.dump(clean_content, f, ensure_ascii=False, indent=2)