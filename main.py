import pandas as pd
import re
from datetime import datetime

# load files
emails = pd.read_csv("emails.csv", encoding="latin1", engine="python", on_bad_lines="skip")
flags = pd.read_csv("red_flags.csv")

print("Emails loaded")
print("Red flags loaded")

# filter phishing emails
phishing = emails[emails['label'] == 1]
print("Total phishing emails:", len(phishing))

# existing red flags
existing_flags = flags['Red Flag'].astype(str).str.lower().tolist()

# keywords for pattern detection
important_keywords = {
    "free", "offer", "click", "urgent", "verify", "account",
    "password", "bank", "login", "win", "winner", "prize",
    "credit", "loan", "money", "replica", "fake", "discount",
    "shipping", "upgrade"
}

def clean(word):
    return re.sub(r'[^a-zA-Z]', '', word).lower()

all_words = set()

print("\nPhishing Emails:\n")

for i, row in phishing.iterrows():
    subject = str(row['subject'])
    body = str(row['body'])

    text = (subject + " " + body).lower()
    words = text.split()

    found_patterns = set()

    # detect keyword patterns
    for w in words:
        w_clean = clean(w)

        if len(w_clean) > 4:
            all_words.add(w_clean)

        if w_clean in important_keywords:
            found_patterns.add(w_clean)

    # 🔥 ADDITIONAL DETECTION (IMPORTANT FIX)

    # detect suspicious links
    if "http" in text or "www" in text:
        found_patterns.add("suspicious link")

    # detect abnormal long words (spam-like)
    if any(len(word) > 20 for word in words):
        found_patterns.add("suspicious content")

    print("Email", i + 1)
    print("Subject:", subject)

    if found_patterns:
        print("Detected Patterns:", ", ".join(found_patterns))
    else:
        print("Detected Patterns: None")

    print("-" * 50)

# find new patterns
clean_words = {w for w in all_words if w in important_keywords}
new_flags = clean_words - set(existing_flags)

if new_flags:
    print("\nNew patterns found:", ", ".join(new_flags))
else:
    print("\nNo new patterns found")

# update csv
for flag in new_flags:
    flags.loc[len(flags)] = ["body", flag, datetime.now().strftime("%Y-%m-%d %H:%M:%S")]

flags.to_csv("updated_red_flags.csv", index=False)

print("Updated red_flags.csv saved")