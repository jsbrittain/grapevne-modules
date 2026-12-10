# GRAPEVNE v2 modules

Reference module repository for the GRAPEVNE v2 workflow contract. It is the
default remote module repository for GRAPEVNE and is intentionally small and
dependency-free.

```text
grapevne-modules/
├── grapevne.repo.yaml
├── modules/Tutorial/
│   ├── touch/       # source module
│   ├── copy_run/    # single-input module
│   └── pipeline/    # composite module
├── scenes/
│   ├── flat.json
│   └── composite.json
└── golden/flat/     # expected build output
```

## Authoring a module

Each module has:

- `module.yaml` — identity, version, ports, outputs, params schema, entrypoint.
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
environment: workflow/envs/env.yaml
```

### `config/config.yaml`

```yaml
input: results/in/data.csv
output: results/out/data.csv
```

No `input_namespace`, `output_namespace`, `ports` or `:param` metadata.

### `workflow/Snakefile`

```python
configfile: "config/config.yaml"
from gvne_helper import Gvne

gvne = Gvne(config)

rule all:
    input:
        gvne.output("out", "data.csv")

rule copy_run:
    input:
        gvne.input("in", "data.csv")
    output:
        gvne.output("out", "data.csv")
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
```

`gvne_helper.py` is copied into the generated workflow by the build and has no
external dependencies. Do not install `grapevne` at runtime.

## Building

From a GRAPEVNE checkout:

```bash
cd core
yarn gvne validate /path/to/grapevne-modules
yarn gvne build /path/to/grapevne-modules/scenes/flat.json \
  --repo /path/to/grapevne-modules -o /tmp/gvne-flat
yarn gvne build /path/to/grapevne-modules/scenes/composite.json \
  --repo /path/to/grapevne-modules -o /tmp/gvne-composite
```

Use `snakemake --lint` on the generated workflow when Snakemake is available.
