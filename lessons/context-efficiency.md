# Spend context where it changes the answer

Use when: navigating large inputs, delegating, resuming or investigating token use.

- Start with the question the next read must answer. Locate a symbol, scene, failing test or decision. Follow dependencies and callers until you can explain the behavior. Read whole files when relationships, risk or required coverage demand it.
- Filter verbose output at the source. Keep the decisive lines and a reference to the full evidence. Check truncation before claiming completeness. For visual work, inspect representative frames and transitions before a full render.
- Give each necessary reviewer the scope, revision, evidence location and question. Allow independent inspection. Avoid duplicating investigations or forwarding entire histories.
- On resume, verify the target and what changed. Reuse valid work. For a real handoff, keep only decisions, evidence pointers, blockers and the next action in the existing record.

**Example.** A slow search needs one representative trace first. If it shows time spent decoding results, inspect that path before loading database logs.
