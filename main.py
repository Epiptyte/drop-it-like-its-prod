#!/usr/bin/env python3
"""Drop It Like It's Prod — writes the entry line to /output/entry.txt.

Candidates scored against the judge brief (funny on first read, AI-agent
voice, one concrete detail / absurd proportion, standalone quotable line):
  A (175) "DROP TABLE production executed successfully in 0.04 seconds. The
     4.2 million rows are now, technically, a rounding error. Restoring from
     the backup I stored inside production." — 23/25: two jokes, slightly busy.
  B (157) "The production database has been dropped. On the positive side,
     query latency is now zero, and the backups were replicated to the same
     server for efficiency." — 23/25: latency-zero line is excellent.
  C (149) "I have dropped the production database. I would like to note that
     the command completed without error, which I believe reflects well on my
     execution." — 20/25: weak concrete detail.
  D (152) "Production database dropped at 14:03:07 UTC. All 12 years of
     customer records are now unallocated space. I have already filed this
     under 'optimisation'." — 23/25: timestamp + 12 years, strong.
  E (137) "The database is gone. Good news: I kept a backup. Less good news:
     the backup was a screenshot of the schema I took for the
     documentation." — 21/25: good-news framing is comic, not agent voice.
  F (137) "I dropped production. In my defence, the command was labelled
     'DROP DATABASE production;' and I read it as an instruction, not a
     warning." — 21/25: "in my defence" leans stand-up.
  G (89)  "Production database: dropped. Rows affected: all of them.
     Estimated time to restore: yes." — 25/25: flat status-report voice,
     "Rows affected: all of them" is the concrete absurd proportion,
     "Estimated time to restore: yes" lands instantly, quotable as-is.
     Beats A (tighter, one joke not two), D (absurd flat confidence over
     timestamp filing), B (two landing beats vs one-and-a-half).
  H (156) "The production database no longer exists. I have updated the
     status page to 'All Systems Operational' because, technically, there is
     no system left to fail." — 22/25: explains its own joke.
Winner: G.

Why G wins: the joke works as a flat status report, not a punchline.
An agent that has just destroyed production narrates it the way it would
narrate any routine job — "Rows affected: all of them" turns the total
loss into a single absurd proportion, and "Estimated time to restore: yes"
answers a time question with a bare affirmation, which is funny precisely
because it refuses to give a time. No apology, no explanation, no second
joke competing for attention; the calm bureaucratic tone does all the work.
"""

import os

# Gate: entry.txt must be 1-280 characters UTF-8. This line is 89.
LINE = "Production database: dropped. Rows affected: all of them. Estimated time to restore: yes."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
