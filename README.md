# GRAPEVNE v2 modules

Reference module repository for the GRAPEVNE v2 workflow contract. It is the
default remote module repository for GRAPEVNE.

```text
grapevne-modules/
├── grapevne.repo.yaml
├── modules/
│   ├── HelloWorld/hello/
│   ├── Tutorial/...
│   ├── TutorialBuilder/...
│   ├── Dengue/...
│   └── Utility/...
├── scenes/
│   ├── hello.json
│   ├── tutorial.json
│   ├── flat.json
│   ├── composite.json
│   ├── dengue-dta.json
│   ├── dengue-dta-public.json
│   └── dengue-hyphy.json
└── test-data/
```

## Authoring a module

Each module has:

- `module.yaml` — identity, version, ports, outputs, params schema, entrypoint,
  and optional target rule.
- `config/config.yaml` — parameter values only.
- `workflow/Snakefile` — normal Snakemake, using the small boundary helper.

### `module.yaml`

```yaml
schema_version: 2
kind: module
name: copy_run
title: Copy run
version: 1.0.0
ports:
  - ref: in
    label: Input
outputs:
  - ref: out
    namespace: out
    label: Result
params:
  schema: params.schema.json
  defaults: config/config.yaml
entrypoint: workflow/Snakefile
target: all
```

`target` defaults to `all`. Modules that use a differently named terminal rule
can set it explicitly.

### `config/config.yaml`

```yaml
input: script-input.csv
output: script-output.csv
threshold: 0.5
```

No `input_namespace`, `output_namespace`, `ports` or `:param` metadata.

### `workflow/Snakefile`

```python
configfile: "config/config.yaml"
from grapevne_helper import Grapevne

gv = Grapevne(config)

rule target:
    input:
        gv.input("in", "script-input.csv")
    output:
        gv.output("out", "script-output.csv")
    params:
        threshold=gv.param("threshold")
    shell:
        "cp {input} {output}"
```

The build injects a reserved `gvne` block into the module config:

```yaml
gvne:
  inputs:
    in: touch
  outputs:
    out: copy_run
  namespace: copy_run
  directory: workflow/modules/copy_run
```

`grapevne_helper.py` is copied into the generated workflow by the build and has
no external dependencies. Do not install `grapevne` at runtime.

## Dengue

The Dengue modules are a native v2 port of the v1 `kraemer-lab/vneyard` Dengue
workflow. The v1 repository is archived and no longer maintained; use this
repository for v2 content. Three scenes are provided:

- `dengue-dta.json` — original workflow requiring a local GISAID export.
- `dengue-dta-public.json` — development/CI variant using public GenBank data
  plus a small synthetic GISAID-format fixture.
- `dengue-hyphy.json` — extended HyPhy workflow.

The synthetic `modules/Utility/fixture_gisaid` module is not real GISAID data.
It exists only to exercise the GISAID ingestion path without redistributing
GISAID records.

## Building

From a GRAPEVNE checkout:

```bash
cd core
yarn gvne validate /path/to/grapevne-modules
yarn gvne build /path/to/grapevne-modules/scenes/hello.json \
  --repo /path/to/grapevne-modules -o /tmp/gvne-hello
yarn gvne build /path/to/grapevne-modules/scenes/tutorial.json \
  --repo /path/to/grapevne-modules -o /tmp/gvne-tutorial
yarn gvne build /path/to/grapevne-modules/scenes/dengue-dta-public.json \
  --repo /path/to/grapevne-modules -o /tmp/gvne-dengue
```
