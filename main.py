"""One pack, one seriously upgraded bowl: charred scallion miso noodles."""
import os, sys
ENTRY = (
"Charred scallion miso bowl, one pack. Broth boost: 1 tsp white miso, 1/2 tsp sesame oil, "
"1/4 tsp black pepper, juice of 1/2 lime. Protein: 1 egg, 60 g shredded cooked chicken. "
"Vegetables: 80 g frozen peas, 40 g spinach, 2 scallions. Toppings: 1 tsp sesame seeds, chilli oil to taste. "
"Steps: 1) Boil the egg 6 min 30 s; cool, peel. 2) Boil 500 ml water; cook noodles 2 min 30 s on high heat, peas in for the last 1 min. "
"3) Char scallions in a dry pan on high heat 2 min until blackened at the edges; slice. 4) Off the heat, stir miso, sesame oil, pepper and seasoning packet into 350 ml noodle water; "
"add noodles, peas, spinach, chicken; rest 30 s to wilt. 5) Top with halved egg, scallions, sesame seeds, chilli oil. Variations: swap chicken for 60 g tinned tuna plus 1 tsp grated ginger; "
"or 80 g firm tofu plus 1 tsp soy sauce. Tips: keep miso off the boil so it stays savoury, not bitter; undercook noodles 30 s, they soften in the broth; "
"add lime last so it tastes bright, not sour."
)
MAX_LEN = 1000
REQUIRED_PARTS = ("one pack", "Broth boost:", "Protein:", "Vegetables:", "Toppings:")
REQUIRED_STEPS = ("Steps:", "6 min 30 s", "Variations:", "Tips:")
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr); raise SystemExit(1)
def validate_shape(line):
    if line.strip() == "": reject("recipe is blank")
    if len(line) > MAX_LEN: reject(f"recipe runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("recipe carries a control character")
    try: line.encode("utf-8")
    except UnicodeEncodeError: reject("recipe is not encodable as UTF-8")
def validate_parts(line):
    if missing := [w for w in REQUIRED_PARTS if w not in line]: reject(f"recipe must keep {missing[0]}")
def validate_steps(line):
    if missing := [w for w in REQUIRED_STEPS if w not in line]: reject(f"recipe must keep {missing[0]}")
def check_entry(line):
    validate_shape(line); validate_parts(line); validate_steps(line)
def emit(path):
    with open(path, "wb") as fh: fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"); os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt"); emit(path); confirm(path)
if __name__ == "__main__":
    main()
