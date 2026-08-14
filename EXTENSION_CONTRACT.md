# DaisyRec Extension Contract

## Universal requirements

Every extension must solve a stated problem, enter through the existing
DaisyRec workflow, be selectable by configuration or command line, preserve the
course baselines, include a focused unit test, provide a reproducible small
experiment, and document results and limitations.

## Manifest

`extension.yaml` is the machine-readable description of the PR. It declares the
GitHub username, track, extension name, Python entry point, dataset, baseline,
and experiment command. Entry points use `package.module:attribute` syntax and
must import from the repository root.

Do not place a student ID in this public file. The LMS is the private identity
record.

## Track-specific integration points

- Splitter: register a unique method name and test disjointness and size.
- Sampler: define its sample schema, avoid observed positives, and test shape
  and invariants.
- Metric: define range and edge cases, register dispatch, and test a
  hand-computable example.
- Loss: define tensor shapes and reduction, expose selection, and test finite
  forward and backward behavior.
- Model: use the appropriate recommender abstraction, register the model, add
  configuration, and test construction plus a minimal prediction or rank path.
- Dataset/Loader: define the input schema and encoding, preserve configured
  column names, and test a tiny local fixture without downloading data.
- Configuration: define precedence and validation, preserve defaults, and test
  YAML and command-line behavior.

## Scope

Implement the smallest coherent change. Do not rewrite unrelated framework
code, edit generated results to match expectations, disable tests, commit
secrets, or change protected course infrastructure. Explain every necessary
cross-cutting change in the PR and report.

## Definition of done

A fresh checkout can install the locked CPU environment, import the declared
entry point, run all public tests, execute the declared experiment, reproduce
the reported small result, and run the original MostPop smoke test without
manual code edits.
