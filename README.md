# pre_humanevo

Project-level code completion research scripts and the HumanEvo working code snapshot.

## Contents

- `data_build/`: local C/C++ API extraction and analysis scripts.
- `HumanEvoCpp/HumanEvo/`: HumanEvo collection, construction, validation and evaluation code with its original README and environment specifications.
- `rubbish/`: earlier extraction scripts and research notes.
- `VTK/extract.py`: VTK extraction script; the VTK source tree is excluded.
- `project_search/`: project search notes.
- `api_audit/`: Python function-completion API audit (two 200-instance rounds) with reports, per-instance evidence, scripts, inputs and run logs.
- `evalution_pyja/`: HumanEvo Java/Python evaluation scripts, datasets, LLM result utilities and historical run outputs.

Downloaded third-party source trees (Blender, OpenCV, VTK, OpenRA and others), virtual environments, compiled artifacts, archives and generated datasets are excluded. Dataset-dependent commands require the original local data. Local absolute paths may need adjustment.

## Credentials

Hardcoded GitHub credentials were removed from this upload snapshot. Set `GITHUB_TOKEN` in your environment before running GitHub collection scripts. Never commit credentials.

## Upstream

The HumanEvo directory originates from https://github.com/DeepSoftwareAnalytics/HumanEvo and includes local working changes. Original source files and documentation are retained where included; this snapshot does not claim original authorship of the upstream project or grant a new license.
