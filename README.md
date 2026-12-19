# Editorial migration and publishing quality checks

**Portfolio project by John Gordon | Expat Choice / AI-enabled commercial strategy**

## Status
Documented migration and QA requirements; no production Drupal code or access credentials included.

This public reference is a newly prepared, simplified example of the approach. It is not copied from a private production repository and does not establish a historical deployment or commercial outcome. Example records are fictional.

## Business purpose
Preserve article identities, canonical paths, original dates, attribution and media during editorial refreshes.

## Reference architecture
```mermaid
flowchart TD
    S0["Export metadata"] --> S1
    S1["compare snapshots"] --> S2
    S2["flag editorial differences"] --> S3
    S3["human authorisation"] --> S4
    S4["publish"] --> S5
    S5["verify public URL"]
```

## Workflow and practical example
Export metadata, compare snapshots, flag editorial differences, human authorisation, publish, verify public URL.

Run the dependency-free Python example:
```sh
python3 demo.py
```
Compare immutable migration fields before allowing a review to proceed. The script includes basic assertions using synthetic records and has no network or account dependencies.

## Measurement
Track attribution errors, broken links, unresolved publication issues and accessibility findings.

## Next milestone
Test on exported synthetic records before using an authorised staging environment.

## Privacy and ownership
No credentials, customer records, private prompts, production configuration or proprietary scoring rules are included. This is public-facing portfolio documentation; no licence to private intellectual property is granted.

## Related professional work
- [Expat Choice](https://www.expatchoice.asia/)
- [Authority Hub Partnerships](https://www.expatchoice.asia/lifestyle/news/authorityhubpartnerships)

The linked public material is provided for context; this example is not evidence that the code runs on the live website.

## Explore the complete portfolio

[Explore John Gordon’s 22-project portfolio map ↗](PORTFOLIO.md)
