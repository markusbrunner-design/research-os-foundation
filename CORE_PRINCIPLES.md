# Research OS Core Principles

**Version:** 2.0.0 — Final

These principles are permanent.

## 1. Simplicity

Knowledge is complex. The software must not be.

When two solutions solve the same problem, the simpler solution is preferred.

## 2. Exactly Three Parts

Research OS consists permanently of exactly:

- Research OS
- Research OS Foundation
- Research OS Packages

No additional architectural product, layer, repository class, registry, plugin system, or governance system is introduced.

## 3. Clear Responsibilities

- **Research OS Foundation** defines and validates the package standard.
- **Research OS** implements the standard and provides package management, search, source access, AI workspace support, journal functions, and settings.
- **Research OS Packages** contain all knowledge.

## 4. Content Neutrality

Foundation and Research OS are content-neutral.

They contain no concrete people, works, religions, disciplines, package names, or package-specific behavior. They understand only generic package structures and metadata.

## 5. Knowledge Lives in Packages

All source material, content metadata, relations, and citations belong to Research OS Packages.

The application must not hardcode knowledge or special-case individual packages.

## 6. Accessibility

A package must remain understandable and creatable without specialist software architecture knowledge. A package is a folder or archive containing JSON metadata and source files.

## 7. Local Control

Public and private packages use the same standard. Private packages remain local unless the user intentionally exports or shares them.

## 8. Stable Platform

Foundation 2.0.0 and Research OS 2.0.0 mark the platform freeze.

After the freeze, no architectural expansion is made. Corrections may address defects, security, compatibility, performance, or documentation without changing the platform model.

## 9. Growth Strategy

Research OS grows through Research OS Packages, not through continued redesign of Foundation or Research OS.

## Final Rule

> Complexity belongs in the system — never with the user.
