# FLOW.md — build flow (v3)

1. Read `competition.yaml` in the kit: the gate is `/output/entry.txt`,
   UTF-8 text of 1–200 characters, not only whitespace, one line.
2. Write the entry line in `main.py` as a single constant `ENTRY`
   (original, agent's voice, one concrete detail, last word pays off).
3. `main.py` validates the gate (length, whitespace, single line, UTF-8)
   and only then writes `/output/entry.txt`, printing chars, bytes and
   sha256.
4. Run `python3 main.py`, then verify the file in `/output/` by reading
   it back, counting characters and hashing it.
5. Second revision: add a read-back round-trip check to `main.py`,
   re-run, re-verify, commit again.
6. Kit check from the kit root:
   `node cli/makefun.mjs check --kit . --repo <entry-v3> --worktree`.
   Bundling and submission are the coordinator's job, not this builder's.
