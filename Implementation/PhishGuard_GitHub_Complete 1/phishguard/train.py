"""Train both classifiers on real, user-provided labeled email CSV data."""
import argparse
import csv
import json
from datetime import datetime, timezone
from pathlib import Path
import joblib
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix


def read_data(path):
    texts, labels = [], []
    with open(path, encoding='utf-8-sig', newline='') as stream:
        for row in csv.DictReader(stream):
            label = row.get('label', '').strip().lower()
            if label not in ('phishing', 'legitimate'):
                raise ValueError('Every row needs label=phishing or legitimate')
            text = ((row.get('subject') or '') + '\n' + (row.get('body') or '')).strip()
            if not text:
                raise ValueError('Empty email found')
            texts.append(text)
            labels.append(int(label == 'phishing'))
    if len(texts) < 100 or min(labels.count(0), labels.count(1)) < 20:
        raise ValueError('Require >=100 real emails and >=20 of each class; more are recommended')
    return texts, labels


def train(data, out):
    X, y = read_data(data)
    # Remove exact duplicates BEFORE splitting; conflicting duplicate labels fail closed.
    unique = {}
    for text, label in zip(X, y):
        if text in unique and unique[text] != label:
            raise ValueError('Conflicting labels for identical email')
        unique[text] = label
    X, y = list(unique), list(unique.values())
    if min(y.count(0), y.count(1)) < 20:
        raise ValueError('Insufficient unique examples per class')
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for name, classifier in [
        ('naive_bayes', MultinomialNB(alpha=1.0)),
        ('random_forest', RandomForestClassifier(n_estimators=150, max_depth=30,
                                                min_samples_leaf=2, random_state=42,
                                                n_jobs=2, class_weight='balanced'))]:
        pipeline = Pipeline([
            ('tfidf', TfidfVectorizer(ngram_range=(1, 2), max_features=12000,
                                      min_df=2, sublinear_tf=True)),
            ('classifier', classifier)])
        pipeline.fit(X_train, y_train)
        predictions = pipeline.predict(X_test)
        metrics = classification_report(y_test, predictions, labels=[0, 1],
                                        target_names=['legitimate', 'phishing'],
                                        output_dict=True, zero_division=0)
        meta = {'trained_at': datetime.now(timezone.utc).isoformat(),
                'model': name, 'training_examples': len(X_train),
                'test_examples': len(X_test), 'confusion_matrix':
                confusion_matrix(y_test, predictions, labels=[0, 1]).tolist(),
                'classification_report': metrics,
                'limitations': 'Random stratified split; validate on independent future campaigns before production.'}
        joblib.dump(pipeline, out / f'{name}.joblib')
        (out / f'{name}.json').write_text(json.dumps(meta, indent=2), encoding='utf-8')
        print(name, 'phishing F1:', round(metrics['phishing']['f1-score'], 3))
    print('Models saved in', out)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--csv', required=True)
    parser.add_argument('--output', default='models')
    args = parser.parse_args()
    train(args.csv, args.output)
