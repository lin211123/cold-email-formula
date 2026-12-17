"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable cold email formula, at most 1000 characters,
to /output/entry.txt: three subject line variants, a personalized
opener template with clear placeholders, one low-friction call to
action and a short follow-up. Every bracket is a blank a rep fills
in under a minute, and the formula carries over to any product
because it sells the outcome and the proof, never the feature list.
"""

import os

ENTRY = """COLD EMAIL FORMULA (fill the brackets, send)
SUBJECTS (pick one): 1) [First name], quick idea for [company]  2) How [similar company] got [result]  3) Worth a look?
OPENER: Hi [first name] - saw [specific trigger: your new hire / launch / post about X]. Most [role]s I talk to say [pain] eats [hours or money] every week.
BODY: We help [type of team] [outcome] without [usual hassle]. [Similar company] used [product] to [measurable result] in [timeframe]. No rip-and-replace: it plugs into [tool they already use] and your team sees the first win in [days].
CTA (one only): Open to a 15-minute look on [Tuesday or Thursday]? If it is not a fit, I will close the loop.
SIGN-OFF: [Your name], [title] - P.S. Not the right person? A name would mean a lot.
FOLLOW-UP (day 4, same thread): Floating this up, [first name]. If [pain] is handled, say so and I will go away. If not, 15 minutes could save [team] [result]. A one-word reply works either way."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
