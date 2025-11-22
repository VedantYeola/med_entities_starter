# NER for Medicine Entities — Starter Kit

Train and evaluate a BioBERT / ClinicalBERT NER model on your annotated dataset, then (optionally) normalize extracted drug names to RxNorm/ATC codes.

## Folder layout
```
ner_med_entities_starter/
  data/
    train.conll
    dev.conll
    test.conll
    (optional) rxnorm_sample.csv
  scripts/
    train_ner.py
    data_utils.py
    predict.py
    normalize.py
  outputs/
    (model checkpoints, metrics)
  requirements.txt
  README.md
```
**Expected data format:** CoNLL BIO format (one token per line with its BIO tag, sentence separated by a blank line). Example:
```
Paracetamol B-DRUG
500 I-DOSAGE
mg I-DOSAGE
tablet B-FORM
. O

Give O
1 B-DOSAGE
tablet I-FORM
at O
night O
. O
```
You can choose the entity set you annotated, e.g. `DRUG`, `DOSAGE`, `FORM`, `MANUFACTURER`.

---

## Quick start

1) Create and activate env, then install deps
```bash
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2) Put your dataset in `data/train.conll`, `data/dev.conll`, `data/test.conll`

3) Train with BioBERT (default):
```bash
python scripts/train_ner.py --model_name d4data/biobert-base-cased-ner --output_dir outputs/biobert
```

Or use ClinicalBERT:
```bash
python scripts/train_ner.py --model_name emilyalsentzer/Bio_ClinicalBERT --output_dir outputs/clinicalbert
```

4) Predict entities on raw text:
```bash
python scripts/predict.py --model_dir outputs/biobert --text "Give Paracetamol 500 mg tablet at night."
```

5) (Optional) Normalize drug names to RxNorm/ATC using fuzzy matching against a CSV:
```bash
# prepare a CSV with columns: name, rxnorm_id, atc_code
python scripts/normalize.py --entities_json outputs/preds.json --kb_csv data/rxnorm_sample.csv --out_json outputs/normalized.json
```

---

## Metrics & Logging
- Uses `seqeval` to compute Precision/Recall/F1 at the entity level.
- Hugging Face `Trainer` handles training loops and evaluation each epoch.

## Tips
- If your annotations are in BRAT/INCEpTION, export to CoNLL BIO. Many tools support this export.
- If you have different label names, the scripts infer the label set from the data files.
- Tune `--learning_rate`, `--num_train_epochs`, and `--per_device_train_batch_size` if you see over/underfit.