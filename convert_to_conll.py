import pandas as pd
import os

# === Config ===
file_path = "Structured_Medicine_List_Final.xlsx"  # Excel file
output_dir = "data"
sheet_name = "Sheet1"  # change if needed

os.makedirs(output_dir, exist_ok=True)

# === Load Excel ===
df = pd.read_excel(file_path, sheet_name=sheet_name)

# === Group sentences ===
sentences = []
current_tokens = []
current_labels = []

for _, row in df.iterrows():
    token, label = row[0], row[1]  # assumes col0=token, col1=label
    if pd.isna(token):  # empty row = sentence break
        if current_tokens:
            sentences.append((current_tokens, current_labels))
            current_tokens, current_labels = [], []
    else:
        current_tokens.append(str(token))
        current_labels.append(str(label))

if current_tokens:  # last sentence
    sentences.append((current_tokens, current_labels))

# === Save to one big conll ===
output_file = os.path.join(output_dir, "all.conll")
with open(output_file, "w", encoding="utf-8") as f:
    for tokens, labels in sentences:
        for t, l in zip(tokens, labels):
            f.write(f"{t} {l}\n")
        f.write("\n")

print("✅ Conversion completed!")
print(f"Total sentences: {len(sentences)}")
print(f"Saved full dataset to: {output_file}")
