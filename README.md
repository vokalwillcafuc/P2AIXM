# Product-to-AIXM (P2AIXM)

**Review evidence and a research prototype for aeronautical information digitalization**

A chart label, a table entry and an operational notice may describe the same aeronautical feature. Product-to-AIXM connects those pieces of evidence to feature identities, properties and periods of applicability in the Aeronautical Information Exchange Model (AIXM). This repository accompanies a review of artificial intelligence in aeronautical information digitalization.

[Browse 170 sources](review/references.md) · [Inspect 74 tasks](review/tables/direct_tasks.csv) · [Reproduce the analyses](REPRODUCIBILITY.md) · [Read the rights statement](RIGHTS.md)

> **Research use only.** The examples use fictitious or historical data. Do not use the software, data or outputs for navigation or operational decisions.

## Find the evidence behind a result

| Question | Inspect | What you can check |
| --- | --- | --- |
| Which sources entered the synthesis? | [Source register](review/tables/sources.csv) and [coding guide](review/README.md) | 170 sources, 48 direct studies and 122 supporting sources |
| What did the direct studies evaluate? | [Primary focus](review/primary_focus.csv), [study matrix](review/tables/figure4_studies.csv) and [task matrix](review/tables/figure4_tasks.csv) | Figures 3–4, including 53 quantitatively evaluated tasks and 21 worked examples |
| Which studies reported both extraction and exchange? | [Study coverage](review/tables/study_coverage.csv) and [exchange groups](review/references.md#exchange-or-verification) | One of 13 exchange or verification studies also reported a distinct fields and structure task |
| What changed when evidence was withheld or altered? | [Table 7 conditions](historical/conditions.csv) and [archived checks](historical/README.md) | Recount 17 input conditions, 42 feature–time comparisons and 45 recorded XML path checks |
| Which selected DONLON items survived mapping? | [Expected Table 8 counts](benchmarks/table8.json) and [expanded inputs](examples/expanded/) | Run the conversion, read back the XML and check the selected items |

The overlap in the third row is [S047, Morărașu and Roman](review/references.md#s047). The authors evaluated extraction and conversion on different samples. The overlap identifies what was reported together. It cannot quantify how extraction errors propagated into the final records.

## Start with the evidence

Run these commands from the repository root with Python 3.12. They use the standard library and require no network, accounts, models or original PDFs.

```sh
python tools/check_files.py
python tools/review_counts.py
python historical/check.py
```

## Run the DONLON example

In a fresh Python 3.12 environment, install the dependency, fetch the pinned schema files and run the expanded example. For a verified local cache, see the [offline instructions](REPRODUCIBILITY.md#schema-dependencies).

```sh
python -m pip install -r requirements.txt
python tools/fetch_standards.py
python tools/reproduce.py --only A2
```

Read `outputs/extended/table8.json` alongside `outputs/extended/aixm.xml` and `outputs/extended/experiment_A.json`. The expanded example selects 214 features across 12 feature types from 1,028 fictitious source features. The reference records were also used to develop the mapping rules. Agreement on the 1,289 selected items measures consistency within that scope.

## What the prototype does

The prototype accepts structured fragments. It checks the supplied identifiers and source references, associates fragments with features, records the mapping decisions and temporal conditions, and generates selected AIXM 5.2 elements. A separate reader compares the XML with the reference records. The [code](p2aixm/), [mapping configuration](config/) and [examples](examples/) make these steps inspectable.

The public run starts after extraction. It does not assess an AI model on raw publications or estimate performance across independent providers. Full Digital NOTAM scenario conformance, complete business-rule coverage and operational accuracy remain outside its scope. Historical inputs and original XML are excluded. The HFW example covers service availability only.

See [reproduction details](REPRODUCIBILITY.md), [feature coverage](FEATURE_COVERAGE.csv), [product coverage](PRODUCT_COVERAGE.csv), [rule coverage](RULE_COVERAGE.csv) and [third-party notices](THIRD_PARTY_NOTICES.md). Original materials are distributed with rights reserved.
