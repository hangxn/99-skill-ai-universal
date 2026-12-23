<!-- Installed 2026-12-23 from https://github.com/DeadInternetStudios/100x-engineer-skill (v0.1.10, commit 9e4dcf8039379b0f74e510dbb9f6c91eb8c3eeae, MIT) with Farhan's explicit approval after an execution-risk warning. The 100x CLI tool lives at ~/workspace/tools/100x-engineer-skill (run: node ~/workspace/tools/100x-engineer-skill/bin/100x.mjs). A normal 100x run is long and token-heavy; use it only when the user asks for 100x or a formally verified build, and confirm scope/cost first for big jobs. -->

# Status

The owner asks where we are at with this project. Answer short, always in this shape. Nothing builds, nothing is asked back unless one line at the end names the one decision waiting on the owner.

Messages to the owner follow `100x ref voice`: the answer first, one idea per line, one question last, every fact kept.

## Steps

1. Run `100x status`. Read `.100x/STATE.md` and the last five lines of `.100x/decisions.tsv`. `git log --oneline -5`. Its Stage, Next and Risks lines are cut short, and a State line means STATE.md is behind the log, so trust the log and the commits over the file.
2. Answer in at most six lines, one idea per line:
   - **Stage.** Which stage the run is at, in plain words. `100x ref words` has a phrase for each stage. In the judge rounds, add the round and what the last judge said from the `Rounds` line, and say so when a grind is on and how it stands.
   - **Done.** What is finished and proven, with the number or screenshot that proves it.
   - **Next.** The one next step.
   - **Risks.** Open risks from `STATE.md`, or "none".
   - **Waiting.** The one thing waiting on the owner, or "nothing". A `Handoff` line that says PENDING is that thing: say `Open a new session here and run 100x-continue.`, and that this thread keeps its filled context. A `Handoff` line that says requested is not yet: say the thread stops at the next closed boundary and writes its note, and only then wants a new session.
3. No brief and no run in this folder: say so in one line and ask what they want built.
