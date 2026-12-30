# Source and task index

Find a source by its identifier, author, title or manuscript key. Each entry gives the citation and the records linked to it. Page numbers count from the first page of the reviewed file, including any cover. See the [coding guide](README.md) for definitions and counting rules.

| Primary role | Sources | Records |
| --- | ---: | ---: |
| [Direct aeronautical information studies](#direct-aeronautical-information-studies) | 48 | 74 |
| [Related operational studies](#related-operational-studies) | 29 | 31 |
| [Transferable technical studies](#transferable-technical-studies) | 67 | 78 |
| [Reviews and methodological studies](#reviews-and-methodological-studies) | 16 | 16 |
| [Standards and industry materials](#standards-and-industry-materials) | 10 | 11 |

### Exchange or verification

The 13 sources below contributed 14 tasks. [S047](#s047) also reported an extraction task in the fields and structure family.

| What the study covered | Sources |
| --- | --- |
| Checking or correction | [S001](#s001), [S002](#s002), [S003](#s003), [S007](#s007), [S031](#s031), [S043](#s043), [S070](#s070) |
| Airspace data entry and publication | [S011](#s011), [S015](#s015) |
| NOTAM to digital instance | [S023](#s023), [S047](#s047), [S052](#s052) |
| Survey verification and product generation | [S058](#s058) |

## Direct aeronautical information studies

### S001

`ref096` · Cross-product studies · Checking or correction

A. Assaliky et al. Analisis Perbedaan Kolerasi Data AIP Text dengan Data Chart pada Bandar Udara Sultan Mahmud Badaruddin II. Aviation Business and Operations Journal 2 (2) (2025) 112–119 (in Indonesian). [doi.org/10.54147/jobp.v2i02.1298](https://doi.org/10.54147/jobp.v2i02.1298)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T001 | AIP documents, Aeronautical charts | **Check taxiway data across products.** Discrepant pavement codes for taxiway G and the source of the discrepancy. | Exchange and verification | Worked example | 1, 4–6 |

### S002

`ref019` · Cross-product studies · Checking or correction

J.A. Pérez-Castán et al., Artificial intelligence applications in aeronautical information management: Error detection through artificial intelligence during product preparation, Transportation Research Procedia 91 (2025) 61–66. [doi.org/10.1016/j.trpro.2025.10.009](https://doi.org/10.1016/j.trpro.2025.10.009)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T002 | AIP documents, Aeronautical charts | **Compare data before publication.** Differences in frequencies, altitudes, names and coordinates. | Exchange and verification | Quantitative evaluation | 3–5 |

### S003

`ref095` · AIP documents and data · Checking or correction

I.U.W.N. Wening, R.F. Saputra, M. Rifai, Fachrurrazy. Enhancing data verification and validation systems to improve the accuracy of Indonesian Aeronautical Information Publication. Airman: Jurnal Teknik dan Keselamatan Transportasi 8 (2) (2025) 52–62. [doi.org/10.46509/ajtk.v8i2.835](https://doi.org/10.46509/ajtk.v8i2.835)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T003 | AIP documents | **Check AIP entries against external records.** Findings for GEN 1.3, GEN 1.7 and related entries. | Exchange and verification | Worked example | 1, 5–7 |

### S004

`ref082` · AIP documents and data

M.M.S.N.B. de Magalhães. Improvement of Airport Related Operational Information Management. Instituto Superior Técnico, Universidade de Lisboa, 2022.

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T004 | AIP documents | **Identify AIP sections and extract tables.** Runway and declared-distance records from AD 2.2, 2.12 and 2.13. | Fields and structure | Quantitative evaluation | 5–9 |
| T005 | AIP documents | **Load values into relational tables.** Keyed runway, intersection and declared-distance tuples. | Fields and structure | Worked example | 7–10 |

### S007

`ref122` · Aerodrome mapping and location data · Checking or correction

C. Ji, L. Cheng, N. Li, F. Zeng, M. Li. Validation of global airport spatial locations from open databases using deep learning for runway detection. IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing 14 (2021) 1120–1131. [doi.org/10.1109/JSTARS.2020.3034609](https://doi.org/10.1109/JSTARS.2020.3034609)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T006 | Structured aeronautical data, Survey and sensor observations | **Merge airport records and verify locations.** Candidate locations and runway-presence scores. | Exchange and verification | Quantitative evaluation | 1 |

### S008

`ref086` · AIP documents and data

K. Tang, X. Lai, Y. Li. Research on aviation information text extraction methods based on ERNIE. Modern Information Technology 10 (7) (2026) 58–61, 67 (in Chinese). [doi.org/10.19850/j.cnki.2096-4706.2026.07.012](https://doi.org/10.19850/j.cnki.2096-4706.2026.07.012)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T007 | AIP documents | **Identify aeronautical named entities.** Terms and text spans labelled by entity type. | Recognition and classification | Quantitative evaluation | 3–4, Table 4 |

### S009

`ref083` · AIP documents and data

X. Lai, H. Zhang, J. Feng, K. Tang. Word frequency analysis for aeronautical information corpus based on text feature extraction. Journal of Civil Aviation Flight University of China 36 (3) (2025) 21–26 (in Chinese).

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T008 | AIP documents | **Analyse keyword co-occurrence.** Keyword frequencies, a co-occurrence matrix and clusters. | Features and relationships | Quantitative evaluation | 2–5 |

### S010

`ref084` · AIP documents and data

X. Lai, S. Li, C. Liang, H. Zhang. Ontology-driven study on information structuring of aeronautical information tables. Computer Science 51 (6A) (2024), 230800150 (in Chinese). [doi.org/10.11896/jsjkx.230800150](https://doi.org/10.11896/jsjkx.230800150)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T009 | AIP documents | **Extract entities from aviation tables.** Typed entities describing airspace, boundaries or restrictions. | Fields and structure | Quantitative evaluation | 4–6 |

### S011

`ref009` · Airspace data encoding · Airspace data entry and publication

A. Shehu, A. Gjika, B. Kamo. A review of the information exchange system in the aeronautical network, the case of Albania. In: 2025 20th Annual System of Systems Engineering Conference (SoSE), IEEE, 2025. [doi.org/10.1109/SOSE66311.2025.11083844](https://doi.org/10.1109/SOSE66311.2025.11083844)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T010 | Other source documents | **Enter cross-border airspace in EAD and publish it.** Ohrid airspace record, index chart and AIS products. | Exchange and verification | Worked example | 4–5 |

### S015

`ref010` · Airspace data encoding · Airspace data entry and publication

A. Shehu, A. Gjika, B. Kamo. Application of the Aeronautical Information Exchange Model: The Ohrid area case. Journal of Computer and Communications 13 (11) (2025) 180–192. [doi.org/10.4236/jcc.2025.1311011](https://doi.org/10.4236/jcc.2025.1311011)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T011 | Other source documents | **Encode and publish airspace properties.** Airspace XML, a two-dimensional view and AIP content. | Exchange and verification | Worked example | 7–11 |

### S016

`ref177` · Cross-product studies

R. Li. Digital Aeronautical Information Management (D-AIM) trials. In: 2009 Integrated Communications, Navigation and Surveillance Conference (ICNS), IEEE, 2009. [doi.org/10.1109/ICNSURV.2009.5172857](https://doi.org/10.1109/ICNSURV.2009.5172857)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T012 | NOTAMs, Structured aeronautical data | **Link temporary closures to specific features.** Closure status for an identified runway or taxiway. | Spatial and temporal state | Worked example | 7–8 |
| T013 | Structured aeronautical data | **Display active airspace in the cockpit.** Airspace activation layer for pilots. | Application and display | Worked example | 5–7 |

### S022

`ref018` · AIP documents and data

Y. Liang, X. Lai, T. Wei, Y. Dai, T²-OPA: Task-aware two-stage object-path alignment for structured aeronautical information mapping, Information 17 (2026) 1194. [doi.org/10.3390/info17121194](https://doi.org/10.3390/info17121194)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T014 | AIP documents | **Map source fields to classes and properties.** Paths from objects to attributes through valid associations. | Features and relationships | Quantitative evaluation | 1, 27, 31–32 |

### S023

`ref178` · Cross-product studies · NOTAM to digital instance

B. Ren, Y. Jiang. The implementation of Aeronautical Information Exchange Model in SWIM. In: X. Sun et al. (Eds.), Advances in Artificial Intelligence and Security, ICAIS 2021, Communications in Computer and Information Science 1423, Springer, 2021, pp. 188–199. [doi.org/10.1007/978-3-030-78618-2_15](https://doi.org/10.1007/978-3-030-78618-2_15)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T015 | AIP documents, NOTAMs | **Combine airport data and a closure notice.** Aerodrome XML with static attributes and operational status. | Exchange and verification | Worked example | 7–11 |

### S026

`ref111` · Cross-product studies

Y. Liu, C. Gu. Aeronautical geographic data modeling based on GML. Geographical Research 31 (1) (2012) 187–194 (in Chinese). [doi.org/10.11821/yj2012010018](https://doi.org/10.11821/yj2012010018)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T016 | Survey and sensor observations, Other source documents | **Harmonise geographic feature descriptions.** A data model for geometry, properties and time. | Fields and structure | Worked example | 4–7 |

### S028

`ref142` · NOTAMs and Digital NOTAMs

X. Lai, T. Wei, L. Lu, Y. Liang, J. Lei, J. Zheng. A hybrid expert-guided framework for type-aware and reliable structured extraction from safety-critical short messages. Expert Systems with Applications 334 (2027) 134840. [doi.org/10.1016/j.eswa.2026.134840](https://doi.org/10.1016/j.eswa.2026.134840)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T017 | NOTAMs | **Route notices by operational type.** One of seven routing labels per notice. | Recognition and classification | Quantitative evaluation | 10, 13–14 |
| T018 | NOTAMs | **Extract, check and repair typed records.** Type-specific fields and processing status. | Fields and structure | Quantitative evaluation | 1, 15–17 |

### S029

`ref128` · NOTAMs and Digital NOTAMs

O. Rey Orozco, L.M. Viso Dominguez, A. Montoya Santamaría, D. Mocholí González, O. García Cantú-Ros. A semi-supervised approach to multi-label classification of NOTAMs using BERT. In: SESAR Innovation Days 2025. Paper 84, 2025.

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T019 | NOTAMs | **Assign multiple topic labels.** Set of topics for each notice. | Recognition and classification | Quantitative evaluation | 1, 5–6 |

### S030

`ref144` · NOTAMs and Digital NOTAMs

X. Lai, J. Zeng, Y. Dai, S. Han. A spatio-temporal Resource Description Framework schema model for aeronautical dynamic information based on semantic analysis. Journal of Information Technology Research 15 (1) (2022) 1–14. [doi.org/10.4018/JITR.299386](https://doi.org/10.4018/JITR.299386)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T020 | NOTAMs | **Link events to times and places.** Ontology instances linking events, times and aerodrome locations. | Features and relationships | Worked example | 8–12 |

### S031

`ref131` · NOTAMs and Digital NOTAMs · Checking or correction

M.M. Morărașu, C.H. Roman. AI-driven optimization of operational NOTAM management. In: 2024 Integrated Communications, Navigation and Surveillance Conference (ICNS). 2024, pp. 1–6. [doi.org/10.1109/ICNS60906.2024.10550725](https://doi.org/10.1109/ICNS60906.2024.10550725)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T021 | NOTAMs | **Check NOTAM Item Q.** Predicted Q-line components and proposed corrections. | Exchange and verification | Quantitative evaluation | 2–5 |

### S032

`ref147` · NOTAMs and Digital NOTAMs

T. Wei, X. Lai, C. Zhang, Y. Liang. AI-driven semantic processing of Notices to Air Missions for aeronautical information management: Ontology-grounded type-aware extraction. Aerospace 13 (8) (2026) 736. [doi.org/10.3390/aerospace13080736](https://doi.org/10.3390/aerospace13080736)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T022 | NOTAMs | **Select an operational type and ontology.** Type label and activated subontology. | Recognition and classification | Quantitative evaluation | 13, 16–17 |
| T023 | NOTAMs | **Extract fields for ontology properties.** Intermediate field records. | Fields and structure | Quantitative evaluation | 13, 17–18 |
| T024 | NOTAMs | **Map fields and relationships to RDF.** Triples linking events, objects and attributes. | Features and relationships | Quantitative evaluation | 13–15, 18–19 |

### S034

`ref135` · NOTAMs and Digital NOTAMs

B. Dong, C. Luo, K. Hao, A. Liu, X. Li. Automated processing method for Chinese NOTAMs based on knowledge graph. Journal of Aerospace Information Systems 21 (11) (2024) 906–913. [doi.org/10.2514/1.I011416](https://doi.org/10.2514/1.I011416)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T025 | NOTAMs | **Identify facilities, conditions and causes.** Token-level entity boundaries and types. | Fields and structure | Quantitative evaluation | 6, Tables 7–8 |
| T026 | NOTAMs | **Classify aerodrome operations.** Operational category associated with the entities. | Recognition and classification | Quantitative evaluation | 5–7 |
| T027 | NOTAMs | **Retrieve responses to reported events.** Links between facilities, states and responses. | Features and relationships | Worked example | 7, Tables 12–14 |

### S035

`ref148` · NOTAMs and Digital NOTAMs

O.G. Salyer, B. Phelps, C. Mourning. Automated visualization of NOTAMs with natural language processing. In: AIAA SciTech 2025 Forum. 2025, Paper 2025-2274. [doi.org/10.2514/6.2025-2274](https://doi.org/10.2514/6.2025-2274)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T028 | NOTAMs | **Extract coordinates, altitudes and activities.** Typed entities and parameters for spatial display. | Fields and structure | Quantitative evaluation | 3–4, Fig. 3 and Table 1 |
| T029 | NOTAMs | **Render the affected area.** Three-dimensional airspace or obstacle geometry. | Application and display | Worked example | 3–6 |

### S036

`ref149` · NOTAMs and Digital NOTAMs

T. Wei, X. Lai, Y. Liang, C. Zhang, R. Kang. BiTE: A bitemporal event-centered database framework for dynamic aeronautical information state management. Information 17 (7) (2026) 710. [doi.org/10.3390/info17070710](https://doi.org/10.3390/info17070710)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T030 | NOTAMs | **Maintain object histories.** Object events, historical versions and current states. | Spatial and temporal state | Quantitative evaluation | 1, 16–18 |
| T031 | NOTAMs | **Reconstruct states at a given time.** Object states and aerodrome overviews. | Spatial and temporal state | Quantitative evaluation | 1, 18–21 |

### S037

`ref127` · NOTAMs and Digital NOTAMs

A.C. Szeto, A. Das. Classification of Notices to Airmen using natural language processing. AIAA SciTech 2024 Forum, AIAA 2024-2585 (2024). [doi.org/10.2514/6.2024-2585](https://doi.org/10.2514/6.2024-2585)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T032 | NOTAMs | **Classify entire notices.** Notice category and confidence. | Recognition and classification | Quantitative evaluation | 6–9 |

### S038

`ref141` · NOTAMs and Digital NOTAMs

M. Liu, Q. Fang, Y. Yang, C. Zhao, K. Cai. Knots: A large-scale multi-agent enhanced expert-annotated dataset and LLM prompt optimization for NOTAM semantic parsing. Advanced Engineering Informatics 69 (2026) 104086. [doi.org/10.1016/j.aei.2025.104086](https://doi.org/10.1016/j.aei.2025.104086)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T033 | NOTAMs | **Identify fields for annotation.** Knots dataset and fields for five operational categories. | Fields and structure | Quantitative evaluation | 1, 8–12 |
| T034 | NOTAMs | **Normalise and infer field values.** Structured records for individual scenarios. | Fields and structure | Quantitative evaluation | 10–13 |

### S039

`ref140` · NOTAMs and Digital NOTAMs

A. Arnold, F. Ernez, C. Kobus, M.-C. Martin. Knowledge extraction from aeronautical messages (NOTAMs) with self-supervised language models for aircraft pilots. In: Proceedings of the 2022 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies—Industry Track. 2022, pp. 188–196. [doi.org/10.18653/v1/2022.naacl-industry.22](https://doi.org/10.18653/v1/2022.naacl-industry.22)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T035 | NOTAMs | **Estimate notice importance.** Importance score per notice. | Recognition and classification | Quantitative evaluation | 1, 3–4 |
| T036 | NOTAMs | **Identify runways, taxiways and restrictions.** Typed text spans. | Fields and structure | Quantitative evaluation | 4–6 |
| T037 | NOTAMs | **Translate free text into Airlang.** Machine-readable Airlang expressions. | Fields and structure | Quantitative evaluation | 5–6 |

### S040

`ref129` · NOTAMs and Digital NOTAMs

R. Gu, Y. Qu, D. Chen, Y. Tang, A. Zhou. Mitigating information overload in aviation safety: AI-driven hierarchical tagging and summarization of NOTAM for pre-flight information bulletin. International Journal of Aviation, Aeronautics, and Aerospace 12 (2) (2025), article 5. [doi.org/10.58940/2374-6793.1978](https://doi.org/10.58940/2374-6793.1978)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T038 | NOTAMs | **Classify notices for briefing selection.** Binary and fine-grained operational labels. | Recognition and classification | Quantitative evaluation | 10–11, 14–18 |

### S041

`ref130` · NOTAMs and Digital NOTAMs

S.S.B. Clarke, P. Maynard, J.A. Almache, S.G. Kumar, S. Rajkumar, A.C. Kemp, R. Pai. Natural language processing analysis of Notices to Airmen for air traffic management optimization. AIAA AVIATION 2021 Forum (2021). [Source link](https://ntrs.nasa.gov/citations/20210017786)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T039 | NOTAMs | **Identify topics and group notices.** Topic keywords, clusters and sample notices. | Recognition and classification | Worked example | 7–11 |
| T040 | NOTAMs | **Extract searchable event parameters.** Typed spans and records for objects, conditions, causes and times. | Fields and structure | Quantitative evaluation | 15–18 |
| T041 | NOTAMs | **Extract answers to questions.** Answer spans describing affected areas and other details. | Fields and structure | Quantitative evaluation | 19–23 |

### S042

`ref143` · NOTAMs and Digital NOTAMs

M. Liu, Q. Fang, Y. Wu, C. Zhao, Y. Yang, K. Cai. NOTAM-Evolve: A knowledge-guided self-evolving optimization framework with LLMs for NOTAM interpretation. In: Proceedings of the Fortieth AAAI Conference on Artificial Intelligence (AAAI-26). 2026, pp. 764–772. [doi.org/10.1609/aaai.v40i1.37043](https://doi.org/10.1609/aaai.v40i1.37043)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T042 | NOTAMs | **Infer operational states.** Scenario records enriched with domain knowledge. | Spatial and temporal state | Quantitative evaluation | 1, 5–7 |

### S043

`ref132` · NOTAMs and Digital NOTAMs · Checking or correction

B. Dong, C. Luo, A. Liu, X. Li. Notice-to-Airmen text-error-correction method based on CCF-MacBERT and knowledge graph. Journal of Aerospace Information Systems 22 (2) (2025) 145–153. [doi.org/10.2514/1.I011481](https://doi.org/10.2514/1.I011481)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T043 | NOTAMs | **Correct spelling errors.** Corrected Chinese NOTAM text. | Exchange and verification | Quantitative evaluation | 1, 6–8 |

### S044

`ref133` · NOTAMs and Digital NOTAMs

Q. Hu, Z. Wu, W. Yin, M. Chen, G. Chen, Y. Yang. Research on NOTAM information extraction of civil aviation with NLP. In: 2023 IEEE 5th International Conference on Civil Aviation Safety and Information Technology (ICCASIT). 2023, pp. 520–523. [doi.org/10.1109/ICCASIT58768.2023.10351768](https://doi.org/10.1109/ICCASIT58768.2023.10351768)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T044 | NOTAMs | **Extract nested entities and events.** Three levels of entity labels and two levels of event labels. | Fields and structure | Quantitative evaluation | 2–4 |

### S047

`ref020` · NOTAMs and Digital NOTAMs · NOTAM to digital instance

M.M. Morărașu, C.H. Roman, Transforming NOTAMs to Digital NOTAMs: An AI-powered approach to enhance aeronautical information management, Integrated Communications, Navigation and Surveillance Conference (ICNS), 2025. [doi.org/10.1109/ICNS65417.2025.10976803](https://doi.org/10.1109/ICNS65417.2025.10976803)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T045 | NOTAMs | **Extract entities for NOTAM scenarios.** Scenario, feature identifiers or clues, location and event parameters. | Fields and structure | Quantitative evaluation | 2–4 |
| T046 | NOTAMs | **Resolve features and generate Digital NOTAMs.** Candidate Digital NOTAMs with feature references and spatial and temporal properties. | Exchange and verification | Quantitative evaluation | 2–5 |

Page 4 reports the evaluation of entity extraction on 90 annotated notices and conversion attempts on 3,068 operational notices. The samples differ. The study does not provide a paired estimate of the effect of extraction errors on conversion.

### S050

`ref134` · NOTAMs and Digital NOTAMs

H. Xiang, M. Yang, M. Li. Study on named entity recognition of NOTAM based on BiLSTM-CRF. Computer Science 51 (11A) (2024) 240300148-6 (in Chinese). [doi.org/10.11896/jsjkx.240300148](https://doi.org/10.11896/jsjkx.240300148)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T047 | NOTAMs | **Identify entities in closure notices.** Spans for runways, time intervals and restrictions. | Fields and structure | Quantitative evaluation | 2, 4–6 |

### S051

`ref146` · NOTAMs and Digital NOTAMs

T. Wei, X. Lai, S. Cui, S. Zhou, S. Tang. Dynamic semantic ontology construction method for NOTAMs driven by text classification. Application Research of Computers 43 (11) (2026) 3273–3279 (in Chinese). [doi.org/10.19734/j.issn.1001-3695.2026.04.0082](https://doi.org/10.19734/j.issn.1001-3695.2026.04.0082)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T048 | NOTAMs | **Select a domain ontology.** Seven semantic classes and corresponding ontology routes. | Recognition and classification | Quantitative evaluation | 1, 6–7 |
| T049 | NOTAMs | **Map fields and semantic relations.** Instances of events, objects, properties and relationships. | Features and relationships | Quantitative evaluation | 4–7 |

### S052

`ref151` · NOTAMs and Digital NOTAMs · NOTAM to digital instance

X. Lai, M. Zhu, C. Liang. Research on modeling and coding mapping methods of airspace class Digital NOTAM. Journal of Civil Aviation 7 (4) (2023) 64–69 (in Chinese).

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T050 | NOTAMs | **Assess event-template coverage.** Counts and proportions of notices eligible for encoding. | Exchange and verification | Quantitative evaluation | 3–5 |
| T051 | NOTAMs | **Encode a temporary airspace event.** XML for a new airspace and its associated event. | Exchange and verification | Worked example | 4–6 |

Both tasks belong to the same family. This source contributes once to the NOTAMs × exchange and verification cell and twice to the task totals.

### S054

`ref123` · Aerodrome mapping and location data

D.P. Dhulipudi, K.S. Rajan. AGNODD: Airport ground navigation object detection dataset. Integrated Communications, Navigation and Surveillance Conference (2026). [doi.org/10.1109/ICNS69853.2026.11570359](https://doi.org/10.1109/ICNS69853.2026.11570359)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T052 | Survey and sensor observations | **Compile an aerodrome marking dataset.** Image tiles and annotations for surface markings. | Fields and structure | Worked example | 4–6 |
| T053 | Survey and sensor observations | **Detect and segment surface markings.** Class-specific bounding boxes and masks. | Recognition and classification | Quantitative evaluation | 6 |

### S055

`ref124` · Aerodrome mapping and location data

T. Gradzki, S. Hotle. Airport layout updater using flight surveillance information. Journal of Air Transportation 34 (1) (2026) 57–67. [doi.org/10.2514/1.D0498](https://doi.org/10.2514/1.D0498)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T054 | Survey and sensor observations | **Update taxiway and apron geometry.** Polygons for new or extended pavement. | Fields and structure | Quantitative evaluation | 6–7 |

### S056

`ref115` · Terrain and obstacle data

M. Lalak, D. Wierzbicki. Automated detection of atypical aviation obstacles from UAV images using a YOLO algorithm. Sensors 22 (2022) 6611. [doi.org/10.3390/s22176611](https://doi.org/10.3390/s22176611)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T055 | Survey and sensor observations | **Detect atypical obstacles.** Bounding boxes and labels for four obstacle types. | Recognition and classification | Quantitative evaluation | 1, 14–16 |
| T056 | Survey and sensor observations | **Estimate obstacle position and height.** Obstacle measurement records. | Fields and structure | Quantitative evaluation | 17–18 |

### S057

`ref162` · Runway surface conditions

H. Cheng, T. Peng, Y. Zhang, J. Lin, W. Zhang, J. Fan, X. Shen, H. Li, S. Wang. Automated evaluation of snow and ice conditions on airport pavement: A study based on image recognition and point cloud reconstruction. Measurement (2025) 116200. [doi.org/10.1016/j.measurement.2024.116200](https://doi.org/10.1016/j.measurement.2024.116200)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T057 | Survey and sensor observations | **Classify pavement conditions.** One surface condition per image. | Recognition and classification | Quantitative evaluation | 10–11 |
| T058 | Survey and sensor observations | **Segment surface contaminants.** Contaminant masks by class. | Recognition and classification | Quantitative evaluation | 11–14 |
| T059 | Survey and sensor observations | **Reconstruct snow and ice thickness.** Continuous thickness estimates and point measurements. | Spatial and temporal state | Quantitative evaluation | 14–19 |
| T060 | Survey and sensor observations | **Compute a surface score and warning level.** RSCS scores and warnings by condition. | Spatial and temporal state | Worked example | 18–20 |

### S058

`ref120` · Cross-product studies · Survey verification and product generation

A.V. Lal, S.V. Satish, Y. Rohilla, S. Mittal, S. Bhuvanamitra. Automating aeronautical information management: A geospatial big data approach in India. Integrated Communications, Navigation and Surveillance Conference (2025). [doi.org/10.1109/ICNS65417.2025.10976941](https://doi.org/10.1109/ICNS65417.2025.10976941)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T061 | Survey and sensor observations, Structured aeronautical data | **Verify survey data and produce mapping products.** Terrain and obstacle data, aerodrome mapping data, electronic charts and master records. | Exchange and verification | Worked example | 1, 4–5 |

### S059

`ref118` · Terrain and obstacle data

Z. Bagdi, G. Bakó, Z. Molnár. Combined use of aerial remote sensing and terrestrial survey in ICAO eTOD’s electronic terrain- and obstacle data collection. Periodica Polytechnica Transportation Engineering 51 (2023) 252–256. [doi.org/10.3311/PPtr.20851](https://doi.org/10.3311/PPtr.20851)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T062 | Survey and sensor observations | **Compile an eTOD obstacle inventory.** Terrain and obstacle features and database updates. | Fields and structure | Worked example | 1, 3–4 |

### S060

`ref163` · Runway surface conditions

C. Goossaert, M. Kane, J.-D. Brassard, M. Broutin, L. Capobianco, A. El Basraoui. Explainable friction-based modeling of winter runway contaminants for GRF-compliant decision support. Transportation Engineering 24 (2026) 100439. [doi.org/10.1016/j.treng.2026.100439](https://doi.org/10.1016/j.treng.2026.100439)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T063 | Survey and sensor observations | **Identify runway contaminants.** Longitudinal friction response model and contaminant classes. | Recognition and classification | Quantitative evaluation | 1, 6–9 |

### S061

`ref164` · Runway surface conditions

D. Sama, D.A. Gnabahou, F. Ouattara, M. Zidouemba, O. Diassibo, S.A. Sandwidi. Global Reporting Format (GRF) application automation for runway surface conditions in West Africa. Advances in Aerospace Science and Technology 7 (2022) 135–145. [doi.org/10.4236/aast.2022.73009](https://doi.org/10.4236/aast.2022.73009)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T064 | Survey and sensor observations | **Derive runway conditions from water depth.** Runway condition codes and reports. | Spatial and temporal state | Quantitative evaluation | 6–9 |

### S064

`ref117` · Terrain and obstacle data

G. Bakó, Z. Szilágyi, Z. Bagdi, Z. Molnár, E. Góber, A. Molnár. The GSD dependency of the eTOD photogrammetric survey. CEAS Aeronautical Journal 11 (2020) 137–143. [doi.org/10.1007/s13272-019-00407-z](https://doi.org/10.1007/s13272-019-00407-z)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T065 | Survey and sensor observations | **Assess obstacle detection at different spacings.** Detection rate by sampling resolution. | Recognition and classification | Quantitative evaluation | 4–5 |

### S070

`ref104` · Charts and flight procedures · Checking or correction

N.A.S. Rashifaldo, T.A.M. Sinaga, G.T. Putra. Review of waypoint database management in the Cartography Unit of the Aeronautical Information Services. Jurnal Teknologi Kedirgantaraan 10 (2) (2025) 162–166. [doi.org/10.35894/jtk.v10i2.291](https://doi.org/10.35894/jtk.v10i2.291)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T066 | Aeronautical charts | **Check duplicate waypoint names and coordinates.** Conflicting waypoint coordinates and source chart identifiers. | Exchange and verification | Worked example | 1, 3–4 |

### S071

`ref106` · Charts and flight procedures

M.E. Pakdil, R.N. Celik, Ö. Kaya, Y.C. Konak, C. Guney. Smart aeronautical chart management system design. ISPRS Annals of the Photogrammetry, Remote Sensing and Spatial Information Sciences II-2/W2 (2015) 83–87. [doi.org/10.5194/isprsannals-II-2-W2-83-2015](https://doi.org/10.5194/isprsannals-II-2-W2-83-2015)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T067 | Structured aeronautical data | **Produce and distribute terminal charts.** Electronic procedure charts and mobile versions. | Application and display | Worked example | 2–4 |

### S072

`ref035` · Charts and flight procedures

J. Feng. Research on key technology of identifying and structuring feature elements of traditional terminal area aeronautical charts. Master’s thesis, Civil Aviation Flight University of China, 2025 (in Chinese).

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T068 | Aeronautical charts | **Detect chart symbols.** Symbol classes and bounding boxes. | Recognition and classification | Quantitative evaluation | 54, 57, 88 |
| T069 | Aeronautical charts | **Read chart text.** Aerodrome and runway text strings. | Fields and structure | Quantitative evaluation | 60–70 |
| T070 | Aeronautical charts | **Match symbols to labels.** Links between facility symbols and text. | Features and relationships | Worked example | 70–72, 84–85 |
| T071 | Aeronautical charts | **Model chart elements and procedures.** Chart ontology with attributes and relationships. | Features and relationships | Quantitative evaluation | 33–45 |

### S073

`ref105` · Charts and flight procedures

X. Lai, J. Feng, H. Zhang, Y. Li. Research on the construction of domain ontology PANS-Onto for flight procedure. Information Research (1) (2025) 1–9 (in Chinese). [doi.org/10.3969/j.issn.1005-8095.2025.01.001](https://doi.org/10.3969/j.issn.1005-8095.2025.01.001)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T072 | Aeronautical charts | **Relate procedure concepts and attributes.** PANS-Onto and instances of procedure concepts. | Features and relationships | Quantitative evaluation | 3–8 |

### S083

`ref085` · AIP documents and data

X. Lai, H. Zhang, K. Tang, Y. Liang. A corpus construction method for entity recognition in the field of aeronautical information. Technology Intelligence Engineering 11 (4) (2025) 15–25 (in Chinese). [doi.org/10.3772/j.issn.2095-915x.2025.04.002](https://doi.org/10.3772/j.issn.2095-915x.2025.04.002)

| ID | Input | Task and reported output | Output family | Evaluation | Pages |
| --- | --- | --- | --- | --- | --- |
| T073 | AIP documents | **Prepare a corpus and annotate entities.** Bilingual sentence pairs and reference entities. | Fields and structure | Quantitative evaluation | 4–8 |
| T074 | AIP documents | **Identify named entities.** Text spans with entity types. | Recognition and classification | Quantitative evaluation | 8–10 |

## Related operational studies

### S005

`ref093`

H. Rahmasari, D. Wagini, M.F. Muzaki. Review of Aeronautical Information Publication Data Validation Methods at the Aeronautical Information Center. Jurnal Teknologi Kedirgantaraan 11 (2) (2026) 168–176. [doi.org/10.35894/jtk.v11i2.337](https://doi.org/10.35894/jtk.v11i2.337)

- **U001** · Compare responsibilities for checking input data and reviewing the finished publication. Quantitative evaluation · Exchange and verification · pp. 1, 3–5

### S006

`ref094`

I.W.D.M. Putra, D. Wagini, N.A. Permatasari. Study of work procedures in the AIRAC system at the Aeronautical Information Center. Jurnal Teknologi Kedirgantaraan 11 (2) (2026) 157–162. [doi.org/10.35894/jtk.v11i2.321](https://doi.org/10.35894/jtk.v11i2.321)

- **U002** · Estimate staffing workload per update cycle. Quantitative evaluation · Application and display · pp. 1, 3–4

### S012

`ref169`

C. Srinath, S.A. Zope. AI-driven transformation of AIXM XML to flattened data using ChatGPT-4.0 and Databricks. International Journal of Engineering Research & Technology 13 (10) (2024) IJERTV13IS100003. [doi.org/10.5281/zenodo.18137002](https://doi.org/10.5281/zenodo.18137002)

- **U003** · Flatten hierarchical records into tables for analysis. Quantitative evaluation · Fields and structure · pp. 1, 9–11

### S013

`ref159`

C. Grothe. An Aeronautical Publish/Subscribe System Employing Imperfect Spatiotemporal Filters. Doctoral dissertation, Technische Universität Darmstadt, Darmstadt, 2010. [doi.org/10.26083/tuprints-00002270](https://doi.org/10.26083/tuprints-00002270)

- **U004** · Combine spatial and temporal filters and control distribution costs. Quantitative evaluation · Application and display · pp. 5–7, 247–248, 252–256

### S014

`ref171`

S. Egami, X. Lu, T. Koga, Y. Sumiya. An ontology-based approach for semantic interoperability in air traffic information management. Transactions of the Japanese Society for Artificial Intelligence 36 (1) (2021) WI2-F_1–WI2-F_12 (in Japanese). [doi.org/10.1527/tjsai.36-1_WI2-F](https://doi.org/10.1527/tjsai.36-1_WI2-F)

- **U005** · Identify spatial and temporal interactions among flights, controlled airspace and weather messages. Worked example · Features and relationships · pp. 4, 7–10

### S017

`ref170`

V.I. Kaar. Mapping AIXM Schema and Instance Data to RDF(S). Master’s thesis, Johannes Kepler University Linz, Linz, 2021.

- **U006** · Convert schemas and instances into Semantic Web data. Worked example · Exchange and verification · pp. 29–31, 45–47, 64

### S019

`ref158`

B. Neumayr, C.G. Schuetz, E. Gringinger, C. Fabianek, A. Vennesland, M. Schrefl, S. Wilson. Providing packages of relevant ATM information: An ontology-based approach. Journal of Air Transport Management 90 (2021) 101937. [doi.org/10.1016/j.jairtraman.2020.101937](https://doi.org/10.1016/j.jairtraman.2020.101937)

- **U008** · Assemble briefing information by task, location and time. Worked example · Application and display · pp. 4–9

### S020

`ref037`

X. Wang, Y. Tian, S. Fu, C.M. Musila. Research on semantic verification method of AIXM data based on SBVR. In: Q. Liang et al. (Eds.), Proceedings of the 4th International Conference on Artificial Intelligence in China, Lecture Notes in Electrical Engineering 871, Springer, Singapore, 2023, pp. 260–271. [doi.org/10.1007/978-981-99-1256-8_31](https://doi.org/10.1007/978-981-99-1256-8_31)

- **U009** · Convert business constraints written in natural language into executable checks. Worked example · Exchange and verification · pp. 7–11

### S021

`ref107`

W. Siabato, J. Moya-Honduvilla, M.Á. Bernabé-Poveda. Supporting aeronautical information management (AIM) through geographic information technologies and spatial data infrastructures (SDI). International Journal of Applied Geospatial Research 7 (3) (2016) 1–37. [doi.org/10.4018/IJAGR.2016070101](https://doi.org/10.4018/IJAGR.2016070101)

- **U010** · Survey airborne chart and display requirements. Quantitative evaluation · Application and display · pp. 12–14
- **U011** · Develop a service for publishing geographical data across platforms. Worked example · Application and display · pp. 20–22, 29–31

### S024

`ref160`

L. Bigagli, M. Rieke. The new OGC Publish/Subscribe Standard – applications in the Sensor Web and the aviation domain. Open Geospatial Data, Software and Standards 2 (2017) 18. [doi.org/10.1186/s40965-017-0030-7](https://doi.org/10.1186/s40965-017-0030-7)

- **U012** · Distribute aeronautical data updates to matching subscribers. Worked example · Application and display · pp. 6–9

### S025

`ref112`

X. Lai, J. Zeng. Study on mapping transformation from geometric aviation data to relational database. Computer Science 47 (11A) (2020) 570–572 (in Chinese). [doi.org/10.11896/jsjkx.200400040](https://doi.org/10.11896/jsjkx.200400040)

- **U013** · Store aeronautical geometries and relationships in a spatial database. Worked example · Exchange and verification · pp. 2–3

### S033

`ref154`

F. Burgstaller, D. Steiner, M. Schrefl, E. Gringinger, S. Wilson, S. van der Stricht. AIRM-based, fine-grained semantic filtering of notices to airmen. In: 2015 Integrated Communications, Navigation and Surveillance Conference (ICNS). 2015, pp. D3-1–D3-13. [doi.org/10.1109/ICNSURV.2015.7121222](https://doi.org/10.1109/ICNSURV.2015.7121222)

- **U015** · Filter and organise briefings by time, location, aircraft type and user rules. Worked example · Application and display · pp. 1–3, 9–11

### S045

`ref156`

D. Steiner, I. Kovacic, F. Burgstaller, M. Schrefl, T. Friesacher, E. Gringinger. Semantic enrichment of DNOTAMs to reduce information overload in pilot briefings. In: 2016 Integrated Communications Navigation and Surveillance (ICNS). 2016, pp. 6B2-1–6B2-13. [doi.org/10.1109/ICNSURV.2016.7486359](https://doi.org/10.1109/ICNSURV.2016.7486359)

- **U016** · Organise briefings by event, flight segment and importance. Worked example · Application and display · pp. 6–11

### S046

`ref157`

C.G. Schuetz, B. Neumayr, M. Schrefl, E. Gringinger, S. Wilson. Semantics-based summarisation of ATM information: Managing information overload in pilot briefings using semantic data containers. The Aeronautical Journal 123 (1268) (2019) 1639–1665. [doi.org/10.1017/aer.2019.74](https://doi.org/10.1017/aer.2019.74)

- **U017** · Group, summarise and inspect information at successive levels of detail. Worked example · Application and display · pp. 4–8, 16–19, 22–24

### S048

`ref155`

F. Burgstaller, D. Steiner, B. Neumayr, M. Schrefl, E. Gringinger. Using a model-driven, knowledge-based approach to cope with complexity in filtering of notices to airmen. In: Proceedings of the Australasian Computer Science Week Multiconference. ACM, 2016. [doi.org/10.1145/2843043.2843044](https://doi.org/10.1145/2843043.2843044)

- **U018** · Organise rules into a reusable workflow for filtering notices. Worked example · Application and display · pp. 5–9

### S049

`ref161`

M. Dieter, E. Sprenger, O. Pasnicu, J. Staudt, N. Ellenrieder. Virtual flight deck crew assistance utilizing artificial intelligence methods to interpret NOTAMs: A user acceptance study. CEAS Aeronautical Journal 15 (2024) 1137–1144. [doi.org/10.1007/s13272-024-00767-1](https://doi.org/10.1007/s13272-024-00767-1)

- **U019** · Identify user needs and conditions for accepting cockpit support tools. Qualitative evaluation · Application and display · pp. 1, 3–7

### S053

`ref125`

X. Lai, C. Liang, J. Feng, H. Zhang. A helicopter path planning method based on AIXM dataset. Journal of Cases on Information Technology 26 (1) (2024) 1–17. [doi.org/10.4018/JCIT.333469](https://doi.org/10.4018/JCIT.333469)

- **U020** · Compute obstacle avoidance routes from existing features. Quantitative evaluation · Application and display · pp. 12–14

### S063

`ref166`

D. Nam, J. Lee, S. Lee. The framework of aeronautical information system for volcanic ash hazard management. The Journal of the Korea Institute of Intelligent Transport Systems 16 (1) (2017) 166–175. [doi.org/10.12815/kits.2017.16.1.166](https://doi.org/10.12815/kits.2017.16.1.166)

- **U022** · Identify routes and flights affected by volcanic ash. Worked example · Application and display · pp. 5, 7–9

### S066

`ref126`

X. Lai, C. Liang, H. Zhang, J. Feng. Helicopter path planning based on AIXM dataset and improved A* algorithm. Science Technology and Engineering 24 (14) (2024) 6099–6107 (in Chinese). [doi.org/10.12404/j.issn.1671-1815.2305332](https://doi.org/10.12404/j.issn.1671-1815.2305332)

- **U024** · Select obstacles and plan helicopter routes. Quantitative evaluation · Application and display · pp. 3–4, 6–8

### S067

`ref121`

X. Lai, C. Liang, M. Zhu. Research on data query and application of obstacle dataset based on spatio-temporal data model. Advances in Aeronautical Science and Engineering 14 (1) (2023) 165–174 (in Chinese). [doi.org/10.16615/j.cnki.1674-8190.2023.01.20](https://doi.org/10.16615/j.cnki.1674-8190.2023.01.20)

- **U025** · Query obstacles by time, location and protected area. Quantitative evaluation · Application and display · pp. 6–8

### S068

`ref109`

J. Ma, Y. Liu, H.-Y. Zhang, R.-S. Yang, D. Delahaye. Automatic detection of specific arrival procedures using clustering and knowledge-based filtering. Aerospace 13 (2026) 351. [doi.org/10.3390/aerospace13040351](https://doi.org/10.3390/aerospace13040351)

- **U026** · Identify three types of arrival manoeuvre in observed flights. Quantitative evaluation · Recognition and classification · pp. 11–15

### S069

`ref097`

A. Sarbach, T. Weber, K. Henggeler, L. Lutnyk, M. Raubal. Evaluating and comparing airspace structure visualisation and perception on digital aeronautical charts. AGILE: GIScience Series 4 (2023), article 12. [doi.org/10.5194/agile-giss-4-12-2023](https://doi.org/10.5194/agile-giss-4-12-2023)

- **U027** · Assess the legibility of airspace boundaries, altitude information and base maps. Quantitative evaluation · Application and display · pp. 1, 4–9

### S074

`ref200`

Z. Rezo, T. Mihetec, S. Steiner, A. Tikvica. A paradox in aeronautical data processing: A case study review. Case Studies on Transport Policy 10 (2) (2022) 1366–1374. [doi.org/10.1016/j.cstp.2022.04.020](https://doi.org/10.1016/j.cstp.2022.04.020)

- **U028** · Examine timing errors at different update intervals in a prototype for measuring dynamic traffic complexity. Quantitative evaluation · Exchange and verification · pp. 4–7

### S076

`ref203`

Z. Zhang, B. Han. An improvement for spatial-temporal queries of ATMGRAPH. International Journal of Advanced Computer Science and Applications 14 (9) (2023) 162–168. [doi.org/10.14569/IJACSA.2023.0140917](https://doi.org/10.14569/IJACSA.2023.0140917)

- **U030** · Accelerate spatial and temporal queries in ATMGRAPH. Quantitative evaluation · Application and display · pp. 1, 5–6

### S077

`ref204`

M. Schrefl, B. Neumayr, S. Gruber, M. Hartmann, I. Tukarić, T. Radišić. Creating an ATC knowledge graph in support of the artificial situational awareness system. Transportation Research Procedia 64 (2022) 328–336. [doi.org/10.1016/j.trpro.2022.09.037](https://doi.org/10.1016/j.trpro.2022.09.037)

- **U031** · Construct an air traffic control knowledge graph to support human situational awareness. Quantitative evaluation · Features and relationships · pp. 1, 4–8

### S078

`ref167`

A. Batra, S. Rajkumar, D. Nielsen, S.S.B. Clarke, K.M. Kalyanam, K. Tejasen, M. Ohsfeldt, M. Copp. Document classification techniques for aviation letters of agreement. In: AIAA AVIATION Forum and Exposition, 2024, AIAA 2024-4358. [doi.org/10.2514/6.2024-4358](https://doi.org/10.2514/6.2024-4358)

- **U032** · Determine whether an agreement belongs to a civil category. Quantitative evaluation · Recognition and classification · pp. 2–4, 9–10

### S080

`ref168`

S.S.B. Clarke, Z. Zhu, O. He, J.A. Almache, K. Kalyanam, R. Pai. Natural language understanding and extraction of flight constraints recorded in letters of agreement. In: AIAA AVIATION 2022 Forum, 2022. [NASA NTRS 20220007192](https://ntrs.nasa.gov/citations/20220007192)

- **U034** · Identify aeronautical entities in procedural text. Quantitative evaluation · Recognition and classification · pp. 1, 7–12
- **U035** · Combine entity parameters into flight constraints. Worked example · Features and relationships · pp. 12–15

### S081

`ref202`

R.M. Keller, S. Ranjan, M.Y. Wei, M.M. Eshow. Semantic representation and scale-up of integrated air traffic management data. In: Proceedings of the International Workshop on Semantic Big Data (SBD ’16), ACM, 2016, pp. 1–6. [doi.org/10.1145/2928294.2928296](https://doi.org/10.1145/2928294.2928296)

- **U036** · Integrate operational records and assess query scalability. Quantitative evaluation · Application and display · pp. 1, 3–4

### S165

`ref098`

M. Yeh, J.M. Jaworski, C. Swider, S. Chase. Examining Minimum Information Requirements for Electronic Aeronautical Charts. Federal Aviation Administration, DOT/FAA/AM-21/15, 2021.

- **U131** · Identify minimum information requirements for configurable charts. Quantitative evaluation · pp. 8, 21, 24

## Transferable technical studies

### S062

`ref114`

L. Cheng, R. Hao, Z. Cheng, T. Li, T. Wang, W. Lu, Y. Ding, H. Hu. Modeling the global relationship via the point cloud transformer for the terrain filtering of airborne LiDAR data. Remote Sensing 15 (2023) 5434. [doi.org/10.3390/rs15235434](https://doi.org/10.3390/rs15235434)

- **U021** · Separate ground points from non-ground points. Quantitative evaluation · Recognition and classification · pp. 1, 8–10

### S065

`ref119`

S. Glinka, J. Bajer, D. Wierzbicki, K. Karwowska, M. Kędzierski. The use of deep learning methods for object height estimation in high resolution satellite images. Sensors 23 (2023) 8162. [doi.org/10.3390/s23198162](https://doi.org/10.3390/s23198162)

- **U023** · Estimate the heights of ground features. Quantitative evaluation · Fields and structure · pp. 1, 15–18

### S084

`ref099`

M.D.E.K. Gunathilaka, A.N.D. Perera, P.L. Weerasingha. Application of neural network for automatic symbol recognition in production of electronic navigation charts from paper charts. The Journal of Navigation 77 (1) (2024) 116–123. [doi.org/10.1017/S0373463324000201](https://doi.org/10.1017/S0373463324000201)

- **U038** · Detect and classify symbols. Quantitative evaluation · pp. 1, 4–7

### S085

`ref100`

J. Weinman, Z. Chen, B. Gafford, N. Gifford, A. Lamsal, L. Niehus-Staab. Deep neural networks for text detection and recognition in historical maps. International Conference on Document Analysis and Recognition (2019) 902–909. [doi.org/10.1109/ICDAR.2019.00149](https://doi.org/10.1109/ICDAR.2019.00149)

- **U039** · Detect map text. Quantitative evaluation · pp. 1, 3, 6–7
- **U040** · Transcribe map text. Quantitative evaluation · pp. 1, 4, 7

### S086

`ref054`

J. Pyo, Y. Jiao, D. Jung, Z. Li, L. Jang, S. Kirsanova, J. Kim, Y. Lin, Q. Liu, J. Xie, H. Askari, N. Xu, M. Chen, Y.-Y. Chiang. FRIEDA: Benchmarking multi-step cartographic reasoning in vision-language models. International Conference on Learning Representations (2026). arXiv:2512.08016v2. [doi.org/10.48550/arXiv.2512.08016](https://doi.org/10.48550/arXiv.2512.08016)

- **U041** · Evaluate spatial question answering across maps. Quantitative evaluation · pp. 5, 7–9

### S087

`ref055`

S. Liu, Z. Zeng, T. Ren, F. Li, H. Zhang, J. Yang, Q. Jiang, C. Li, J. Yang, H. Su, J. Zhu, L. Zhang. Grounding DINO: Marrying DINO with grounded pre-training for open-set object detection. Computer Vision – ECCV 2024 (2024) 38–55. [doi.org/10.1007/978-3-031-72970-6_3](https://doi.org/10.1007/978-3-031-72970-6_3)

- **U042** · Localise objects using an open vocabulary. Quantitative evaluation · pp. 5, 8–12

### S088

`ref101`

M. Namgung, Y.-Y. Chiang. Incorporating spatial context for post-OCR in map images. 5th ACM SIGSPATIAL International Workshop on AI for Geographic Knowledge Discovery (2022). [doi.org/10.1145/3557918.3565864](https://doi.org/10.1145/3557918.3565864)

- **U043** · Correct map text. Quantitative evaluation · pp. 2–4

### S089

`ref030`

Y. Lin, R. Olson, J. Wu, Y.-Y. Chiang, J. Weinman, LIGHT: Multi-modal text linking on historical maps, in: Document Analysis and Recognition – ICDAR 2025, Lecture Notes in Computer Science, vol. 16024, Springer, Cham, 2026, pp. 60–77. [doi.org/10.1007/978-3-032-04617-8_4](https://doi.org/10.1007/978-3-032-04617-8_4)

- **U044** · Link fragments of multiword place names. Quantitative evaluation · pp. 9–12

### S090

`ref113`

X. Wu, L. Jiang, P.-S. Wang, Z. Liu, X. Liu, Y. Qiao, W. Ouyang, T. He, H. Zhao. Point Transformer V3: Simpler faster stronger. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (2024) 4840–4851. [doi.org/10.1109/CVPR52733.2024.00463](https://doi.org/10.1109/CVPR52733.2024.00463)

- **U045** · Segment point clouds into semantic classes. Quantitative evaluation · pp. 1, 3, 6–8

### S091

`ref056`

N. Ravi, V. Gabeur, Y.-T. Hu, R. Hu, C. Ryali, T. Ma, H. Khedr, R. Rädle, C. Rolland, L. Gustafson, E. Mintun, J. Pan, K.V. Alwala, N. Carion, C.-Y. Wu, R. Girshick, P. Dollár, C. Feichtenhofer. SAM 2: Segment anything in images and videos. International Conference on Learning Representations (2025).

- **U046** · Segment pixels using prompts. Quantitative evaluation · pp. 1, 9–10

### S092

`ref103`

J. Kim, Z. Li, Y. Lin, M. Namgung, L. Jang, Y.-Y. Chiang. The mapKurator system: A complete pipeline for extracting and linking text from historical maps. ACM SIGSPATIAL (2023), article 35. [doi.org/10.1145/3589132.3625579](https://doi.org/10.1145/3589132.3625579)

- **U047** · Detect and transcribe text and produce digital map fragments. Worked example · pp. 1–3
- **U048** · Link map labels to external geographic features. Worked example · pp. 2–3

### S093

`ref062`

P. Li, T. Sun, Q. Tang, H. Yan, Y. Wu, X. Huang, X. Qiu. CodeIE: Large code generation models are better few-shot information extractors. Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics, vol. 1 (2023) 15339–15353. [doi.org/10.18653/v1/2023.acl-long.855](https://doi.org/10.18653/v1/2023.acl-long.855)

- **U049** · Recognise entities from a few examples. Quantitative evaluation · pp. 1, 3–5
- **U050** · Extract relationships from a few examples. Quantitative evaluation · pp. 3–5

### S094

`ref137`

Y. Yao, D. Ye, P. Li, X. Han, Y. Lin, Z. Liu, Z. Liu, L. Huang, J. Zhou, M. Sun. DocRED: A large-scale document-level relation extraction dataset. Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics (2019) 764–777. [doi.org/10.18653/v1/P19-1074](https://doi.org/10.18653/v1/P19-1074)

- **U051** · Annotate entity relations at document level and construct a benchmark. Quantitative evaluation · pp. 3–5, 7

### S095

`ref138`

W. Zhou, K. Huang, T. Ma, J. Huang. Document-level relation extraction with adaptive thresholding and localized context pooling. Proceedings of the AAAI Conference on Artificial Intelligence 35 (16) (2021) 14612–14620. [doi.org/10.1609/aaai.v35i16.17717](https://doi.org/10.1609/aaai.v35i16.17717)

- **U052** · Extract multiple relation labels at document level. Quantitative evaluation · pp. 3–5

### S096

`ref194`

H.V. Nguyen, F. Gelli, S. Poria. DOZEN: Cross-domain zero shot named entity recognition with knowledge graph. Proceedings of the 44th International ACM SIGIR Conference on Research and Development in Information Retrieval (2021) 1642–1646. [doi.org/10.1145/3404835.3463113](https://doi.org/10.1145/3404835.3463113)

- **U053** · Perform zero-shot entity recognition across domains. Quantitative evaluation · pp. 2–4

### S097

`ref058`

U. Zaratiana, G. Pasternak, O. Boyd, G. Hurn-Maloney, A. Lewis. GLiNER2: Schema-driven multi-task learning for structured information extraction. Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing: System Demonstrations (2025) 130–140. [doi.org/10.18653/v1/2025.emnlp-demos.10](https://doi.org/10.18653/v1/2025.emnlp-demos.10)

- **U054** · Perform zero-shot entity recognition. Quantitative evaluation · pp. 2–4
- **U055** · Perform zero-shot text classification. Quantitative evaluation · pp. 3–4
- **U056** · Extract hierarchical fields. Worked example · pp. 5–6

### S098

`ref057`

U. Zaratiana, N. Tomeh, P. Holat, T. Charnois. GLiNER: Generalist model for named entity recognition using bidirectional transformer. Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, vol. 1 (2024) 5364–5376. [doi.org/10.18653/v1/2024.naacl-long.300](https://doi.org/10.18653/v1/2024.naacl-long.300)

- **U057** · Recognise entities with an open set of types. Quantitative evaluation · pp. 2, 4–6

### S099

`ref059`

O. Sainz, I. García-Ferrero, R. Agerri, O. Lopez de Lacalle, G. Rigau, E. Agirre. GoLLIE: Annotation guidelines improve zero-shot information-extraction. International Conference on Learning Representations (2024).

- **U058** · Apply annotation guidelines to zero-shot information extraction. Quantitative evaluation · pp. 3–5, 7–8

### S100

`ref061`

X. Wang, W. Zhou, C. Zu, H. Xia, T. Chen, Y. Zhang, R. Zheng, J. Ye, Q. Zhang, T. Gui, J. Kang, J. Yang, S. Li, C. Du. InstructUIE: Multi-task instruction tuning for unified information extraction. arXiv:2304.08085v1 (2023). [doi.org/10.48550/arXiv.2304.08085](https://doi.org/10.48550/arXiv.2304.08085)

- **U059** · Extract entities using a common instruction format. Quantitative evaluation · pp. 2–5
- **U060** · Extract relationships and event arguments. Quantitative evaluation · pp. 4–5

### S101

`ref063`

Z. Li, Y. Zeng, Y. Zuo, W. Ren, W. Liu, M. Su, Y. Guo, Y. Liu, X. Li, Z. Hu, L. Bai, W. Li, Y. Liu, P. Yang, X. Jin, J. Guo, X. Cheng. KnowCoder: Coding structured knowledge into LLMs for universal information extraction. Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics, vol. 1 (2024) 8758–8779. [doi.org/10.18653/v1/2024.acl-long.475](https://doi.org/10.18653/v1/2024.acl-long.475)

- **U061** · Unify information extraction through schemas. Quantitative evaluation · pp. 3–4, 6–7

### S102

`ref195`

B.Y. Lin, W. Lu. Neural adaptation layers for cross-domain named entity recognition. Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing (2018) 2012–2022. [doi.org/10.18653/v1/D18-1226](https://doi.org/10.18653/v1/D18-1226)

- **U062** · Adapt entity recognition from news to social media. Quantitative evaluation · pp. 2, 5–7

### S103

`ref139`

L. Menotti, S. Marchesin, G. Silvello. Ontology-driven structural regularization for document-level relation extraction. Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing (2026) 756–773. [doi.org/10.18653/2026.emnlp-main.35](https://doi.org/10.18653/2026.emnlp-main.35)

- **U063** · Check the structural consistency of relation triples. Quantitative evaluation · pp. 5, 7–8

### S104

`ref193`

T. Liu, J.-G. Yao, C.-Y. Lin. Towards improving neural named entity recognition with gazetteers. Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics (2019) 5301–5307. [doi.org/10.18653/v1/P19-1524](https://doi.org/10.18653/v1/P19-1524)

- **U064** · Identify entity spans with gazetteer support. Quantitative evaluation · pp. 3–5

### S105

`ref060`

Y. Lu, Q. Liu, D. Dai, X. Xiao, H. Lin, X. Han, L. Sun, H. Wu. Unified structure generation for universal information extraction. Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics, vol. 1 (2022) 5755–5772. [doi.org/10.18653/v1/2022.acl-long.395](https://doi.org/10.18653/v1/2022.acl-long.395)

- **U065** · Generate multiple forms of structured information in a common extraction model. Quantitative evaluation · pp. 1, 3–4, 7

### S106

`ref046`

H. Wei, Y. Sun, Y. Li. DeepSeek-OCR: Contexts optical compression. arXiv:2510.18234v1 (2025). [doi.org/10.48550/arXiv.2510.18234](https://doi.org/10.48550/arXiv.2510.18234)

- **U066** · Recover text after visual compression. Quantitative evaluation · pp. 1, 10–12

### S107

`ref039`

M. Li, Y. Xu, L. Cui, S. Huang, F. Wei, Z. Li, M. Zhou. DocBank: A benchmark dataset for document layout analysis. Proceedings of the 28th International Conference on Computational Linguistics (2020) 949–960. [doi.org/10.18653/v1/2020.coling-main.82](https://doi.org/10.18653/v1/2020.coling-main.82)

- **U067** · Classify document layout at word level. Quantitative evaluation · pp. 1, 4–7

### S108

`ref040`

B. Pfitzmann, C. Auer, M. Dolfi, A.S. Nassar, P. Staar. DocLayNet: A large human-annotated dataset for document-layout segmentation. Proceedings of the 28th ACM SIGKDD Conference on Knowledge Discovery and Data Mining (2022). [doi.org/10.1145/3534678.3539043](https://doi.org/10.1145/3534678.3539043)

- **U068** · Detect layout regions and evaluate performance across sources. Quantitative evaluation · pp. 1, 4, 6–8

### S109

`ref042`

Z. Zhao, H. Kang, G. Liang, B. Wang, C. He. DocLayout-YOLO: Axis-attentive document layout detector with mesh-guided synthetic pretraining. arXiv:2610.28171v1 (2026). [doi.org/10.48550/arXiv.2610.28171](https://doi.org/10.48550/arXiv.2610.28171)

- **U069** · Detect layout regions. Quantitative evaluation · pp. 1, 6–9

### S110

`ref041`

Z. Zhao, H. Kang, B. Wang, C. He. DocLayout-YOLO: Enhancing document layout analysis through diverse synthetic data and global-to-local adaptive perception. arXiv:2410.12628v1 (2024). [doi.org/10.48550/arXiv.2410.12628](https://doi.org/10.48550/arXiv.2410.12628)

- **U070** · Detect layout and classify regions at multiple scales. Quantitative evaluation · pp. 1, 7–9

### S111

`ref074`

C. Auer et al. Docling Technical Report. IBM Research (2024). arXiv:2408.09869. [doi.org/10.48550/arXiv.2408.09869](https://doi.org/10.48550/arXiv.2408.09869)

- **U071** · Convert the structure of an entire PDF. Quantitative evaluation · pp. 2–5

### S112

`ref077`

D. Wang, N. Raman, M. Sibue, Z. Ma, P. Babkin, S. Kaur, Y. Pei, A. Nourbakhsh, X. Liu. DocLLM: A layout-aware generative language model for multimodal document understanding. Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics, vol. 1 (2024) 8529–8548. [doi.org/10.18653/v1/2024.acl-long.463](https://doi.org/10.18653/v1/2024.acl-long.463)

- **U072** · Use two-dimensional layout for field extraction and document question answering. Quantitative evaluation · pp. 5–8, 16

### S113

`ref045`

H. Wei, C. Liu, J. Chen, J. Wang, L. Kong, Y. Xu, Z. Ge, L. Zhao, J. Sun, Y. Peng, C. Han, X. Zhang. General OCR theory: Towards OCR-2.0 via a unified end-to-end model. arXiv:2409.01704v1 (2024). [doi.org/10.48550/arXiv.2409.01704](https://doi.org/10.48550/arXiv.2409.01704)

- **U073** · Recognise diverse types of content optically. Quantitative evaluation · pp. 1, 9–10

### S114

`ref081`

B. Smock, R. Pesala, R. Abraham. GriTS: Grid table similarity metric for table structure recognition. Document Analysis and Recognition – ICDAR 2023 (2023) 535–549. [doi.org/10.1007/978-3-031-41734-4_33](https://doi.org/10.1007/978-3-031-41734-4_33)

- **U074** · Evaluate table structure. Quantitative evaluation · pp. 1, 3, 9–10

### S115

`ref050`

Z. Li, Z. Ma, J. Chen, J. Zhang, Z. Su, Y. Zhang, Z. Yu, R. Liu, X. Lv, B. Li, J. Gao, Z. Zhang, C. Yuan, B. Li, W. Hu. How far is document parsing from solved? PureDocBench: A source-traceable benchmark across clean, degraded, and real-world settings. arXiv:2605.07492v2 (2026). [doi.org/10.48550/arXiv.2605.07492](https://doi.org/10.48550/arXiv.2605.07492)

- **U075** · Use paired comparisons to assess document parsing with degraded inputs. Quantitative evaluation · pp. 1, 4–7

### S116

`ref079`

X. Zhong, E. ShafieiBavani, A. Jimeno Yepes. Image-based table recognition: Data, model, and evaluation. European Conference on Computer Vision (2020) 564–580. [doi.org/10.1007/978-3-030-58589-1_34](https://doi.org/10.1007/978-3-030-58589-1_34)

- **U076** · Generate HTML tables and cell contents from table images. Quantitative evaluation · pp. 1–2, 5–6

### S117

`ref076`

Y. Huang, T. Lv, L. Cui, Y. Lu, F. Wei. LayoutLMv3: Pre-training for Document AI with unified text and image masking. Proceedings of the 30th ACM International Conference on Multimedia (2022) 4083–4091. [doi.org/10.1145/3503161.3548112](https://doi.org/10.1145/3503161.3548112)

- **U077** · Label document fields and answer questions. Quantitative evaluation · pp. 1, 4–5
- **U078** · Detect page components. Quantitative evaluation · pp. 5–7

### S118

`ref075`

J. Niu et al. MinerU2.5: A decoupled vision-language model for efficient high-resolution document parsing. Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics, Industry Track (2026) 13–42. [doi.org/10.18653/v1/2026.acl-industry.3](https://doi.org/10.18653/v1/2026.acl-industry.3)

- **U079** · Locate layout regions before recognising their contents. Quantitative evaluation · pp. 1, 5–7

### S119

`ref044`

G. Kim, T. Hong, M. Yim, J. Nam, J. Park, J. Yim, W. Hwang, S. Yun, D. Han, S. Park. OCR-free document understanding transformer. Computer Vision – ECCV 2022 (2022) 498–517. [doi.org/10.1007/978-3-031-19815-1_29](https://doi.org/10.1007/978-3-031-19815-1_29)

- **U080** · Extract document fields without external optical character recognition. Quantitative evaluation · pp. 1, 3–4, 9–10

### S120

`ref049`

L. Ouyang, Y. Qu, H. Zhou, J. Zhu, R. Zhang, Q. Lin, B. Wang, Z. Zhao, M. Jiang, X. Zhao, J. Shi, F. Wu, P. Chu, M. Liu, Z. Li, C. Xu, B. Zhang, B. Shi, Z. Tu, C. He. OmniDocBench: Benchmarking diverse PDF document parsing with comprehensive annotations. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (2025) 24838–24848. [doi.org/10.1109/CVPR52734.2025.02313](https://doi.org/10.1109/CVPR52734.2025.02313)

- **U081** · Parse documents end to end and assess individual components. Quantitative evaluation · pp. 1, 3–8

### S121

`ref048`

C. Cui, T. Sun, S. Liang, T. Gao, Z. Zhang, J. Liu, X. Wang, C. Zhou, H. Liu, M. Lin, Y. Zhang, Y. Zhang, Y. Liu, D. Yu, Y. Ma. PaddleOCR-VL-1.5: Towards a multi-task 0.9B VLM for robust in-the-wild document parsing. arXiv:2601.21957v2 (2026). [doi.org/10.48550/arXiv.2601.21957](https://doi.org/10.48550/arXiv.2601.21957)

- **U082** · Parse full pages across image acquisition conditions. Quantitative evaluation · pp. 1, 11–14

### S122

`ref047`

C. Cui, T. Sun, S. Liang, T. Gao, Z. Zhang, J. Liu, X. Wang, C. Zhou, H. Liu, M. Lin, Y. Zhang, Y. Zhang, H. Zheng, J. Zhang, J. Zhang, Y. Liu, D. Yu, Y. Ma. PaddleOCR-VL: Boosting multilingual document parsing via a 0.9B ultra-compact vision-language model. arXiv:2510.14528v4 (2025). [doi.org/10.48550/arXiv.2510.14528](https://doi.org/10.48550/arXiv.2510.14528)

- **U083** · Parse multilingual page layouts and recognise their elements. Quantitative evaluation · pp. 1, 11–16

### S123

`ref029`

B. Smock, R. Pesala, R. Abraham, PubTables-1M: Towards comprehensive table extraction from unstructured documents, in: Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 2022, pp. 4634–4642. [doi.org/10.1109/CVPR52688.2022.00459](https://doi.org/10.1109/CVPR52688.2022.00459)

- **U084** · Detect tables. Quantitative evaluation · pp. 1, 4, 7
- **U085** · Recover table structure and the functions of headers. Quantitative evaluation · pp. 6–8

### S124

`ref052`

M. Huang, Y. Liu, Z. Peng, C. Liu, D. Lin, S. Zhu, N. Yuan, K. Ding, L. Jin. SwinTextSpotter: Scene text spotting via better synergy between text detection and text recognition. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (2022) 4593–4603. [doi.org/10.1109/CVPR52688.2022.00455](https://doi.org/10.1109/CVPR52688.2022.00455)

- **U086** · Locate and transcribe text jointly. Quantitative evaluation · pp. 1, 6–8

### S125

`ref080`

A. Nassar, N. Livathinos, M. Lysak, P. Staar. TableFormer: Table structure understanding with transformers. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (2022) 4614–4623. [doi.org/10.1109/CVPR52688.2022.00457](https://doi.org/10.1109/CVPR52688.2022.00457)

- **U087** · Detect cell locations. Quantitative evaluation · pp. 1, 3–4, 7
- **U088** · Match PDF characters to cells. Quantitative evaluation · pp. 1, 6–7

### S126

`ref053`

X. Zhang, Y. Su, S. Tripathi, Z. Tu. Text spotting transformers. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (2022) 9519–9528. [doi.org/10.1109/CVPR52688.2022.00930](https://doi.org/10.1109/CVPR52688.2022.00930)

- **U089** · Locate text boundaries and recognise characters. Quantitative evaluation · pp. 1, 6–8

### S127

`ref051`

J. Poznanski, K. Lo, L. Soldaini. The olmOCR Project: Building fully open OCR using VLMs. Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics, vol. 3, System Demonstrations (2026) 626–635. [doi.org/10.18653/v1/2026.acl-demo.62](https://doi.org/10.18653/v1/2026.acl-demo.62)

- **U090** · Evaluate full-page optical character recognition and individual visual elements. Quantitative evaluation · pp. 1, 4–5, 9–10

### S128

`ref043`

M. Li, T. Lv, J. Chen, L. Cui, Y. Lu, D. Florencio, C. Zhang, Z. Li, F. Wei. TrOCR: Transformer-based optical character recognition with pre-trained models. Proceedings of the AAAI Conference on Artificial Intelligence 37 (11) (2023) 13094–13102. [doi.org/10.1609/aaai.v37i11.26538](https://doi.org/10.1609/aaai.v37i11.26538)

- **U091** · Transcribe line images. Quantitative evaluation · pp. 1, 4–7

### S130

`ref090`

Y. He, J. Chen, D. Antonyrajah, I. Horrocks. BERTMap: A BERT-based ontology alignment system. Proceedings of the AAAI Conference on Artificial Intelligence 36 (5) (2022) 5684–5691. [doi.org/10.1609/aaai.v36i5.20510](https://doi.org/10.1609/aaai.v36i5.20510)

- **U093** · Align classes across ontologies. Quantitative evaluation · pp. 3–6

### S131

`ref182`

N. Seedat, M. van der Schaar. Bootstrapping self-improvement of language model programs for zero-shot schema matching. Proceedings of the 42nd International Conference on Machine Learning, Proceedings of Machine Learning Research 267 (2025) 53791–53826. [Source link](https://proceedings.mlr.press/v267/seedat25a.html)

- **U094** · Perform zero-shot schema matching. Quantitative evaluation · pp. 2–5, 8

### S132

`ref180`

Y. Li, J. Li, Y. Suhara, A. Doan, W.-C. Tan. Deep entity matching with pre-trained language models. Proceedings of the VLDB Endowment 14 (1) (2020) 50–60. [doi.org/10.14778/3421424.3421431](https://doi.org/10.14778/3421424.3421431)

- **U095** · Determine whether two records refer to the same entity. Quantitative evaluation · pp. 3–4, 6–7

### S133

`ref088`

J. Madhavan, P.A. Bernstein, E. Rahm. Generic schema matching with Cupid. Proceedings of the 27th International Conference on Very Large Data Bases (2001) 49–58.

- **U096** · Match elements and attributes using names and context. Quantitative evaluation · pp. 3–4, 8–10

### S134

`ref064`

M. Parciak, B. Vandevoort, F. Neven, L.M. Peeters, S. Vansummeren. LLM-Matcher: A name-based schema matching tool using large language models. Companion of the 2025 International Conference on Management of Data (2025) 203–206. [doi.org/10.1145/3722212.3725112](https://doi.org/10.1145/3722212.3725112)

- **U097** · Match fields interactively. Worked example · pp. 2–4

### S135

`ref091`

H. Babaei Giglou, J. D’Souza, F. Engel, S. Auer. LLMs4OM: Matching ontologies with large language models. The Semantic Web: ESWC 2024 Satellite Events, Part I, Springer (2025) 25–35. [doi.org/10.1007/978-3-031-78952-6_3](https://doi.org/10.1007/978-3-031-78952-6_3)

- **U098** · Match ontology concepts in a zero-shot setting. Quantitative evaluation · pp. 4–7

### S136

`ref067`

Y. Liu, E.H.M. Pena, A. Santos, E. Wu, J. Freire. Magneto: Combining small and large language models for schema matching. Proceedings of the VLDB Endowment 18 (8) (2025) 2681–2694. [doi.org/10.14778/3742728.3742757](https://doi.org/10.14778/3742728.3742757)

- **U099** · Match fields across tables and rank candidates. Quantitative evaluation · pp. 3–5, 8–9

### S137

`ref066`

E. Sheetrit, M. Brief, M. Mishaeli, O. Elisha. ReMatch: Retrieval enhanced schema matching with LLMs. arXiv:2403.01567v2 (2024). [doi.org/10.48550/arXiv.2403.01567](https://doi.org/10.48550/arXiv.2403.01567)

- **U100** · Map fields using retrieval. Quantitative evaluation · pp. 2–4

### S138

`ref089`

D. Aumueller, H.-H. Do, S. Massmann, E. Rahm. Schema and ontology matching with COMA++. Proceedings of the 2005 ACM SIGMOD International Conference on Management of Data (2005) 906–908. [doi.org/10.1145/1066157.1066283](https://doi.org/10.1145/1066157.1066283)

- **U101** · Combine multiple strategies for interactive schema and ontology matching. Worked example · pp. 1–3

### S139

`ref065`

M. Parciak, B. Vandevoort, F. Neven, L.M. Peeters, S. Vansummeren. Schema matching with large language models: An experimental study. VLDB 2024 Tabular Data Analysis Workshop (TaDA), 2024. [Source link](https://www.vldb.org/workshops/2024/proceedings/TaDA/TaDA.8.pdf)

- **U102** · Compare the effects of prompt context on semantic matching. Quantitative evaluation · pp. 3–7

### S140

`ref189`

E. Cibrián, J. Olivert-Iserte, J. Llorens, J.M. Álvarez-Rodríguez. An agent-based approach for the automatic generation of valid SysMLv2 models in industrial contexts. Computers in Industry 172 (2025) 104350. [doi.org/10.1016/j.compind.2025.104350](https://doi.org/10.1016/j.compind.2025.104350)

- **U103** · Generate and revise formal models from natural language requirements. Quantitative evaluation · pp. 5, 8–10

### S141

`ref183`

X. Xiong, H. Cai, H. Yu, B. Shen, P. Hu. DR-RAG: Domain-rule-based retrieval-augmented generation for aviation digital model design. Advanced Engineering Informatics 68 (2025) 103688. [doi.org/10.1016/j.aei.2025.103688](https://doi.org/10.1016/j.aei.2025.103688)

- **U104** · Retrieve knowledge of associations and sequences. Quantitative evaluation · pp. 4–5, 10–12

### S142

`ref190`

K. Park, J. Wang, T. Berg-Kirkpatrick, N. Polikarpova, L. D’Antoni. Grammar-aligned decoding. Advances in Neural Information Processing Systems 37 (2024) 24547–24568. [doi.org/10.52202/079017-0774](https://doi.org/10.52202/079017-0774)

- **U105** · Preserve the conditional distribution of a model under grammar constraints. Quantitative evaluation · pp. 1, 7–9

### S143

`ref070`

S. Geng, M. Josifoski, M. Peyrard, R. West. Grammar-constrained decoding for structured NLP tasks without finetuning. Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing (2023) 10932–10952. [doi.org/10.18653/v1/2023.emnlp-main.674](https://doi.org/10.18653/v1/2023.emnlp-main.674)

- **U106** · Extract triples using a closed vocabulary. Quantitative evaluation · pp. 3–4, 6
- **U107** · Disambiguate entities from a given set of candidates. Quantitative evaluation · pp. 5, 7
- **U108** · Generate parse trees under grammar constraints. Quantitative evaluation · pp. 5, 7–8

### S144

`ref191`

S. Geng, H. Cooper, M. Moskal, S. Jenkins, J. Berman, N. Ranchin, R. West, E. Horvitz, H. Nori. JSONSchemaBench: A rigorous benchmark of structured outputs for language models. arXiv:2501.10868v3 (2025). [doi.org/10.48550/arXiv.2501.10868](https://doi.org/10.48550/arXiv.2501.10868)

- **U109** · Benchmark constrained generation systems. Quantitative evaluation · pp. 1, 5–8

### S145

`ref068`

T. Scholak, N. Schucher, D. Bahdanau. PICARD: Parsing incrementally for constrained auto-regressive decoding from language models. Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing (2021) 9895–9901. [doi.org/10.18653/v1/2021.emnlp-main.779](https://doi.org/10.18653/v1/2021.emnlp-main.779)

- **U110** · Generate SQL from text with incremental syntax checks. Quantitative evaluation · pp. 2–5

### S146

`ref069`

L. Beurer-Kellner, M. Fischer, M. Vechev. Prompting is programming: A query language for large language models. Proceedings of the ACM on Programming Languages 7 (PLDI) (2023) 1946–1969. [doi.org/10.1145/3591300](https://doi.org/10.1145/3591300)

- **U111** · Compile prompt programs with constraints. Quantitative evaluation · pp. 1–3, 16–20

### S147

`ref192`

X. Xiong, Z. Xu, J. Chen, S. Bai, R. Gong, X. Liu. StructureBench: A unified benchmark suite for multi-scenario structured generation tasks with on-device models. Proceedings of the 35th International Joint Conference on Artificial Intelligence (2026) 2400–2408. [doi.org/10.24963/ijcai.2026/267](https://doi.org/10.24963/ijcai.2026/267)

- **U112** · Separate the structural and semantic effects of output format constraints. Quantitative evaluation · pp. 3–6

### S148

`ref184`

Y. Luo, M. Zhu, H. Su, Y. Zhuo, T. Chen. X-MAG: LLM-driven multi-agent framework for XML-based SysML model generation. Advanced Engineering Informatics 77 (2027) 105348. [doi.org/10.1016/j.aei.2026.105348](https://doi.org/10.1016/j.aei.2026.105348)

- **U113** · Generate importable multi-view SysML 1.6 models. Quantitative evaluation · pp. 8–10, 13–14

### S149

`ref071`

Y. Dong, C.F. Ruan, Y. Cai, Z. Xu, Y. Zhao, R. Lai, T. Chen. XGrammar: Flexible and efficient structured generation engine for large language models. Proceedings of Machine Learning and Systems 7 (2025). [Source link](https://proceedings.mlsys.org/paper_files/paper/2025/hash/5c20ca4b0b20b0bd2f1d839dc605e70f-Abstract-Conference.html)

- **U114** · Improve the efficiency of constrained decoding. Quantitative evaluation · pp. 4–5, 8–10

## Reviews and methodological studies

### S018

`ref026`

R.M. Keller. Ontologies for aviation data management. In: 2016 IEEE/AIAA 35th Digital Avionics Systems Conference (DASC), 2016, pp. 1–9. [doi.org/10.1109/DASC.2016.7777971](https://doi.org/10.1109/DASC.2016.7777971)

- **U007** · Review uses of aviation ontologies in data governance. Conceptual discussion · Features and relationships · pp. 1, 4–7

### S027

`ref025`

X. Lai, M. Zhu, C. Liang. Development milestones and technical overview of aeronautical information exchange model. Journal of Civil Aviation 8 (3) (2024) 88–93 (in Chinese).

- **U014** · Review exchange model development, versions and applications. Conceptual discussion · Exchange and verification · pp. 1–5

### S075

`ref023`

B. Mi, Y. Fan, A review: Development of named entity recognition (NER) technology for aeronautical information intelligence, Artificial Intelligence Review 56 (2023) 1515–1542. [doi.org/10.1007/s10462-022-10197-2](https://doi.org/10.1007/s10462-022-10197-2)

- **U029** · Review named entity recognition in aviation. Conceptual discussion · Recognition and classification · pp. 1, 7–9, 19–22

### S079

`ref024`

Y. Lyu, Exploration on the application of large artificial intelligence models in the field of aeronautical information services, Aerospace Traffic and Safety 2 (2025) 184–189. [doi.org/10.1016/j.aets.2025.12.003](https://doi.org/10.1016/j.aets.2025.12.003)

- **U033** · Discuss applications of large models in aeronautical information services. Conceptual discussion · Application and display · pp. 1–5

### S082

`ref108`

A. Sarbach, P. Kiefer, M. Raubal. Spatial information visualization on the flight deck: A systematic literature review. International Journal of Cartography (2026). [doi.org/10.1080/23729333.2025.2603069](https://doi.org/10.1080/23729333.2025.2603069)

- **U037** · Review display design in relation to pilot task performance. Conceptual discussion · Application and display · pp. 2, 7–10

### S129

`ref087`

E. Rahm, P.A. Bernstein. A survey of approaches to automatic schema matching. The VLDB Journal 10 (2001) 334–350. [doi.org/10.1007/s007780100057](https://doi.org/10.1007/s007780100057)

- **U092** · Review schema matching methods. Conceptual discussion · pp. 3–6, 11–12

### S150

`ref027`

M.J. Grant, A. Booth. A typology of reviews: An analysis of 14 review types and associated methodologies. Health Information & Libraries Journal 26 (2) (2009) 91–108. [doi.org/10.1111/j.1471-1842.2009.00848.x](https://doi.org/10.1111/j.1471-1842.2009.00848.x)

- **U115** · Distinguish review types and their methodological characteristics. Conceptual discussion · pp. 1, 3–6

### S151

`ref028`

J. Webster, R.T. Watson. Analyzing the past to prepare for the future: Writing a literature review. MIS Quarterly 26 (2) (2002) xiii–xxiii. [doi.org/10.2307/4132319](https://doi.org/10.2307/4132319)

- **U116** · Organise notes on individual publications into a comparison by concept. Conceptual discussion · pp. 4–6

### S152

`ref175`

S. Wu, G. Wang, J. Lu, Y. Yan, Y. Gong, M. Dong, D. Kiritsis. Digital thread in engineering: Concept, state of art, and enabling framework. Advanced Engineering Informatics 65 (2025) 103258. [doi.org/10.1016/j.aei.2025.103258](https://doi.org/10.1016/j.aei.2025.103258)

- **U117** · Compare definitions, applications and enabling technologies for the digital thread. Quantitative evaluation · pp. 3–4, 15

### S153

`ref022`

C.Y. Yiu, W.-C. Li, K.K.H. Ng, C.-F. Chi, J. Schiefele. Enhancing aviation safety with artificial intelligence: A systematic literature review on recent advances, challenges and future perspectives. Advanced Engineering Informatics 71 (2026) 104378. [doi.org/10.1016/j.aei.2026.104378](https://doi.org/10.1016/j.aei.2026.104378)

- **U118** · Summarise application areas, techniques and implementation difficulties. Quantitative evaluation · pp. 1–3, 10, 14–15

### S154

`ref033`

D.F. Bucher, J.J. Hunhevicz, R.K. Soman, P. Pauwels, D.M. Hall. From BIM to Web3: A critical interpretive synthesis of present and emerging data management approaches in construction informatics. Advanced Engineering Informatics 62 (2024) 102884. [doi.org/10.1016/j.aei.2024.102884](https://doi.org/10.1016/j.aei.2024.102884)

- **U119** · Identify conceptual links between approaches to data management. Conceptual discussion · pp. 4–6, 14

### S155

`ref031`

C. Wohlin. Guidelines for snowballing in systematic literature studies and a replication in software engineering. Proceedings of the 18th International Conference on Evaluation and Assessment in Software Engineering (2014), article 38. [doi.org/10.1145/2601248.2601268](https://doi.org/10.1145/2601248.2601268)

- **U120** · Assess the additional literature found through backward and forward citation searches. Quantitative evaluation · pp. 2–4, 8–9

### S156

`ref176`

M. Dong, G. Wang, J. Lu, S. Wu, Y. Gong, Y. Yan, D. Kiritsis. Insights into ontology-based model-based systems engineering: State of the art and enabling framework. Advanced Engineering Informatics 76 (2026) 104947. [doi.org/10.1016/j.aei.2026.104947](https://doi.org/10.1016/j.aei.2026.104947)

- **U121** · Review the roles and implementation of ontologies in engineering modelling. Quantitative evaluation · pp. 1, 4, 13

### S157

`ref034`

Z. Zeman, A. Mikkola, G. Orzechowski, J. Suder, M. Mihola. Large language models in mechanical design of mechatronic systems: A review. Advanced Engineering Informatics 75 (2026) 104807. [doi.org/10.1016/j.aei.2026.104807](https://doi.org/10.1016/j.aei.2026.104807)

- **U122** · Compare the use of large language models in design activities and the evaluation of their outputs. Quantitative evaluation · pp. 4–6, 20

### S158

`ref174`

S. Ma, K.A. Flanigan, M. Bergés. State-of-the-art review and synthesis: A requirement-based roadmap for standardized predictive maintenance automation using digital twin technologies. Advanced Engineering Informatics 62 (2024) 102800. [doi.org/10.1016/j.aei.2024.102800](https://doi.org/10.1016/j.aei.2024.102800)

- **U123** · Examine the coverage of information and functional requirements in engineering research. Quantitative evaluation · pp. 7, 14–15

### S159

`ref032`

H.-F. Hsieh, S.E. Shannon. Three approaches to qualitative content analysis. Qualitative Health Research 15 (9) (2005) 1277–1288. [doi.org/10.1177/1049732305276687](https://doi.org/10.1177/1049732305276687)

- **U124** · Compare the bases for coding in conventional, directed and summative content analysis. Conceptual discussion · pp. 2–3, 6–7, 11

## Standards and industry materials

### S160

`ref150`

EUROCONTROL, Federal Aviation Administration. AIXM 5.1.1 Temporality Concept. Version 1.1, 6 February 2019.

- **U125** · Interpret the state of an aeronautical feature over time. Specification · pp. 8–11

### S161

`ref092`

M. Jumelle, J.-M. Varon. Data acquisition using AI for AIXM 5.1.1. FLY AI Forum, EUROCONTROL, 23 April 2025. Industry presentation.

- **U126** · Convert free-text time conditions and remarks into structured records. Worked example · pp. 4–8
- **U127** · Test the throughput of a time extraction service under concurrent requests. Quantitative evaluation · pp. 9

### S162

`ref006`

EUROCONTROL. EUROCONTROL Guidelines: Operating Procedures AIS Dynamic Data (OPADD). Edition 4.1. EUROCONTROL-GUID-121, 2020.

- **U128** · Specify procedures for producing, processing and publishing dynamic aeronautical information. Specification · pp. 12, 50, 83

### S163

`ref004`

EUROCONTROL. EUROCONTROL Specification for the Electronic Aeronautical Information Publication (eAIP). Edition 3.0, EUROCONTROL-SPEC-146, 2021.

- **U129** · Standardise navigation, presentation and change tracking in electronic AIPs. Specification · pp. 3, 16, 65

### S164

`ref110`

EUROCONTROL. EUROCONTROL Terrain and Obstacle Data Manual. Edition 3.0, EUROCONTROL-GUID-158, 2021.

- **U130** · Specify technical procedures for data collection, quality descriptions and data services. Specification · pp. 48–51, 90, 136

### S166

`ref172`

A. Vennesland, B. Neumayr, C. Schuetz, A. Savulov. Experimental ontology modules formalising concept definition of ATM data. BEST Consortium, SESAR Deliverable D1.1, Edition 01.03.00, 31 May 2017.

- **U132** · Convert model classes, attributes and associations into a shared ontology vocabulary. Worked example · pp. 4, 20, 35–36, 43

### S167

`ref038`

A. McMillan, S. Meek (Eds.). OGC Testbed-13: Aviation Abstract Quality Model Engineering Report. Open Geospatial Consortium, OGC 17-032r2, 2018. [Source link](https://docs.ogc.org/per/17-032r2.html)

- **U133** · Define exchangeable quality descriptions for aeronautical data. Conceptual discussion · pp. 8, 46–49, 54

### S168

`ref173`

S. Fellah (Ed.). OGC Testbed-14: Semantically Enabled Aviation Data Models Engineering Report. Open Geospatial Consortium, OGC 18-035, 2019. [Source link](https://docs.ogc.org/per/18-035.html)

- **U134** · Compare ways of representing the semantics of existing aviation data and service models. Worked example · pp. 7, 55–59, 74

### S169

`ref145`

E. Gringinger. Ontology-based representation and semantic querying of Digital Notices to Airmen. Integrated Communications, Navigation and Surveillance Conference (ICNS), 9 April 2014. Conference presentation.

- **U135** · Explain semantic filtering and briefing queries for Digital NOTAMs. Worked example · pp. 9–14, 16, 20–22

### S170

`ref153`

C. Roman. Transforming NOTAMs to Digital NOTAMs. FLY AI Forum 2025, EUROCONTROL, 2025. Industry presentation. [Source link](https://www.eurocontrol.int/event/fly-ai-forum-2025)

- **U136** · Identify aeronautical features in notices and generate Digital NOTAMs. Worked example · pp. 4–10
