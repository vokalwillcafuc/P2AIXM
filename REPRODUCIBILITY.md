# Reproduction guide

The three analyses have different evidence requirements. The review and historical summaries work offline with the Python standard library. The DONLON conversion also needs lxml and the verified schema files. Start with a clean checkout. Run the commands from its root and leave `P2AIXM_HOME` unset.

## Check a downloaded copy

```sh
python tools/check_files.py
python tools/review_counts.py
python historical/check.py
```

The first script checks the files listed in [SHA256SUMS](SHA256SUMS), excluding the manifest itself. Git attributes preserve the original bytes of reference fixtures. Run this check before any edits or optional fixture regeneration.

- **Review.** [evidence.json](review/evidence.json) and [primary_focus.csv](review/primary_focus.csv) are the inputs. The script recomputes the counts and all six [CSV tables](review/tables/) and fails on discrepancies. It checks source roles, joins, locators, identifiers and counts. These checks cannot establish the correctness of the original human coding or reconstruct the search and screening history. See the [counting rules](review/README.md).
- **Historical cases.** The [archived summaries](historical/) allow independent arithmetic and interval checks. A fresh conversion from the original notices and publications is unavailable here. See [what each check establishes](historical/README.md).

## Schema dependencies

Use CPython 3.12 in a clean environment. A CPU is sufficient. A source checkout works without installing the package itself. If desired, install the command-line package with `python -m pip install .` after installing the pinned requirement.

```sh
python -m pip install -r requirements.txt
python tools/fetch_standards.py
```

The downloader checks 57 SHA-256 digests against the [manifest](standards/aixm52/sources.json) and unpacks the verified AIXM schema archive. First-time downloads depend on the upstream sites. A missing or changed file stops the check. Keep the checksums fixed when reproducing this version.

For an offline run with lxml already installed, supply a cache from a verified setup. Replace the path below with its `standards/aixm52` directory, containing `aixm_5_2_0_xsd.zip` and the `external` subtree. The offline flag disallows network fallback.

```sh
python tools/fetch_standards.py --offline --cache-root "/path/to/standards/aixm52"
```

## Table 8

```sh
python tools/reproduce.py --only A2
```

The [expanded manifest](examples/expanded/manifest.json) identifies the constructed table, label and database inputs. The [projection reader](tools/evaluate_reference.py) checks the generated XML against a frozen reference. The reference and the implementation share a declared scope. The reader checks each selected occurrence, its unit and time interval, as well as references and nil semantics where applicable.

| Check | Expected agreement | Unit |
| --- | ---: | --- |
| Selected information | 1,289 / 1,289 | Items |
| Feature relationships | 109 / 109 | References within those items |
| Explicit nil values | 180 / 180 | Items with nil semantics |
| Symbolic vertical limits | 31 / 31 | Lower or upper limits |
| Schema validation | 1 / 1 | Generated dataset |

The 180 nil items comprise 54 marked `inapplicable`, 48 marked `unknown` and 78 without a stated reason. The 31 limits comprise 25 lower limits of `GND` and six upper limits of `UNL`. Other occurrences of `GND` in type fields do not count as limits. The three item subsets are included in 1,289. The numbers in [table8.json](benchmarks/table8.json) are pairs of matching and assessed counts.

Inspect `outputs/extended/` for the following files.

| File | Contents |
| --- | --- |
| `aixm.xml` | Generated AIXM 5.2 example |
| `mapping_plans.json`, `provenance.json` | Mapping decisions and source references |
| `report.json` | Implemented structural checks and checks outside scope |
| `experiment_A.json` | One readback result per selected item |
| `table8.json` | Recomputed counts compared with the archived benchmark |

The experiment retains source identifiers and checks selected mappings between versions 5.1.1 and 5.2. See the [version rules](standards/version_compatibility.csv). The results cannot measure raw document extraction, automated disambiguation, generalisation or the correctness of every feature in the original dataset.

## Additional runs

```sh
python -m p2aixm --output outputs/demo
python tools/reproduce.py
python -m unittest discover -s tests -v
```

The first command runs the small example. The second runs A2, ABC and A3, recording stage completion in `outputs/verification/reproduction.json`. The last command runs software tests separately. For a single stage, pass `--only A2`, `--only ABC` or `--only A3` to `tools/reproduce.py`.

| Stage | Scope | Main result |
| --- | --- | --- |
| A2 | Expanded DONLON conversion and readback | `outputs/extended/table8.json` |
| ABC | Small DONLON subset, synthetic controls and test suite. C is explicitly skipped because historical sources are excluded. | `outputs/v03/summary.json` |
| A3 | Controlled changes to identifiers and matching context | `outputs/association/summary.json` |

The small subset has 26 features and 106 items. It overlaps the expanded subset, so the counts cannot be added. Eight tests require excluded historical assets and are skipped on a clean public checkout. Skips are reported separately. A3 uses controlled records and reports counts by condition. Its results describe neither free-text recognition nor a held-out evaluation.

Run separate datasets in fresh output directories. The local registry persists identifiers across runs. Compare the semantic results because run times and generated identifiers may vary. Only a report with `generated_xml` set to true identifies an accepted XML output.

## Optional reconstruction of the supplied fixtures

Use a separate working copy for these commands. They write into the example directories. They are unnecessary for the standard reproduction.

```sh
python tools/fetch_donlon.py
python tools/prepare_reference.py
python tools/prepare_extended.py
```

The downloader verifies the [pinned original dataset and licence](examples/public/source_manifest.json). To avoid network access, pass `--cache-root` followed by a directory containing `Donlon_ALL_Baseline.xml` and `DONLON_LICENSE`. Compare the regenerated references as JSON objects when platforms differ in line endings. The preparation scripts freeze their expected results and store the matching byte checksums.

## Automation

The included GitHub workflow checks the distributed files, review counts and archived tables on pushes and pull requests. The network-dependent DONLON job runs only on manual dispatch. The [coverage tables](PRODUCT_COVERAGE.csv) describe the original research scope and may mention excluded examples. Use the reproduction stages above to identify the subset that can be run here.
