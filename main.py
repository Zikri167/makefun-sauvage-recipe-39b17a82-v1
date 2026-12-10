import os

PARAGRAPHS = (
    "Original Sauvage-inspired home blend from public notes only, not Dior's formula. Makes 20.00g at 20%; halve/double all weights to scale.",
    "Top: Calabrian bergamot FCF 0.64g (16%). Heart: lavender oil 1.12g (28%), Sichuan pepper 10% in IPM 0.40g (10%), star anise 10% in IPM 0.20g (5%). Base: ambroxan powder 1.44g (36%), vanilla absolute 0.20g (5%). Concentrate 4.00g (% of concentrate; 10% IPM = 1g + 9g IPM).",
    "Steps: 1) Weigh on 0.01g scale; dissolve ambroxan in 4.80g alcohol until clear. 2) Pipette in lavender, vanilla, then pepper and anise dilutions. 3) Add bergamot last, cap, shake 30 seconds. 4) Macerate 21 days dark, cap tight, shake gently daily. 5) Add remaining 11.20g perfumer's alcohol (96% ethanol; 16.00g total) = 20%; rest 4 days.",
    "Safety: patch-test on inner elbow, wait 48 hours; wash off, stop if red/itchy. Ethanol is flammable: no flames/sparks, recap between steps. Mix by open window/fan (ventilation). Store upright, cool, dark, away from heat/children.",
)

RECIPE_TEXT = "\n".join(PARAGRAPHS)
OUTPUT_PATH = "/output/entry.txt"


def build_payload():
    return RECIPE_TEXT.encode("utf-8")


def main():
    payload = build_payload()
    target_dir = os.path.dirname(OUTPUT_PATH) or "."
    os.makedirs(target_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)


if __name__ == "__main__":
    main()
