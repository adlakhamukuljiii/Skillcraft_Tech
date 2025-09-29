Password Strength Tool

Assess the strength of a password based on length, character variety (upper/lower/digit/special), and common patterns. Outputs a 0–100 score, verdict, and suggestions.

Requirements
- Python 3.8+

Usage
From the repo root (`C:\Users\mukul\OneDrive\Desktop\skillcraft`):

1) Direct argument (visible in shell history):
```
python .\password_strength_tool\password_strength.py "YourPassword123!"
```

2) Secure prompt (recommended, no echo):
```
python .\password_strength_tool\password_strength.py --no-echo
```

3) Regular prompt (echoed):
```
python .\password_strength_tool\password_strength.py
```

Example Output
```
Score: 86/100
Verdict: Excellent
Suggestions:
(No suggestions)
```

Frontend
- Open the HTML file directly in your browser:
```
file:///C:/Users/mukul/OneDrive/Desktop/skillcraft/password_strength_tool/index.html
```
- Type a password to see live score, verdict, and suggestions. Toggle visibility with the Show/Hide button.


