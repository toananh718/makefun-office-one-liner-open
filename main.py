from pathlib import Path

JOKE = "My performance review said I need to be more visible, so now I reply-all to everything, including the email about the broken lift."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
# not only white space, and a single sentence. Fail loudly here
# instead of writing an entry the scorer would reject.
assert 1 <= len(JOKE) <= 280, f"joke is {len(JOKE)} chars, gate needs 1-280"
assert JOKE.strip(), "joke must not be only white space"
assert JOKE.count(".") == 1 and JOKE.endswith("."), "joke must be one sentence"

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(JOKE, encoding="utf-8")
print(JOKE)
