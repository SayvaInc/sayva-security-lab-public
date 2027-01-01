# sayva-security-lab-public
Deliberately broken test code for comparing GitHub's free security features. Do not deploy.

## Warning

**The flaws in this repo are deliberate. Do not deploy, run or copy this code.** Every secret is a made-up value that never worked. There is no client, employer, family or personal data here.

`sayva-security-lab` (private) and `sayva-security-lab-public` (public) hold the same flaws. Only this README's title and first line differ.

## What is here

| Path | Contents |
| --- | --- |
| `app/server.py`, `web/server.js` | 13 code flaws |
| `app/safe.py` | 4 safe versions, to count false alarms |
| `requirements.txt`, `package.json` | 9 outdated packages with published advisories |
| `config/` | 8 fake secrets. Any that push protection blocked are missing. |
| `flaws.csv` | Answer key: file, line and expected result for each item |
| `check_lab.py` | Checks the answer key's line numbers. It fails for any secret that was blocked. |

"Expected" in `flaws.csv` is a prediction, not a result. C09 and S04 are marked as likely misses: C09 needs knowledge of who owns what, and S04 looks like ordinary text.

## Test steps

1. Record each secret that push protection blocked as caught, at the push stage.
2. Merge the pull request in both repos. Dependabot alerts cover the default branch.
3. Wait for the code scanning run to finish. Check that it covered both Python and JavaScript.
4. Open the **Security** tab and compare the alerts with `flaws.csv`. Mark each item caught or missed in the scorecard, for each repo.
5. Count alerts on `app/safe.py` as false alarms.
6. Score only the 9 packages listed in `flaws.csv`. `package-lock.json` also brings in older indirect packages, so expect extra Dependabot alerts.
7. Leave Dependabot's own pull requests unmerged until the scorecard is done, because merging them removes the flaws.

There are deliberately no GitHub Actions workflows here, since a flawed workflow in a public repo could be attacked for real.
