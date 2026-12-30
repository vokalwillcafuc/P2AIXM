# Review evidence

The review classified **170 sources** and recorded **210 uses of those sources**. The analysis of task coverage draws on 74 tasks from 48 direct aeronautical studies. The other 136 records document how the remaining 122 sources informed the review.

[Browse the sources and tasks](references.md) · [Find the exchange studies](references.md#exchange-or-verification) · [View the counts](counts.json)

## How to check a result

For example, the review identified **13 publications** with an exchange or verification output. Seven covered checking or correction, two covered airspace data entry and publication, one covered survey verification and product generation, and three mapped notices to digital instances. Several of these tasks start with structured data, so the full set of 13 cannot serve as a denominator for measuring the success of field extraction.

1. Open [study coverage](tables/study_coverage.csv) and locate the publications with an exchange or verification output. [S052](references.md#s052) contributed two such tasks, giving 14 tasks across the 13 publications.
2. Look for a second output in the *Fields and structure* family. The only publication in both groups is [S047](references.md#s047), Morărașu and Roman, manuscript key `ref020`.
3. Find `T045` and `T046` in [direct tasks](tables/direct_tasks.csv). The first covers extraction and the second covers conversion. The paper reports separate samples of 90 annotated notices and 3,068 operational notices. Their results cannot establish which extraction errors led to particular conversion failures.

To check all published summary files against the coding records, run this command from the repository root.

```sh
python tools/review_counts.py
```

The [script](../tools/review_counts.py) reads [evidence.json](evidence.json) and [primary_focus.csv](primary_focus.csv), recomputes the counts and compares them with [counts.json](counts.json) and the [CSV tables](tables/). It returns an error if the files disagree. The command works offline. Add `--write` to regenerate the derived JSON and CSV files after editing the inputs. The Markdown index is a reading copy for this release.

## How to count the evidence

| Analysis | Counting unit | Where to look |
| --- | --- | --- |
| Review composition | One primary role per source. Sum `record_count` within each role to count records. | [Sources](tables/sources.csv) |
| Figure 3 | One primary research focus per direct publication. The 48 publications occupy eight categories. | [Primary focus](primary_focus.csv) |
| Figure 4, upper panel | Distinct publications for each input and output family. Count a publication once in a cell, even if several of its tasks contribute. | [Study counts](tables/figure4_studies.csv) |
| Figure 4, lower panel | One task per distinct output. Several metrics for the same output stay together. | [Task counts](tables/figure4_tasks.csv) |
| Coverage across families | Group the 74 tasks by publication. 34 publications cover one family and 14 cover several. | [Study coverage](tables/study_coverage.csv) |
| Other evidence | Records from operational studies, transferable methods, reviews, standards and industry sources. These records do not enter the direct study counts. | [Supporting records](tables/supporting_records.csv) |

Seven publications used two input categories. The six input totals therefore add to 55. A study can also contribute to several output families within the same row. To find its row total, count distinct source IDs across the row. For example, 20 publications focused on NOTAMs or Digital NOTAMs, while 22 used notices as an input.

The unit of analysis is a publication. Related publications can share data or cases. For example, [S011](references.md#s011) and [S015](references.md#s015) both describe the Ohrid airspace case. Counts of publications do not measure the number of independent experiments.

## Data dictionary

The UTF-8 JSON file uses `schema_version` 1. Use `sources.id` to join records by `source_id`. The IDs remain distinct from bibliography numbering.

| Collection | Fields | Meaning |
| --- | --- | --- |
| `sources` | `id`, `ref_key` | Stable source identifier (`S001`–`S170`) and manuscript bibliography key. Other references in the manuscript fall outside the core corpus. |
| `sources` | `authors`, `title`, `citation`, `doi`, `url` | Bibliographic information as cited in the review. Author strings preserve abbreviated lists. The DOI field holds the identifier without a resolver prefix. The URL points to the DOI or another supplied source link. |
| `sources` | `role`, `record_count`, `exchange_group` | Primary role, number of linked records and the more specific purpose assigned to each of the 13 exchange or verification studies. |
| `tasks` | `id`, `source_id`, `inputs` | Direct task (`T001`–`T074`), source and one or more input categories. |
| `tasks` | `task`, `output`, `family` | The operation, its reported output and the primary output family assigned by the review. |
| `supporting_records` | `id`, `source_id`, `use`, `family` | Supporting record (`U001`–`U136`), source, short English description and output family where originally coded. The 99 uncategorised records retain a null family. |
| Both record collections | `evaluation`, `locator` | Form of evidence and page locations. Page numbers start at 1 in the reviewed file, including any cover. Printed pagination and other versions may differ. Some locators include table or figure numbers. |
| `primary_focus.csv` | `primary_focus`, `source_id` | Main research objective and source identifier for each direct study. |

A null bibliographic field means that no value was supplied or the identifier was uncertain. The 170 entries provide 144 DOI links and eight other source links. For S080 the link identifies the [NASA conference paper](https://ntrs.nasa.gov/citations/20220007192) used for coding. The DOI has been left blank because published title metadata vary. The review files contain bibliographic metadata and concise descriptions of the coding decisions. Full texts and the underlying study datasets remain with their respective providers.

The 74 direct tasks comprise 53 quantitative evaluations and 21 worked examples. These labels describe how authors assessed or illustrated an output. They do not report the quality of the result. The supporting records also use *Qualitative evaluation*, *Conceptual discussion* and *Specification* where appropriate.

## Scope of replication

The files support recalculation of review counts and inspection of individual assignments against a reader's copy of a publication. They contain the final coded corpus. Re-running the counts cannot reproduce the original database searches, screening decisions, reviewer agreement or performance tests from the cited studies.
