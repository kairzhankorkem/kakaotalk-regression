# KakaoTalk group gift: regression checks
Educational mock, synthetic data only. Not Kakao code.

Requires Python 3.12.

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

Run all four checks:

    python -m pytest -v

| Test | Case | Level |
|---|---|---|
| test_tc02_... | TC-02 | unit |
| test_tc04_... | TC-04 | unit |
| test_tc06_... | TC-06 | integration |
| test_tc09_... | TC-09 | simulated end-to-end |

`evidence/` holds the local run logs. CI: `.github/workflows/regression.yml`.
