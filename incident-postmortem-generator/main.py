import json
import sys
from pathlib import Path


def load_incident_data(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def generate_postmortem_template(data):
    timeline = f"Incident occurred from {data['startTime']} to {data['endTime']}."
    impact_section = f"Impact: {data['impact']}"
    systems_section = f"Affected Systems: {', '.join(data['affectedSystems'])}"
    root_cause = data.get('rootCause', '[To be determined]')
    root_cause_section = f"Root Cause: {root_cause}"

    action_items = data.get('actionItems', [])
    if action_items:
        action_items_section = "Action Items:\n" + "\n".join(f"  {i+1}. {item}" for i, item in enumerate(action_items))
    else:
        action_items_section = "Action Items:\n  - [List preventive measures]"

    return f"""# Incident Postmortem: {data['title']}

## Description
{data['description']}

## Timeline
{timeline}

## Impact
{impact_section}

## Affected Systems
{systems_section}

## Root Cause
{root_cause_section}

## Action Items
{action_items_section}

## Lessons Learned
- [Add key takeaways]

## Prevention
- [Add future prevention steps]
"""


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ['--input', '-i']:
        print('Usage: python main.py --input <path-to-incident-json>')
        sys.exit(1)

    file_path = sys.argv[2]
    if not Path(file_path).exists():
        print(f'File not found: {file_path}')
        sys.exit(1)

    data = load_incident_data(file_path)
    template = generate_postmortem_template(data)
    print(template)


if __name__ == '__main__':
    main()
