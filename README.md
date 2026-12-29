# MCA-Minor-Project
Comparative Analysis of Machine Learning Algorithms for Email Phishing Detection
# README: MCA Semester 3 Minor Project Companion Guide

**Project:** Comparative Analysis of Machine Learning Algorithms for Email Phishing Detection  
**Student:** Rohan Pathak  
**University:** Amity University Online  
**Course:** Master of Computer Applications (MCA), Semester 3  
**Specialization:** Machine Learning and Artificial Intelligence  
**Research type:** Secondary research (literature-based, not an implemented classifier)  
**Companion report:** `MCA_Minor_Project_Phishing_Detection.docx`  
**Purpose:** A practical reference to understand, defend, check, and submit the project. This README is a study aid, not a replacement for the university's official guidelines.

## Quick start: what you should understand first

If you have only ten minutes, learn these five points:

1. **Problem:** A phishing email impersonates a trustworthy sender to trick a recipient into taking an unsafe action, often disclosing credentials or visiting a fake site.
2. **Input and output:** An email is converted into features (words, links, sender characteristics); a trained classifier predicts **phishing** or **legitimate**.
3. **Two algorithms:** **Naive Bayes** uses probabilities of features given a class; **Random Forest** combines predictions from many decision trees.
4. **How to judge them:** Accuracy alone can be misleading. Report **precision, recall, F1-score, false-positive rate**, and the test conditions.
5. **What this project actually did:** It reviewed and compared published evidence. **It did not train models, create a new dataset, or generate original accuracy scores.** Do not claim otherwise during the viva.

**One-sentence project explanation:** “My minor project uses secondary research to compare Naive Bayes and Random Forest for phishing email classification, focusing on NLP features, published findings, evaluation metrics, and real-world security trade-offs.”

---

## 1. Official Amity submission rules and checklist

These items are drawn from the provided **Minor Project Guidelines** PDF; check your current university portal for any later updates.

| Requirement | What to do |
|---|---|
| Topic | Relevant, original, focused, connected to MCA specialization and an industry or technology challenge. |
| Research approach | **Completely secondary research**: academic papers, journals, reputable reports, digital libraries and other published material. |
| Title | Page 2 describes 12–15 words, but page 3 says **not more than 12 words**. Follow the stricter rule. Current title has **10 words** when counted by whitespace. |
| Report length | **2,000–3,500 words**. Aim near 3,000; use Word's word-count feature and confirm whether the university includes preliminary pages/references. |
| Formatting | **Times New Roman, 12 pt, double-spaced, 1-inch (2.5 cm) margins**. |
| Citations | Cite all borrowed facts, findings and ideas. References, tables and figures follow **APA 6th edition**, as specified. |
| Originality | Plagiarism report acknowledging **at least 85% originality** (no more than 15% plagiarism/similarity under the stated rule). A similarity score is not automatically a proof of academic integrity. |
| Part 1 | Upload **project summary/extended abstract**, **project report**, and **plagiarism report**. |
| Part 2 | Answer **five descriptive viva questions**, **6 marks each**, available after uploading project work. |
| Evaluation | Project report **70 marks**; viva **30 marks**; total **100 marks**. |
| Completion | The university states submission is accepted only when the report is uploaded **and** viva questions are answered. |

**Before upload:** Fill in your enrolment number; check title, specialization, contents, page breaks, tables, bibliography and word count; run the institution-approved originality checker; keep proof of uploads and viva completion. The sample PDF is a **layout example**, not reliable research evidence: it contains placeholder Latin text, fictional citations, and simulated numerical findings. Never copy its fabricated figures into your report.

### Required report order

Cover page → Acknowledgement → Table of Contents → Abstract → 1. Introduction → 2. Objectives → 3. Literature Review → 4. Research Methodology → 5. Data Analysis and Interpretation → 6. Results and Discussion → 7. Recommendations and Conclusion → 8. References.

**What is separate from the report?** The extended abstract/project summary and plagiarism report may be uploaded as separate components according to the portal. The viva answers are a separate mandatory stage. Do not assume the report file alone finishes the project.

---

## 2. What is the research question?

**Main question:** How do Naive Bayes and Random Forest compare as methods for detecting phishing emails using NLP-derived text features and relevant email metadata?

Supporting questions:

