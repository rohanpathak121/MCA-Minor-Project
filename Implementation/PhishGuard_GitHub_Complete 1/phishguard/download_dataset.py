"""Fetch a publicly labeled email dataset on the operator's machine; no synthetic data."""
import argparse
import csv
import io
from pathlib import Path
from urllib.request import urlopen

URL = 'https://huggingface.co/datasets/zefang-liu/phishing-email-dataset/resolve/main/Phishing_Email.csv?download=true'

def main(output):
    # Download may require internet access and Hugging Face availability.
    with urlopen(URL, timeout=120) as response:
        text = io.TextIOWrapper(response, encoding='utf-8-sig', newline='')
        reader = csv.DictReader(text)
        required = {'Email Text', 'Email Type'}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError('Unexpected dataset schema; inspect upstream dataset')
        output = Path(output)
        output.parent.mkdir(parents=True, exist_ok=True)
        counts = {'phishing': 0, 'legitimate': 0}
        with output.open('w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=['subject', 'body', 'label'])
            writer.writeheader()
            for row in reader:
                kind = (row['Email Type'] or '').strip().lower()
                label = {'phishing email': 'phishing', 'safe email': 'legitimate'}.get(kind)
                if not label:
                    continue
                body = (row['Email Text'] or '').strip()
                if not body:
                    continue
                writer.writerow({'subject': '', 'body': body, 'label': label})
                counts[label] += 1
    print('Downloaded labeled emails:', counts, 'to', output)
    print('Dataset includes historical heterogeneous email; independently validate on newer campaigns.')

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--output', default='data/phishing_emails.csv')
    args = p.parse_args()
    main(args.output)
