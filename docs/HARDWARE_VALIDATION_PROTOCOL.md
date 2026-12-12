# Remote-only hardware concept validation

**Scope decision (13 December 2026):** no physical device, sensor, radio, power system, enclosure or installed node is available for inspection or test in this remote project workflow. Physical bench and field testing are therefore explicitly out of scope. No physical measurement, calibration, radio-range result, power-consumption result, ingress-protection result or deployment claim is made.

## Work that can be completed remotely

1. **Requirements and architecture review:** keep the proposed sensor, controller, radio, power source and enclosure as a conceptual bill of materials. Component compatibility, regulatory approval, outdoor suitability, supplier authenticity and total lifecycle cost remain unverified until an exact assembly and qualified review exist.
2. **Data-quality and fail-safe software checks:** the browser prototype has separate synthetic cases for stale input, feed outage and corrupt payload. Each must force the visible state to `UNKNOWN`, clear any previous scenario result, and require a fresh synthetic sample before classification resumes. The frontend test suite covers these paths.
3. **Decision and audit trace:** the incident decision record carries `input_quality_state` values for no samples, fresh, stale, corrupt, unavailable feed and invalid thresholds. Tests check that corrupt input provenance is exported and that synthetic values are labelled as synthetic.
4. **No automatic action:** software advisories do not declare a real road closed and cannot replace authority confirmation or a site inspection.

## Remote-only acceptance

The remote software portion is accepted when the CI frontend tests pass for stale, corrupt and unavailable-feed inputs; each results in `UNKNOWN`; prior scenario output is cleared; and the decision record preserves input-quality provenance. A passing software test validates only the tested application state transitions.

## Evidence and status separation

- `scripts/audit_hardware_validation.py` remains the strict measured-bench evidence audit. With zero physical observations its status must remain `pending`; never populate it with synthetic or guessed measurements.
- The remote-only software checks are recorded separately from bench evidence. This separation prevents CI results from being represented as sensor calibration, battery autonomy, radio coverage, enclosure performance or field reliability.
- A physical hardware validation claim is not required for this remote submission scope. The prototype must be described as a software-demonstrated concept, with physical commissioning reserved for a future qualified pilot if one becomes available.

## Component references

The existing indicative BOM and component datasheet references are planning material only. They do not establish that parts were purchased, revisions match, the design is electrically compatible, national radio requirements have been cleared, or the assembled system is safe or suitable for deployment. No remote review can replace qualified assembly review or physical measurement.
