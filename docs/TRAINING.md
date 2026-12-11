# Training — Kaggle environment (LOCKED IN)

Wallace's word, Dec 10–11, 2026: **Kaggle (free GPU notebooks)** is the
planned environment for building the custom model. The phone cannot train
a model and the VM is too slow.

## Package (verified Dec 11, 2026)
- Location: `~/workspace/vektor-personal-model/training/`
- `train.jsonl` — 126 instruction/response pairs, 37 KB. Every line parses
  as JSON; every row has instruction/input/output/source; secret/PII scan
  clean, zero hits. Pairs hand-written from prose material: identity 61,
  memory 35, agent roster 21, logs 9.
- `vektor-finetune-kaggle.ipynb` — 15 cells (7 markdown, 8 code).
  QLoRA fine-tune of Qwen2.5-1.5B-Instruct on one T4: 3 epochs, batch 4 ×
  accumulation 4, lr 2e-4, max length 1024, assistant-only loss. Saves the
  LoRA adapter, runs one generation test. `nbformat.validate` PASS.
- Data collection: 921 files, 21 MB, Dec 10, 2026.

## Status: READY TO UPLOAD — NOT TRAINED
- Nothing has been trained. Nothing has been uploaded anywhere.
- No Kaggle account is confirmed for Wallace — he signs in himself;
  nothing here needs his password or a key.
- Next step is Wallace's: upload `train.jsonl` to Kaggle and run the
  notebook. After training: download the adapter, merge into base, load
  into Ollama, re-run later with real conversation data.

## Honest limits
- No phone files, no conversation history — phones were unreachable
  during collection. Pairs teach style from docs/code notes/memory, not
  from how Wallace actually talks to Vektor. Add real conversations and
  re-run when the phones are reachable; that data matters most.
- 126 pairs is small: enough to steer voice and rules on a 1.5B model
  with LoRA, not enough to teach deep knowledge. Expect a Vektor-flavored
  Qwen, not a Vektor clone.
- Training on Kaggle means uploading this data to Google's servers.
  The files leave the machine. Nothing uploaded yet.
- Free tier only. No paid tier anywhere in this plan.
