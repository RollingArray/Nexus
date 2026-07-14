# ADR-009: Activity Logging Architecture

## Status

Accepted

## Author

Ranjoy Sen

---

## Decision

The platform shall capture platform activities as structured events to support auditability, governance, traceability, and future operational analytics.

Activity records shall be stored independently from application logs.

---

## Why

* Support audit requirements
* Track platform lifecycle events
* Improve operational visibility
* Enable governance workflows
* Provide historical traceability

---

## Responsibilities

### Activity Logger

* Record platform events
* Capture event metadata
* Persist activity records

### Activity Studio

* Display activity history
* Support operational reviews
* Provide audit visibility

### Activity Registry

* Store structured activity events
* Maintain event history
* Support future analytics

---

## Activity Architecture

```text id="9u6s8z"
Platform Event
      ↓
Activity Logger
      ↓
Activity Registry
      ↓
Activity Studio
```

---

## Activity Registry

```text id="kg0jlwm"
storage/metadata/activity_log.json
```

Stores platform activity history.

---

## Event Structure

Each event should capture:

* Event type
* Entity type
* Entity identifier
* Timestamp
* User action summary
* Optional metadata

Example:

```json id="u1cnvv"
{
  "event_type": "model_promoted",
  "entity_type": "model",
  "entity_id": "model_lr_2026_06_16",
  "message": "Promoted model to active deployment"
}
```

---

## Event Categories

### Dataset Events

Examples:

```text id="m3x3g9"
dataset_uploaded
dataset_deleted
dataset_updated
```

### Model Events

Examples:

```text id="1rkq7z"
model_trained
model_registered
model_promoted
```

### Validation Events

Examples:

```text id="kpjlwm"
validation_executed
threshold_updated
```

### Prediction Events

Examples:

```text id="s5f1hl"
prediction_executed
prediction_exported
```

### Platform Events

Examples:

```text id="6jlwmc"
tag_created
tag_assigned
```

---

## Activity Principles

### Structured Events

Activities shall be recorded as structured metadata.

### Business Events

Focus on business actions rather than technical logging.

### Auditability

Important platform actions should be traceable.

### Extensibility

New event types may be introduced without changing the framework.

---

## Benefits

* Improved governance
* Better auditability
* Operational transparency
* Historical traceability
* Future analytics support

---

## Tradeoffs

* Additional storage requirements
* Increased lifecycle management
* Event design requires consistency

---

## Non-Goals

* Application debugging logs
* Infrastructure monitoring
* Performance telemetry
* Distributed tracing

---

## Related ADRs

* ADR-003 Shared Platform Services
* ADR-007 Metadata-Driven Asset Management
* ADR-010 Dialog Framework