- Which text, link and header features can signal deception?
- Why is Naive Bayes often a strong baseline for sparse text?
- When can Random Forest benefit from engineered mixed features?
- Why can two papers report very different performance numbers?
- How should an IT team balance missed phishing emails against legitimate emails mistakenly blocked?

**Scope:** Email phishing detection, not every type of spam, malicious URL, or cyberattack. Papers about phishing websites alone can provide context but should not be presented as direct evidence about email classification.

**Type of conclusion allowed:** A reasoned comparison of capabilities and evidence. **Not allowed:** “I achieved 99% accuracy,” “I developed a production phishing filter,” or “Random Forest is always better,” unless the claim is actually supported by work performed or appropriately attributed research.

---

## 3. Step-by-step: how this secondary research works

### Step 1. Define the problem and boundaries

Specify the unit of classification (**one email**), the target labels (**phishing** versus **legitimate**), and the two models (**Naive Bayes** and **Random Forest**). Distinguish phishing from general spam. State clearly that this is a **comparative literature study**.

### Step 2. Find credible published sources

Use **Google Scholar**, **IEEE Xplore**, **ACM Digital Library**, **SpringerLink**, **Cambridge University Press**, and relevant scholarly journals. Search phrases such as:

- `phishing email detection naive bayes random forest comparative`
- `phishing email feature extraction NLP TF-IDF`
- `email phishing precision recall false positive random forest`
- `phishing email temporal validation concept drift`

Prefer publisher pages, DOI records and full papers. Record author, year, exact title, venue, DOI, dataset, methods and limitations. A paper's abstract may not contain enough information to verify every performance claim.

### Step 3. Apply inclusion and exclusion rules

**Include** sources that study phishing email filtering, email feature engineering, Naive Bayes, Random Forest, or classification evaluation. Include foundational algorithm references for theory. **Exclude or flag separately** URL-only studies, generic spam studies, untraceable statistics, invented results, and papers with unclear labels. Older studies can establish foundations but do not by themselves prove performance against present-day phishing.

### Step 4. Make an evidence-extraction sheet

For each study, record:

| Field | Question |
|---|---|
| Citation | Who published it and where? |
| Research task | Email phishing, general spam, or URL phishing? |
| Dataset | How many messages, from what period, and how labeled? |
| Features | Text counts, TF-IDF, URLs, headers, structure? |
| Models | Which classifiers were actually tested? |
| Validation | Train/test split, cross-validation, time split, duplicate handling? |
| Metrics | Accuracy, precision, recall, F1, false-positive rate? |
| Limitation | What makes the result difficult to generalize? |

Never place results from different datasets side by side as though they came from a single controlled experiment.

### Step 5. Understand the hypothetical ML pipeline

The following is an **explanation of how a future experiment could be built**, not work performed in this project:

1. Obtain a lawful, labeled email corpus.
2. Check labels, duplicates, date coverage, class proportions and privacy constraints.
3. Split by campaign or time where practical, retaining an untouched test set.
4. Extract email body, subject, URLs, headers and structural characteristics.
5. Fit tokenization/vocabulary/TF-IDF on **training data only**.
6. Train Multinomial Naive Bayes and Random Forest on comparable information.
7. Tune only with training/validation data.
8. Evaluate both on the same held-out test emails.
9. Compare confusion matrices, precision, recall, F1, latency and false-positive burden.
10. Review errors and test on newer campaigns before considering deployment.

### Step 6. Synthesize, do not invent

Write what each paper actually found. Explain how features, datasets and validation methods affect results. Identify areas of agreement and disagreement. If a paper reports a figure, label it with the author/year and dataset. If the report uses an arithmetic illustration, mark it **hypothetical**.

### Step 7. Make defensible recommendations

Recommend a Naive Bayes text baseline and a Random Forest alternative for structured or mixed features, evaluated on identical data. Explain why operational review, authentication controls and retraining remain necessary. Do not recommend a universal winner.

### Step 8. Complete the academic submission

Proofread the report, check APA 6 references, verify word count and formatting, prepare the extended abstract, obtain the plagiarism report, upload Part 1, and answer the five viva questions in Part 2.

---

## 4. Cybersecurity concepts explained

### 4.1 Phishing, spam and social engineering

**Phishing:** A deceptive communication attempting to obtain credentials, money or access by pretending to be trustworthy. Example: “Your university account will be suspended; verify your password here.”

