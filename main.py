"""One Pan, One Perfect Omelette: one-line entry for make.fun.

The program writes exactly one line - One pan, one perfect omelette: exact amounts, timed low-heat steps, the glossy fold, and two variations — sambal kick and garden. - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 952 UTF-8 characters, inside the 1-1000 gate.
"""
import os

LINE = 'THE ONE-PAN OMELETTE (serves 1, 8 minutes). You need: 3 eggs, 1 tbsp milk or water, 1/4 tsp salt, 1 small knob butter (10g), 30g grated cheese, 1 tbsp chopped chives or spring onion. 1) Beat eggs, milk and salt until no streaks remain — 30 seconds, no more. 2) Non-stick pan on medium-low; melt butter until it foams but does not brown (about 1 minute). 3) Pour in eggs; with a spatula, push the edges to the centre 4–5 times over 90 seconds, tilting the pan so runny egg fills the gaps. 4) When the top is just set but glossy (about 2 minutes total), scatter cheese on one half, fold, slide onto a warm plate, rest 1 minute, shower with chives. VARIATION A — Sambal Kick: swap cheese for 1 tsp sambal folded through the eggs and a squeeze of lime at the end. VARIATION B — Garden: add 4 halved cherry tomatoes and a handful of spinach to the pan 30 seconds before the eggs. Rule of the pan: low heat, patience, and off the stove while it still shines.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
