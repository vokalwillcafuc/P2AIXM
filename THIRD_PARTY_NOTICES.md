# Third-party notices

## DONLON 2025

The two examples contain selected and transformed records from the [fictitious DONLON 2025 dataset](https://github.com/aixm/Donlon_2025/tree/cee9597ee2b4f235ad9068d2a9599e3aca9e9f10). Both notices travel with the files. The upstream LICENSE names aixm and the README names EUROCONTROL and includes a non-endorsement condition. No endorsement is implied.

| Subset | Source manifest | Original notices |
| --- | --- | --- |
| Small example | [Revision and digest](examples/public/source_manifest.json) | [LICENSE](examples/public/DONLON_LICENSE) · [README](examples/public/DONLON_README.md) |
| Expanded example | [Revision and digest](examples/expanded/source_manifest.json) | [LICENSE](examples/expanded/DONLON_LICENSE) · [README](examples/expanded/DONLON_README.md) |
| Packaged small example | [Revision and digest](p2aixm/resources/examples/public/source_manifest.json) | [LICENSE](p2aixm/resources/examples/public/DONLON_LICENSE) · [README](p2aixm/resources/examples/public/DONLON_README.md) |

The examples use constructed table, label and database records from selected 5.1.1 elements. See the [projection rules](standards/version_compatibility.csv). The data are fictional and unsuitable for flight operations.

## Dependencies and source material

AIXM, GML, ISO and W3C schema resources remain with their providers. The [manifest](standards/aixm52/sources.json) records locations and checksums. The downloader uses HTTPS. Retain the copyright headers in downloaded resources. Python, lxml and build tools are separate dependencies under their respective terms.

Full-text publications, original historical notices, charts, AIP pages, private operational files, model weights and model responses are excluded. The [review](review/) and [historical tables](historical/) document the analyses within the scope described in their own guides.
