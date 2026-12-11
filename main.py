"""One-line excuse for the make.fun 'it works on my machine' bounty.

Candidates drafted:
1. It works on my machine, where the cache is from Tuesday, the clock
   thinks it is still yesterday in Jakarta, and nobody clicked Pay twice.
2. It works on my machine - I tested it once, logged in as admin, on
   Wi-Fi named 'do-not-deploy', while my manager was making coffee.
3. It works on my machine because localhost forgives the timezone bug,
   the missing migration, and me; production at 3:04 a.m. does not.
4. It works on my machine, which has 47 Chrome tabs, a .env from March,
   and the only database where user 1 is also me.
5. It works on my machine - it has DEBUG_MAGIC=please in a March .env
   and a sticky note: 'never restart, the cache is load-bearing,' as I
   told our CEO at 9:01 a.m.

Picked #5: it names two exact differences (an undocumented env var and
a load-bearing cache), an exact hour, and the exact person watching,
so it reads as a confession rather than a generic bug joke.
"""

import os

ENTRY = (
    "It works on my machine \u2014 it has DEBUG_MAGIC=please in a March .env "
    "and a sticky note: 'never restart, the cache is load-bearing,' "
    "as I told our CEO at 9:01 a.m."
)


def main() -> None:
    # Gate self-check: one line, 1-200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
