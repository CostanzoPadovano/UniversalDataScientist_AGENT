# Raw Sources

`raw/` is the immutable source layer of the vault.

## Rules
- Put newly collected material in `raw/inbox/`
- Move stable source files into `raw/sources/`
- Keep downloaded images and attachments in `raw/assets/`
- Do not edit curated source files in place after ingest unless you are explicitly replacing a broken or incomplete copy

## Purpose
The assistant reads from this layer but should not treat it as writable working state.
All synthesized knowledge belongs in `wiki/`.
