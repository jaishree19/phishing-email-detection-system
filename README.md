# Phishing Email Detection System

## Overview
This project detects phishing emails by analyzing email content using predefined phishing patterns and keywords. It identifies suspicious emails and updates the phishing keyword database with newly detected patterns.

## Features
- Detect phishing emails
- Identify suspicious keywords
- Automatically update phishing patterns
- Generate phishing analysis results

## Technologies Used
- Python
- CSV
- Pattern Matching

## How to Run

```bash
python main.py
```

## Sample Output

```text
Emails loaded
Red flags loaded
Total phishing emails: 5

Phishing Emails:

Email 1
Subject: Never agree to be a loser
Detected Patterns: suspicious content, suspicious link

Email 2
Subject: Befriend Jenna Jameson
Detected Patterns: suspicious content, suspicious link, upgrade

Email 3
Subject: CNN.com Daily Top 10
Detected Patterns: suspicious content, suspicious link

Email 5
Subject: SpecialPricesPharmMoreinfo
Detected Patterns: suspicious content, suspicious link

Email 6
Subject: Replica Watches
Detected Patterns: replica, fake

New patterns found: replica, upgrade
Updated red_flags.csv saved
```