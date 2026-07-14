# ADR-007: Metadata-Driven Asset Management

## Status

Accepted

## Author

Ranjoy Sen

---

## Decision

The platform shall manage datasets, models, deployments, tags, and platform activities through metadata registries.

Platform workflows shall operate against metadata rather than directly against physical files whenever possible.

---

## Why

* Improve asset discoverability
* Enable governance and traceability
* Support future search capabilities
* Simplify asset lifecycle management
* Decouple business workflows from physical storage

---

## Responsibilities

### Dataset Metadata

* Dataset identification
* Dataset lineage
* Dataset ownership
* Dataset tags
* Dataset dependencies

### Model Metadata

* Model identification
* Pipeline configuration
* Evaluation metrics
* Deployment status
* Artifact references

### Tag Metadata

* Centralized tag definitions
* Cross-asset categorization
* Asset organization

### Activity Metadata

* Platform audit trail
* User actions
* Lifecycle events

---

## Metadata Registries

### Dataset Registry

```text id="mvdmsm"
storage/metadata/datasets.json
```

Maintains dataset inventory and governance metadata.

### Model Registry

```text id="yt8m0x"
storage/metadata/models.json
```

Maintains model inventory and deployment metadata.

### Tag Registry

```text id="8oz97j"
storage/metadata/tags.json
```

Maintains reusable platform tags.

### Activity Registry

```text id="2duz2g"
storage/metadata/activity_log.json
```

Maintains platform audit history.

---

## Asset Lifecycle

```text id="9hkfru"
Asset Created
      ↓
Metadata Registered
      ↓
Asset Managed
      ↓
Asset Updated
      ↓
Metadata Updated
```

---

## Metadata Principles

### Metadata First

User workflows should operate on metadata registries rather than scanning storage locations.

### Single Source of Truth

Registries serve as the authoritative source for asset inventory and status.

### Storage Independence

Business workflows should remain independent of physical file organization.

### Extensibility

New metadata attributes may be added without impacting storage structures.

---

## Benefits

* Improved governance
* Better traceability
* Simplified asset discovery
* Faster UI rendering
* Future-ready search capabilities

---

## Tradeoffs

* Additional metadata maintenance
* Registry synchronization requirements
* More lifecycle management logic

---

## Non-Goals

* Direct filesystem discovery as a primary workflow
* Database-backed metadata management
* Fully automated metadata generation

---

## Related ADRs

* ADR-004 File-Based Persistence Architecture
* ADR-005 Model Registry Governance
* ADR-006 Active Deployment Strategy
* ADR-008 Tagging Framework
* ADR-009 Activity Logging Architecture
