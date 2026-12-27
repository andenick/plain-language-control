# Review a rewrite for information loss

Run the checker on two UTF-8 files. Add exact phrases for critical units, actors and exceptions. The command writes only a JSON list of issue categories and the review requirement.

```sh
python3 -I -B examples/fidelity.py original.txt revision.txt --keep "at least 12 cm"
python3 -I -B tests/test_fidelity.py
python3 -I -B tests/verify_package.py
```

Exit 0 means the protected features matched. Exit 1 asks for review of a changed feature. Exit 2 indicates an invalid input or an absent required phrase in the original. Human review is always required for meaning, tone and audience fit.

The checker compares counts of number tokens, condition words and verbatim snippets in simple quotes, backticks or code fences. A plain-language paraphrase may trigger a conservative warning. The checker cannot infer who owes a duty, detect every exception or align a number with its noun. Use the exact-phrase option where a swap or unit change matters.

Each row in cases.json contains an identifier, the original, a revised draft, the phrases to preserve and a pair of strings. Replacing the first string with the second seeds a deliberate defect. The tests require all 12 intact revisions to pass and all 12 changed revisions to raise flags. The examples exercise the calibration guidance separately from the generated plugin.
