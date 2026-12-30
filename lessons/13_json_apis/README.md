# Lesson 13 — JSON and APIs

JSON is a common text format for exchanging structured data. Python's `json` module converts between JSON text and Python values.

```python
import json

student = {"name": "Asha", "marks": [82, 91]}
text = json.dumps(student, indent=2)
restored = json.loads(text)
print(restored["name"])
```

- `dumps/loads`: convert to/from JSON strings.
- `dump/load`: write/read JSON files.

An API lets programs communicate. An HTTP response includes a status code, headers, and a body. Learn GET requests first; respect terms, rate limits, and privacy.

```python
import json
from urllib.request import urlopen

with urlopen("https://api.github.com", timeout=10) as response:
    data = json.load(response)
    print(data.get("current_user_url"))
```

Network access may not be available in every environment. Never commit API keys or tokens.

## Practice
1. Save and load a student record as JSON.
2. Store a task list in JSON.
3. Inspect a public API response.
4. Handle invalid JSON and network errors.
5. Explain JSON vs a Python dictionary.

- [ ] I can read and write JSON.
- [ ] I understand a basic GET request.
- [ ] I can handle common API errors.
