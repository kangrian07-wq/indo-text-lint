# indo-text-lint

Lint stiff, literal-translation Indonesian in AI-generated text.

LLMs often write Indonesian like word-for-word English:
*"melakukan pengelolaan terhadap data"* instead of *"mengelola data"*.
This linter flags 20+ of those patterns and suggests the natural phrasing,
with a fluency score.

## Try it in 1 minute

No dependencies. Python 3.9+.

```sh
python3 indo_text_lint.py examples/stiff.txt
cat artikel.txt | python3 indo_text_lint.py --json
```

```text
baris 1: "melakukan pengelolaan terhadap" -> gunakan kata kerja langsung
baris 1: "adalah merupakan" -> pilih salah satu: adalah / merupakan
baris 1: "dikarenakan" -> karena

Skor keluwesan: 0/100 (7 temuan)
```

## Use cases

- QA pass for Indonesian AI content before publishing
- Reviewing machine-translated UI strings and articles
- A fast, offline first check before human editing

Rules live in one readable list in `indo_text_lint.py` — pull requests
with new patterns (and a test) are welcome.

## Tests

```sh
python3 -m unittest -q
```

MIT licensed.