**Spam:** Unsolicited bulk messaging, often advertising. Spam may be harmless, fraudulent or malicious, but **spam and phishing are not synonymous**. A spam-only classifier may not learn the targeted deception patterns found in phishing.

**Social engineering:** Manipulating human trust, urgency, fear or curiosity rather than exploiting a software vulnerability directly. Common cues include urgent deadlines, requests for secrecy, fake account alerts and impersonation of brands or executives.

**Spear phishing:** Targeted phishing customized for a person or organization. **Business Email Compromise (BEC):** Fraudulent business communication, often involving payment instructions or impersonation. Some BEC messages contain no suspicious links, making text-only detection harder.

### 4.2 Email structure and security indicators

An email includes a **subject**, **body**, **sender address/display name**, **headers**, possible **HTML formatting**, **URLs**, and **attachments**. A classifier can examine several kinds of signals:

- **Lexical/text:** “verify account,” “urgent payment,” or credential requests.
- **URL:** Link count, unusual hostname, mismatched visible text and actual destination.
- **Sender:** Display-name/address mismatch, unexpected sending domain.
- **Structural:** Hidden HTML text, unusual markup, forms, attachment indicators.
- **Authentication:** SPF, DKIM and DMARC results, if available, as additional signals.

**SPF** authorizes sending infrastructure for a domain; **DKIM** signs selected message content; **DMARC** links authentication with domain alignment and domain policy. These controls can help identify spoofing but do not establish that every authenticated message is safe. A compromised legitimate account can still send phishing.

**False sense of certainty:** A brand logo, HTTPS padlock, professional grammar or familiar display name alone does not prove legitimacy.

### 4.3 Traditional filtering versus machine learning

**Rule-based filter:** “If sender domain is blocked, quarantine.” Easy to explain, but misses novel domains and patterns. **Blocklist:** Known-bad senders/URLs, useful but dependent on updates. **ML classifier:** Learns statistical associations from labeled examples, potentially detecting unfamiliar combinations. ML is not magic: attackers adapt, labels can be wrong, and a trained model may fail on new campaigns.

---

## 5. AI, ML and NLP: the foundations

**Artificial Intelligence (AI)** is the broad area of building systems that perform tasks associated with intelligent behavior. **Machine Learning (ML)** is a subset that learns patterns from data rather than relying only on explicit rules. **Natural Language Processing (NLP)** is the area concerned with analyzing or generating human language; in this project it converts email text into usable numerical features.

**Supervised learning:** Training on examples with known labels. Here, `phishing = 1` and `legitimate = 0` are possible encodings. The exact numeric coding is arbitrary as long as evaluation consistently treats phishing as the positive class.

**Classification:** Predicting a discrete label. **Binary classification** has two labels. **Feature:** An input variable (such as number of URLs). **Label:** The known correct class. **Training:** Fitting model parameters to examples. **Inference:** Applying a trained model to a new email. **Generalization:** Performing well on unseen messages rather than memorizing training examples.

### 5.1 NLP preprocessing and feature engineering

**Tokenization** splits text into units such as words. Example: `Verify your account now` → `verify`, `your`, `account`, `now`.

**Normalization** may include lowercasing and cleaning whitespace. **Stop words** are common words such as “the” and “is”; removing them can reduce noise but can also discard useful phrases. **Stemming** reduces words to rough roots; **lemmatization** maps inflected forms to dictionary forms. These are optional, not universally beneficial.

**Bag of Words (BoW)** represents a document by token counts without word order. If the vocabulary is `[account, verify, invoice]`, the text `verify account account` becomes `[2, 1, 0]` in that order. **TF-IDF** downweights terms common across many documents and highlights relatively distinctive terms. It does not understand meaning on its own.

**Sparse vector:** Most vocabulary positions are zero for any one email. Naive Bayes often works efficiently with sparse counts. Random Forest may require more care with very high-dimensional sparse vectors.

**Feature engineering** creates meaningful inputs from raw data, for example `number_of_links = 3`, `sender_domain_mismatch = 1`, `contains_credential_request = 1`. A sensible phishing detector should preserve URLs and header information before removing punctuation or HTML. Overcleaning can erase the very signs of an attack.

### 5.2 Naive Bayes in detail

Naive Bayes is a **probabilistic supervised classifier** based on Bayes' theorem:

