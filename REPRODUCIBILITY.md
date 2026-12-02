# Reproduction scope and reviewer verification

## Public verification

Use the [archived metric snapshot](https://github.com/sazadly/dpc-mcea-metrics/tree/a8a8e655c7fd7fd72ddb0983870e084084a329f4). The root README documents commands for verifying the archived files, reproducing summary tables from derived results, regenerating a wall-clock plot, and generating synthetic inputs. The fixed-FE and fixed-wall-clock results use different endpoint protocols.

The public package contains derived metrics and timing records. Independent recalculation from original genotype or objective-vector archives and a fresh optimizer run require additional inputs.

## End-to-end reproduction materials

A full verification requires the formal DPC-MCEA and comparator entry points and dependencies, the indexed network matrices and binary prior labels, the run configuration and random seeds, the budget and endpoint recorders, and the matching reference front and metric scripts. The historical fixed-FE jobs used GNU Octave 11.3.0. The fixed-wall-clock jobs used MATLAB R2025b with one computation thread. Archived timings depend on their respective environments.

Third-party networks, labels and source materials remain with their upstream providers. For network provenance, consult the [MONCP source repository](https://github.com/WilfongGuo/MONCP/tree/4c5bdc56c37b4a23f66d918ddbe507bc1c9ba4e5). The authors can provide source identifiers, checksums, and materials cleared for sharing through the journal's review process upon request. Availability of restricted files depends on the applicable permissions. Independent end-to-end optimizer reproduction remains unverified.

LSCV-MCEA refers to the original published method. LSCV-MCEA-R refers to the reimplementation used as an experimental baseline in this study.
