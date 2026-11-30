# Saudi Graduates Impact Observatory

**A prototype platform for tracking the developmental impact of international graduates of Saudi universities.**

This repository accompanies the paper:

> Karim, R., & Zuber, A. (2026). *A proposed framework and digital platform for tracking the developmental impact of international graduates of Saudi universities: Lessons from global scholarship programmes* [Manuscript submitted for publication].

> **All graduate records and stories in this repository are synthetic (computer-generated). No real person is represented.** Data entered into the tool stay in the user's own browser and are never sent anywhere.

## Download and run

**Option 1: download the tool only.** Download [`index.html`](index.html) (click the file, then "Download raw file") and double-click it. It opens in any modern browser (Edge, Chrome, Firefox, Safari), works offline and needs no installation.

**Option 2: use it online.** If GitHub Pages is enabled for this repository, the tool runs at `https://<username>.github.io/saudi-graduates-impact-observatory/`.

**Option 3: download everything.** Click **Code → Download ZIP**, unzip, and open `index.html`.

Use the button at the top right to switch between Arabic and English. **Reset demo** clears anything you have entered.

## What the tool does

| Tab | Purpose |
|---|---|
| Impact dashboard | Headline indicators; contributions by eight impact domains; reach (individual, institutional, national); tracer response by wave (+1, +3, +5, +10 years); engagement funnel; SDG mapping; country table; filters by university, region, degree and cohort |
| Tracer survey | Core graduate questionnaire with a consent gate (no consent, no storage) and a live preview of the AI coding |
| Stories & AI coding | Bilingual coding of graduates' accounts into impact domains, with highlighted evidence words, confidence, review flags, and human confirm/override |
| Networks | Partnerships with Saudi institutions by university and region; alumni chapters; "connector" graduates |
| Governance & ethics | Consent rate, exclusions, fairness check of AI coding by language, audit trail, and privacy/responsible-AI controls (PDPL, SDAIA AI Ethics Principles) |
| Action plan | 14 implementation actions with lead body, time horizon, monitoring indicator and status |
| Framework & methods | Impact domains, coding vocabulary, Impact Index formula and limitations |

**Impact Index** (0–100) = 100 × min(1, (number of domains × level of reach + 2 × partnership with a Saudi institution + 1 × mentoring) / 12). It is a monitoring summary for comparing groups, not a score for ranking individuals. The weights are provisional.

## Repository contents

```
index.html                         the ready-to-use tool (template + synthetic data)
src/template.html                  application source (HTML, CSS, JavaScript; no external libraries)
data/synthetic_graduates.json      600 synthetic graduate records
scripts/generate_synthetic_data.py regenerates the synthetic dataset (fixed random seed 2026)
scripts/build.py                   inserts the dataset into the template to produce index.html
docs/screenshots/                  screenshots used in the paper
```

To rebuild from source (Python 3, standard library only):

```
python scripts/generate_synthetic_data.py
python scripts/build.py
```

## Limitations

- **Synthetic data.** The data are synthetic, and every figure shown in the tool is illustrative.
- **Transparent keyword coder.** The AI coder in this prototype is a transparent bilingual keyword model, chosen so every decision can be traced to highlighted evidence. It misses contributions described indirectly. A production system should use a validated model with mandatory human review.
- **Not yet production-ready.** A national deployment would need consented real data, authentication, encryption, hosting in the Kingdom and a data protection impact assessment.

## Citation

If you use this tool, please cite the paper above (see also `CITATION.cff`).

## License

Code: MIT License (see `LICENSE`). The synthetic dataset may be reused freely with attribution.

---

## ملخص بالعربية

**مرصد أثر خريجي الجامعات السعودية**: نموذج أولي لمنصة رقمية لتتبع الأثر التنموي للخريجين الدوليين من الجامعات السعودية، يرافق البحث المذكور أعلاه.

- **طريقة التشغيل:** حمّل ملف `index.html` وافتحه بالنقر المزدوج في أي متصفح حديث، فهو يعمل دون اتصال بالإنترنت ودون تثبيت. ويمكن التبديل بين العربية والإنجليزية من الزر أعلى الصفحة.
- **المحتوى:**
  - لوحة لمؤشرات الأثر؛
  - استبانة لتتبع الخريجين مع اشتراط الموافقة المسبقة؛
  - ترميز آلي لقصص الخريجين مع مراجعة بشرية؛
  - عرض لشبكات الشراكة؛
  - لوحة للحوكمة وحماية البيانات وفق نظام حماية البيانات الشخصية؛
  - خطة عمل من أربع عشرة مبادرة.
- **تنبيه:** جميع البيانات مصطنعة لأغراض العرض، ولا تمثل أشخاصاً حقيقيين، وتبقى أي بيانات مُدخلة داخل متصفح المستخدم فقط.
