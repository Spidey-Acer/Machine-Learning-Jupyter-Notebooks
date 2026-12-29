# Can a detector catch an attack it has never seen?

Can a decision tree detect attacks of a kind left out of training? Often it cannot, with mean recall falling from **66.92% to 15.88%** for the kinds left out.

![Recall by attack kind for trees fitted with and without that kind](figures/recall.png)

The diamonds show how often a tree caught attacks of a kind present in training. Each blue bar shows what happened when that kind was absent from fitting and threshold selection. Both use the same test flows.

**Mean recall fell from 66.92% to 15.88%** when each attack kind was withheld, giving all 14 kinds equal weight. For PortScan, detections fell from 18,204 to 22 out of 18,258 test flows.

The chart gives the number of test flows (n) for each kind. Heartbleed had just 2, web SQL injection 5 and Infiltration 7. Excluding these three from the average, recall still fell from **74.79% to 20.21%**.

With all kinds represented in training, the decision tree reached **0.99612 test average precision** and raised **28.12 false alarms per 10,000 normal flows**. That overall score hides how often the tree missed rare attacks.

## How the comparison works

- Remove exact repeats and keep matching rounded measurements in the same split, even across ports and labels.
- Compare a constant baseline, logistic regression and a decision tree by validation average precision. Use the harmonic mean of validation precision and recall to set the alarm threshold.
- Reserve destination port for a separate check. Port alone scored 0.61194 validation average precision, against 0.168940 for a constant score.
- See the [executed notebook](network-threats.ipynb) for counts, rare labels and per-kind results.

These CICIDS2017 flows came from a single laboratory week in July 2017. Related attacks can share patterns, and rare kinds have very few test flows. Live performance is unknown.

## Run locally

Follow the [data instructions](data/README.md). In an activated Python environment at the project root, run

```sh
python -m pip install -r requirements.txt
jupyter nbconvert --execute --to notebook --inplace --ExecutePreprocessor.timeout=-1 network-threats.ipynb
python -m pytest -q
```

## Credit

Data from the Canadian Institute for Cybersecurity, University of New Brunswick. Cite Sharafaldin, Lashkari and Ghorbani, *Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization*, ICISSP 2018. The MIT licence applies to the code.