`P(Class | Features) = P(Features | Class) × P(Class) / P(Features)`

- **Prior:** `P(Class)` is how common a class is before seeing the email.
- **Likelihood:** `P(Features | Class)` describes how expected the features are for that class.
- **Posterior:** `P(Class | Features)` is the updated class probability after observing features.

It is called **naive** because it assumes features are conditionally independent given the class. In real language, “verify” and “account” are related, so the assumption is not literally true. Yet the model can still classify text effectively.

**Simple illustrative example (not a measured study):** Suppose 20% of messages are phishing. The word “verify” occurs in 60% of phishing messages and 10% of legitimate messages. Then:

`P(phishing | verify) = (0.60 × 0.20) / [(0.60 × 0.20) + (0.10 × 0.80)] = 0.60`

The posterior is **60%** under these assumed values. Actual models use many tokens, smoothing and learned distributions. **Laplace/additive smoothing** prevents unseen words from receiving zero probability. **Multinomial Naive Bayes** commonly uses token counts; **Bernoulli Naive Bayes** models presence/absence. Model probabilities can be poorly calibrated, so do not interpret every score as a guaranteed real-world risk percentage.

**Strengths:** Fast training, small memory needs, clear baseline, suitable for high-dimensional text. **Limitations:** Independence assumption, limited direct modeling of interactions, sensitive to distribution changes and feature design.

### 5.3 Random Forest in detail

A **decision tree** asks sequential questions about features, for example: “Is the displayed URL different from its actual domain?” and “Does the message request credentials?” A **Random Forest** trains many trees using randomized training samples and subsets of candidate features. In classification, their votes or averaged class probabilities are combined.

**Bootstrap sampling** draws training records with replacement. **Feature subsampling** means trees consider different subsets of predictors at splits. These variations help reduce dependence on any one tree and can improve generalization compared with a single deep tree.

**Illustrative example:** If 100 trees vote and 78 classify an email as phishing, the forest's phishing vote proportion is 78%. This is **not** automatically a calibrated 78% chance that the email is malicious.

**Important settings:** `n_estimators` (number of trees), `max_depth` (depth limit), `min_samples_leaf` (minimum leaf size), and `max_features` (features considered at splits). More trees may increase computational cost without guaranteeing better accuracy.

**Strengths:** Captures nonlinear patterns and feature interactions; handles engineered numerical and categorical features after appropriate encoding; offers feature-importance summaries. **Limitations:** Larger model and training cost; less transparent than a simple probabilistic baseline; high-dimensional sparse text can be awkward; importance does not prove causation.

### 5.4 How the algorithms differ

| Question | Naive Bayes | Random Forest |
|---|---|---|
| Main mechanism | Probabilistic evidence from features | Voting/aggregation across decision trees |
| Typical useful inputs | Word counts, sparse text | Mixed engineered text, link and header indicators |
| Interaction handling | Conditional independence approximation | Can learn combinations and nonlinear splits |
| Resource needs | Often lightweight | Usually greater training/storage cost |
| Explainability | Inspect class priors and token contributions | Inspect tree paths and feature importance cautiously |
| Main risk | Oversimplified feature dependence | Complexity, overfitting or inefficiency with sparse features |

**Bottom line:** Neither algorithm is universally superior. The appropriate choice depends on **the same test data**, the available features, the costs of errors and operational constraints.

---

## 6. Evaluation metrics, with a complete worked example

Treat **phishing as the positive class**. Four outcomes are possible:

- **TP (true positive):** Phishing correctly flagged.
- **TN (true negative):** Legitimate correctly allowed.
- **FP (false positive):** Legitimate incorrectly flagged.
- **FN (false negative):** Phishing incorrectly allowed.

**Hypothetical example, not a published experiment:** There are 1,000 emails: 100 phishing and 900 legitimate. A model produces TP = 90, FN = 10, FP = 45 and TN = 855.

