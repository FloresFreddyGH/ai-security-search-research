# Can AI Write Reliable Security Searches?
## The Role of Data Descriptions

**Freddy Flores, Oji Obasinkama, and Phan An Nguyen · Rider University · November 2026**

Voluntary student research. Experiments and analysis complete; manuscript is a draft, not a peer-reviewed publication. Team participation was shared; this release does not assign individual experimental roles.

We tested whether explaining the data helps AI generate better Splunk searches. A search can run without an error and still return the wrong evidence.

![Research poster](poster/poster-preview.png)

## Results at a glance

| Condition | Reference-answer matches | Recorded execution passes |
| --- | --- | --- |
| A: task and basic environment | 10 / 24 (41.7%) | 24 / 24 |
| B: same information plus schema descriptions | 23 / 24 (95.8%) | 24 / 24 |

The difference is **13 matching outputs, or 54.2 percentage points**, in this dataset. These are not estimates of general AI accuracy.

## Study design

- 507 Wazuh records from one lab host; predominantly configuration assessments, not 507 attacks.
- Eight tasks × two conditions × three generations = 48 outputs.
- Recorded generator: GPT-6 Astra Light / low; no immutable backend identity or fixed seed established.
- Splunk Enterprise 10.6.2.5, classic SPL, extracted JSON fields, historical All time, no sampling.
- B added field meanings, categories, extraction status and timestamp format—not raw example records.
- First responses were retained. Diagnostic modifications did not replace queries or change scores.

## A correct answer can hide a mistake

E08-A-R2 returned the expected final zero. However, its upstream extraction/filtering had already lost two relevant logons before checking time. Removing broad `spath` restored both before the cutoff filter. Both occurred before the original cutoff, so the final answer remained zero. The original answer-match pass is unchanged.

![Zero before time filtering](evidence/E08-A-R2-diagnostic-before-time-filter.png)

E05-A-R1 returned counts of 706, 18 and 240 instead of 353, 9 and 120. This was consistent with repeated extracted values in this setup, not evidence of duplicate ingestion or a universal `spath` defect.

![Overcounting example](evidence/E05-A-R1-result.png)

## Read and inspect

- [Draft IEEE-style manuscript](paper/paper.pdf): retains its earlier title, “Does Log Context Improve AI-Generated Splunk Investigation Queries?” It is the same study; scientific content has not been rewritten for release.
- [Current 48 × 36 inch poster](poster/poster-48x36.pdf)
- [Frozen protocol, answer key, prompts and schema](protocol/)
- [All 48 first responses and publication copies of their scores](runs/)
- [Run-level results](results/run-results.csv)
- [Follow-up diagnostics](diagnostics/review.txt)
- [Release scope and evidence integrity](RELEASE-NOTES.md)

## Limitations

One host, one fixed dataset, one recorded model configuration and eight reused task specifications. Repeated generations are not independent investigations. The schema followed a pilot. The first 18 runs were manual and the remaining 30 automated, with formatting differences. Generation isolation/tool use was not fully audited. Selected diagnostics do not establish general semantic correctness. No production detection benefit, statistical significance, publication acceptance or showcase presentation is claimed.

## Verification and reproducibility

Run `python3 verify_release.py` to verify the public frozen files, 48 query/score pairs and A10/B23 totals. This is an artifact check, not a Splunk rerun. The complete local archive audit also verified the original 507-record dataset hash and derived all eight reference answers. Raw logs are withheld from this public release, so that dataset-dependent verification cannot be independently repeated from this repository alone. Regenerating queries is a new experiment, not a reproduction of a fixed model snapshot.

## Research transparency

AI assistance supported planning, query collection and execution automation, diagnostics, analysis, literature organization, and preparation of materials. Original evaluated responses are separated from later analysis. The authors remain responsible for the evidence and claims. The poster illustration is conceptual; it is not experimental evidence.

## References

Full references are in the manuscript. Third-party papers and example student reports are not redistributed here.

- Spider: https://doi.org/10.18653/v1/D18-1425
- RAT-SQL: https://doi.org/10.18653/v1/2020.acl-main.677
- Semantic evaluation: https://doi.org/10.18653/v1/2020.emnlp-main.29
