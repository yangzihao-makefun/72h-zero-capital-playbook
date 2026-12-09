import os

# Revised: every step now names platform, buyer pain, deliverable, price
# and the exact script; sums and the 72-hour clock are explicit.
ENTRY = """Sell one fix: broken mobile booking buttons for local clinics.
H0-3 ($0): With your AI assistant, clone a clinic homepage and rebuild it with a working Book button + WhatsApp link as your demo.
H3-10: On Google Maps list 60 dentists/physios in one city whose Book button 404s on mobile - patients bounce to rivals. Email/Instagram DM each: "Hi, your Book button fails on mobile (screenshot attached). I'll fix it and add WhatsApp booking today for $125, pay only when live. Want the 2-minute demo?"
H10-24: Close 2 x $125 = $250. Deliver each fix in 2 hours with the AI assistant; send a Stripe payment link the moment it is live.
H24-60: Ask each buyer: "Which 2 clinics nearby have the same problem? I'll do theirs for $125 too." Message those 4 warm leads with the same script; close 2 x $125 = $250.
H60-72: Ship both, collect on completion. Total 4 x $125 = $500, paid inside 72 hours, $0 spent."""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