| Metric | Formula | Worked result | Meaning |
|---|---|---|---|
| Accuracy | `(TP + TN) / (TP + TN + FP + FN)` | `945 / 1000 = 94.5%` | Overall correct classifications |
| Precision | `TP / (TP + FP)` | `90 / 135 = 66.7%` | Of flagged emails, how many really were phishing? |
| Recall / sensitivity | `TP / (TP + FN)` | `90 / 100 = 90.0%` | Of all phishing emails, how many were caught? |
| F1-score | `2 × precision × recall / (precision + recall)` | `0.766 = 76.6%` | Balance between precision and recall |
| False-positive rate | `FP / (FP + TN)` | `45 / 900 = 5.0%` | Share of legitimate messages wrongly flagged |
| Specificity | `TN / (TN + FP)` | `855 / 900 = 95.0%` | Share of legitimate messages correctly allowed |

**Why accuracy is deceptive:** If 900 of 1,000 messages are legitimate, a model that always says “legitimate” scores **90% accuracy** but **0% phishing recall**. That model is useless for detecting phishing despite seemingly good accuracy.

**Precision versus recall trade-off:** A stricter detection threshold may reduce false alarms but miss more phishing. A looser threshold may catch more attacks but quarantine more legitimate messages. The right threshold depends on the organization's tolerance for risk and review workload.

**Class imbalance:** When one class is much more common, overall accuracy can hide poor performance on the rare class. **Precision-recall curves** and class-specific metrics are particularly useful when phishing prevalence is low.

**Confusion matrix:** A 2×2 summary of TP, TN, FP and FN. Always check which class a paper calls “positive”; otherwise precision and recall may be misinterpreted.

---

## 7. Why published results cannot simply be averaged

Different papers can use different:

1. **Datasets:** Historical versus newer messages, different industries and languages.
2. **Labels:** Spam versus phishing versus legitimate may be defined differently.
3. **Class ratios:** A balanced dataset is unlike real mailbox traffic.
4. **Features:** One model may have URLs and headers while another sees only body text.
5. **Validation:** Random splits can leak nearly identical campaign emails into training and test sets.
6. **Hyperparameter tuning:** Repeated testing on the final test set inflates apparent performance.
7. **Metrics and thresholds:** Accuracy, recall and false-positive rate are not interchangeable.

**Data leakage** means information that should be unavailable at prediction time influences training or evaluation. Examples: fitting TF-IDF vocabulary on the entire corpus before splitting; duplicate phishing templates in both sets; tuning based on the held-out test set. **Overfitting** means learning peculiarities of the training sample instead of general patterns. **Concept drift** means patterns change over time as attackers alter language, domains and formats.

A defensible benchmark would use a fixed test set, fit all preprocessing on training data only, disclose class distribution, remove or group near-duplicates, and preferably evaluate on a later time period.

---

## 8. The specific published studies in your report

These are **source-specific facts**, not results obtained by you:

| Study | What it contributes | What NOT to claim |
|---|---|---|
| **Sahami et al. (1998)** | Bayesian junk-email filtering and domain-specific features; error costs matter. | It is not a direct modern phishing-vs-legitimate benchmark. |
| **Breiman (2001)** | The foundational Random Forest algorithm and ensemble rationale. | It does not report phishing email accuracy. |
| **Fette, Sadeh & Tomasic (2007)** | Approximately **860 phishing** and **6,950 non-phishing** emails; detected **over 96%** of phishing, with about **0.1%** legitimate misclassified in their study. | These are **not** your own results or a Naive Bayes vs Random Forest comparison. |
| **Abu-Nimeh et al. (2007)** | Compared **six approaches**, including Random Forest, using **2,889 emails** and **43 features**. | Do not assign an unsupported score to Random Forest. |
| **Bergholz et al. (2010)** | Phishing-focused content, link, topic and structural features; adaptation to changing attacks. | Do not treat feature effectiveness as proof of a universal best model. |
| **Manning, Raghavan & Schütze (2008)** | Text classification, Naive Bayes and information retrieval theory. | It is a textbook, not an original phishing benchmark. |
| **Al-Fayoumi et al. (2022)** | Direct comparison of Naive Bayes, Random Forest and SVM in phishing email classification. | Do not generalize its ranking to all organizations. |
| **Adzhar, Mabni & Ibrahim (2022)** | Comparative review of supervised methods for email phishing detection. | A review's synthesis is not a controlled experiment run by this project. |

### Source links for further reading

