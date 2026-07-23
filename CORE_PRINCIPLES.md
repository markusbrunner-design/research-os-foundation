# Research OS Constitution

Version 1.0

This document defines the permanent and highest-ranking principles of Research OS.

These principles protect the project from unnecessary complexity, architectural drift, and developer-centric expansion. Every future feature, refactoring, repository, package, release, and design decision must comply with this constitution.

A proposal that conflicts with this constitution must be rejected.

---

## Article I — Simplicity Is the Highest Priority

Research OS is built on one fundamental belief:

> Knowledge is already complex. The software must not be.

Research OS must remain as simple as possible for users, contributors, maintainers, and subject experts.

Whenever two solutions solve the same problem, the simpler solution is the correct solution.

Whenever the project becomes more complex, the default response is to remove complexity, not to document or institutionalize it.

---

## Article II — Exactly Three Repository Types

Research OS permanently consists of exactly three repository types:

### 1. `research-os`

The application.

### 2. `research-os-foundation`

The shared standard, documentation, minimal example, and validator.

### 3. `research-os-package-*`

Independent public or private knowledge packages.

These three repository types are the absolute maximum.

No fourth repository type may be introduced.

No registry repository, schema repository, validator repository, documentation repository, governance repository, plugin repository, package-index repository, or other additional repository category may be created.

Any required work must be placed inside one of the existing three repository types or the design must be simplified.

This rule is permanent and must never be weakened, reinterpreted, bypassed, or replaced.

---

## Article III — Research OS Is Not an Architecture Experiment

Research OS is a knowledge platform, not a software architecture experiment.

Its success is measured by:

- accessible knowledge
- reliable sources
- traceable citations
- simple use
- long-term preservation

Its success is not measured by:

- number of services
- number of repositories
- number of layers
- architectural novelty
- framework sophistication
- developer tooling complexity

---

## Article IV — Knowledge Lives in Packages

Knowledge belongs in `research-os-package-*`.

The application must remain domain-agnostic.

The application must not contain hardcoded knowledge about authors, religions, philosophies, historical periods, scientific fields, package names, or specific source collections.

Package metadata defines the knowledge.

The application reads the metadata.

---

## Article V — The Five-Minute Rule

A new contributor must be able to understand the complete Research OS repository model within five minutes.

That model is:

- one application
- one foundation
- many knowledge packages

If the ecosystem can no longer be explained this simply, it has become too complex and must be simplified.

---

## Article VI — The Foundation Must Stay Small

`research-os-foundation` has one limited purpose: define and validate the shared package standard.

Its permanent scope is limited to:

- `README.md`
- `CORE_PRINCIPLES.md`
- `PACKAGE_STANDARD.md`
- `CONTRIBUTING.md`
- `CHANGELOG.md`
- `LICENSE`
- `validator/`
- `examples/`

The Foundation must not become:

- an application
- a service
- a framework
- a package registry
- a governance platform
- a documentation portal
- a multi-module developer toolkit

New top-level structures must not be added.

---

## Article VII — Accessibility for Subject Experts

Creating a package must remain possible for historians, theologians, philosophers, researchers, archivists, and other subject experts without requiring professional software-development skills.

A package should require only:

1. a folder
2. a manifest
3. a source list
4. source files
5. one validation command

If package creation becomes substantially more difficult, the standard has failed and must be simplified.

---

## Article VIII — Stable Architecture

The repository model and the basic package model are permanent.

Compatibility, clarity, and long-term stability are more important than novelty.

Future development should primarily consist of:

- knowledge packages
- source corrections
- metadata improvements
- citation quality
- bug fixes
- performance improvements
- simple user-facing features

It must not primarily consist of new architectural layers.

---

## Article IX — English for General Project Material

All general, technical, structural, and public project material must be written in English.

This includes:

- repository documentation
- standards
- schemas
- validator messages
- code comments
- contribution guidance
- release notes
- package metadata field names

Knowledge content may use any language. Its language must be declared in package metadata.

---

## Article X — Public and Private Packages

Public and private packages use the same simple package standard.

Public packages may be published through repositories named `research-os-package-*`.

Private packages remain local or privately distributed and must not be published accidentally.

The Foundation and application must never force private packages into public infrastructure.

---

## Article XI — The Default Answer Is Simplicity

Whenever additional complexity is proposed, the first question is:

> Can this be solved within the existing three repository types and the existing package model?

The answer must be presumed to be yes.

If a proposed feature appears to require more architecture, the preferred response is to simplify or reject the feature.

---

## Article XII — Permanent Growth Strategy

> Research OS grows through knowledge, not through architecture.

The Foundation defines the rules.

The application implements them.

Knowledge packages give them purpose.

The software should evolve slowly.

The knowledge library may grow continuously.

---

## Final Clause

The principles in this constitution outrank convenience, convention, architectural fashion, and developer preference.

The three-repository-type maximum is permanent.

Simplicity is the highest law of Research OS.