- Sahami et al. (1998): https://cdn.aaai.org/Workshops/1998/WS-98-05/WS98-05-009.pdf
- Breiman (2001): https://doi.org/10.1023/A:1010933404324
- Fette et al. (2007): https://doi.org/10.1145/1242572.1242660
- Abu-Nimeh et al. (2007): https://doi.org/10.1145/1299015.1299021
- Bergholz et al. (2010): https://doi.org/10.3233/JCS-2010-0371
- Manning et al. (2008): https://doi.org/10.1017/CBO9780511809071
- Al-Fayoumi et al. (2022): https://ieeexplore.ieee.org/document/9720757
- Adzhar et al. (2022): https://doi.org/10.1109/ICOCO56118.2022.10031671

For exact APA 6 reference formatting, consult the report's **References** chapter and verify capitalization, page ranges, italics and DOI presentation against publisher metadata.

---

## 9. Chapter-by-chapter reading guide

| Report chapter | What it answers | Explain it in one sentence |
|---|---|---|
| Abstract | What is the entire study? | A secondary comparison of two classifiers and the evidence behind their practical use. |
| 1. Introduction | Why does the problem matter? | Phishing adapts, so static rules alone are insufficient. |
| 2. Objectives | What questions were investigated? | Features, algorithms, metrics and selection trade-offs. |
| 3. Literature Review | What do researchers already know? | Bayesian filtering, ensemble trees and phishing-specific features have established foundations. |
| 4. Methodology | How was the study conducted? | Published studies were selected, extracted and interpreted without original training. |
| 5. Analysis | How is evidence compared? | Descriptive study facts, algorithm characteristics and evaluation metrics are compared cautiously. |
| 6. Discussion | What do findings mean for organizations? | Error costs, data drift and operational controls matter alongside accuracy. |
| 7. Conclusion | What should be done? | Benchmark fairly, choose for the environment and use layered security. |
| 8. References | Where did evidence come from? | Trace every major academic claim to its publication. |

### How to explain the two comparison tables

**Study evidence table:** Summarizes what specific papers studied. It is **not** a single scoreboard. **Algorithm comparison table:** Summarizes general design strengths and limitations; it is a reasoned technical comparison, not a new measurement.

---

## 10. Likely viva questions and model answers

**Q1. Why did you choose this topic?**  
Phishing is a practical cybersecurity threat and email classification directly applies concepts from my Machine Learning and Artificial Intelligence specialization. The comparison is focused enough for a secondary-research minor project and relevant to enterprise IT.

**Q2. What is the difference between Naive Bayes and Random Forest?**  
Naive Bayes estimates class probabilities under a conditional-independence assumption and works well as a lightweight text baseline. Random Forest combines many decision trees and can model interactions between engineered text, link and header features, usually at greater computational cost.

**Q3. What role does NLP play?**  
NLP turns unstructured email text into numerical features through tokenization, normalization, word counts or TF-IDF. For phishing, we should preserve suspicious links and sender-related features instead of cleaning them away.

**Q4. Which algorithm is more accurate?**  
There is no universal answer. Published results depend on datasets, class proportions, features, validation and thresholds. A fair comparison requires both models on the same held-out data with the same information and reported precision, recall, F1 and false-positive rate.

**Q5. What did you personally do in this research?**  
I organized and interpreted published evidence, explained algorithm theory, compared technical and operational trade-offs, and proposed a fair benchmarking approach. I did **not** claim to train a new classifier or collect original emails.

### More questions worth practicing

**Why not accuracy alone?** Because an all-legitimate classifier can score 90% accuracy on a dataset with 90% legitimate emails while detecting no phishing.  
**What is a false positive?** A legitimate email wrongly quarantined.  
**What is a false negative?** A phishing email that reaches the recipient.  
**What is TF-IDF?** A weighting method that emphasizes terms distinctive to a document relative to a collection.  
**What is data leakage?** Test information accidentally entering model training or tuning.  
**What is concept drift?** The statistical patterns of phishing change over time.  
**Why layered security?** ML can fail; authentication, URL checks, quarantine review and user reporting provide complementary controls.  
**What is future scope?** Compare transformer models, multilingual phishing, time-separated validation and drift-aware retraining in a genuine experiment.

---

## 11. Troubleshooting: when a concept or sentence is confusing

| If you are stuck on… | Ask yourself… | Go to… |
|---|---|---|
| “Secondary research” | Did we review papers or train a new model? | Sections 2–3 of this README; report Chapter 4 |
| “NLP feature” | How does text become a number? | Section 5.1; report Chapter 3.2 |
| “Naive Bayes” | What are prior, likelihood and posterior? | Section 5.2 |
| “Random Forest” | Why use many trees rather than one? | Section 5.3 |
| “High accuracy” | What are precision, recall and false alarms? | Section 6; report Chapter 5.3 |
| “Which model wins?” | Were they tested on identical data? | Sections 5.4 and 7 |
| “Research result” | Is this a published figure, illustration or my own finding? | Section 8; report Chapters 5–6 |
| “APA citation” | Can I trace the claim to a paper and DOI? | Section 8; report References |
| “Ready to submit?” | Have I completed every required component? | Sections 1 and 12 |

**Useful habit:** For any paragraph in the report, answer: **What is the claim? Which source or reasoning supports it? What is the limitation?** If you cannot answer all three, review that paragraph before your viva.

---

## 12. Final submission and self-review checklist

- [ ] Title matches the selected topic and respects the **12-word maximum**.
- [ ] Name, MCA Semester 3, university and **Machine Learning and Artificial Intelligence** specialization are correct.
- [ ] Enrolment number has been entered.
- [ ] Report word count is **2,000–3,500** using the university's applicable counting convention.
- [ ] Times New Roman, 12 pt, double spacing, 1-inch margins.
- [ ] Abstract, all seven substantive chapters and References are present.
- [ ] Every reported numerical finding has a traceable source and is attributed correctly.
- [ ] No hypothetical example is described as a real experiment.
- [ ] APA 6th edition citations, tables, figures and references checked.
- [ ] Spelling, headings, tables and page layout reviewed in Word/PDF preview.
- [ ] Extended abstract/project summary ready for upload.
- [ ] Originality report obtained; meets the university's stated **85% originality** requirement.
- [ ] Part 1 uploads confirmed.
- [ ] All **five viva answers** completed after the portal unlocks them.
- [ ] Confirmation/receipt saved for your records.

### Suggested preparation sequence

**Session 1 (45–60 min):** Read report Chapters 1–3 and README Sections 4–5; explain phishing, NLP and both algorithms aloud.  
**Session 2 (45–60 min):** Work through the confusion-matrix example without looking; explain why accuracy can mislead.  
**Session 3 (45–60 min):** Review the evidence table, each cited study's contribution, and the research limitations.  
**Session 4 (30–45 min):** Practice the five viva answers; finish formatting and submission checks.

---

## 13. Essential glossary

- **Algorithm:** A procedure for making calculations or decisions.
- **Baseline:** A simple reference model against which alternatives are judged.
- **Bayes' theorem:** Rule for updating probabilities using evidence.
- **Classifier:** Model that assigns categories to inputs.
- **Corpus:** Collection of text documents or emails.
- **Cross-validation:** Repeated partitioning of training data for model assessment/tuning.
- **Decision tree:** A model making sequential feature-based splits.
- **Ensemble:** Combination of several models.
- **Feature:** Numerical or encoded information supplied to a model.
- **Feature importance:** Model-dependent summary of predictor contribution, not causal proof.
- **F1-score:** Harmonic mean of precision and recall.
- **Hyperparameter:** Configuration chosen before or during model tuning.
- **Inference:** Making predictions on new inputs using a fitted model.
- **Label:** Known category used for supervised training.
- **NLP:** Natural Language Processing, methods for analyzing human language.
- **Overfitting:** Learning training-specific noise rather than generalizable patterns.
- **Precision:** Fraction of predicted phishing messages that are actually phishing.
- **Recall:** Fraction of actual phishing messages detected.
- **Secondary research:** Analysis and synthesis of already published material.
- **Sparse vector:** Numerical representation containing mostly zero values.
- **TF-IDF:** Term Frequency–Inverse Document Frequency, a word-weighting representation.
- **Threshold:** Score cutoff used to turn model output into a decision.
- **Training set:** Examples used to fit model parameters.
- **Validation set:** Data used to tune settings without touching the final test set.
- **Test set:** Held-out data used for final performance assessment.

---

## 14. Important academic integrity note

This README explains and supplements the report. It does **not** certify originality, guarantee a grade, or replace independent reading of the cited sources. Before submission, ensure the final report reflects your understanding, that you can explain each claim in your own words, and that all factual findings are accurately attributed. If your university issues updated rules, those official instructions take precedence over this guide.
