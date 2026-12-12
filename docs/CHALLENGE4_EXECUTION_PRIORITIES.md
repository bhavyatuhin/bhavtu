# Challenge 4 execution priorities

**Project:** R-ACCESS — flood/disruption-aware essential-service access and road resilience  
**Challenge:** WFEO Challenge 4 — Resilient Urban and Territorial Transport Systems  
**Priority reset:** 12 December 2026

## Objective

Demonstrate a coherent, evidence-bounded engineering response to transport disruption. The central result is not a census comparison or a list of vulnerable roads: it is a reproducible workflow showing how a transport disruption changes access to essential services, how alternative access is assessed, and what a decision-maker can do with that information.

## Challenge-to-project traceability

| Challenge need | R-ACCESS contribution | Evidence boundary / remaining work |
|---|---|---|
| Robustness | Road-network condition and disruption stress tests; critical-link screening | No surveyed flood depths, flood-time passability or measured speeds |
| Redundancy | Alternative-route and edge-disjoint-path analysis | OSM graph and facility entrances are not field verified |
| Resourcefulness | Human-supervised incident review, facility alternatives and downloadable decision records | The present operational inputs are synthetic; no authority workflow integration |
| Rapidity | Reproducible backend route recomputation and map display | No measured alert-to-decision or recovery time |
| Engineering design | Road graph, exposure screening, population-weighted healthcare access and incident workflow | Need one traceable event-to-impact demonstration |
| Feasibility and implementation | Reusable software prototype and remote evidence acquisition | Cost, maintenance, deployment roles, communications and lifecycle plan need a consolidated assessment |
| Working prototype | Browser interface, FastAPI scenario engine, map routes and downloadable outputs | Live sensors and live authority feeds are not connected; all demo readings must remain labelled synthetic |

## Revised work order

### P0 — Make the operational chain genuinely connected

1. Keep evidence provenance attached to each input: observed, official record, remotely interpreted, modelled or synthetic.
2. Keep hazard/advisory classification separate from road-status decisions.
3. Require explicit human review of the selected hypothetical disruption; do not label a remote software action as a field inspection.
4. Recompute the corresponding road-network scenario on the backend.
5. Return the exact recomputed route geometry to the shared map and show the same scenario identity in the results and decision record.
6. Export a single auditable decision package containing inputs, provenance, thresholds, review state, scenario assumption, route outputs, limitations and timestamps.
7. Verify that changing the study area, evidence or scenario clears stale results.

**Acceptance:** a reviewer can follow one session from input through review and backend recomputation to mapped alternative routes and a machine-readable record. No step silently turns synthetic inputs into observed flood evidence or a real road closure.

### P1 — Couple the same disruption to population-weighted healthcare access

**Implementation status: merged to main; post-merge backend, frontend and browser E2E checks passed. Real-data tests now assert exact closure-segment identity for both Savar and Bhayli. Live Vercel deployment/API verification remains pending.**

- The backend computes nearest-healthcare distances from every population-cell road node using multi-source shortest paths on the reversed directed graph.
- Baseline and disrupted population summaries use the exact same graph and graph-with-closure used by the facility-route scenario.
- The response carries exact removed OSM segment identities, population source, year, method and input path.
- The operational result and downloadable decision record include baseline/disrupted reachable population, newly unreachable population, longer-route population and weighted distance changes.
- Missing population cells are reported as unavailable; mismatched study-area identifiers fail closed. No alternative closure preset is substituted.
- WorldPop values remain modelled estimates; boundary, snap-distance and facility-completeness limitations remain attached.

**Acceptance:** route geometry, facility-route results and population-impact summary refer to one scenario ID and one exact closure graph. Automated tests cover directionality, disconnection, detours, missing data, study-ID mismatch and exact closure-segment identity in both committed study scenarios; only the live Vercel API check remains pending.

### P2 — Validate the event and hazard evidence independently

- For Savar, acquire and classify suitable pre/post Sentinel-1 observations where available; the lack of an acquisition on the reported 6 October 2023 date must remain explicit.
- For Bhayli, identify date-specific, geolocatable waterlogging observations before calling a scenario event-validated.
- Preserve acquisition dates, processing parameters, spatial masks, classification uncertainty and independent reference evidence.
- Never tune the model against the same sample used for validation.

**Acceptance:** publish a reproducible comparison and uncertainty statement, or explicitly retain the event-validation gate as open.

### P3 — Finish service-access and implementation feasibility

- Keep facility identity, coordinates, public access, operating status, emergency capability and capacity as separate verification attributes.
- Build a deployment and maintenance plan: responsible roles, data refresh, communications, power, calibration, inspection, software hosting, failure handling and operating costs.
- Provide a low-cost bill of materials and lifecycle assumptions for any proposed sensor deployment. Do not imply that hardware has been tested when it has not.

**Acceptance:** distinguish demonstrated software capability from proposed deployment and unverified service assumptions.

## What is not a priority gate by itself

- Additional census downloads that do not improve the study-area population crosswalk or the disruption-impact calculation.
- More standalone dashboards that do not feed the common scenario record.
- Synthetic hardware demonstrations presented as real validation.
- A field visit: the current work plan is remote-only. Where a fact requires site inspection, retain it as unverified and document the resulting limitation.

## Submission-readiness rule

Do not declare the project complete merely because CI passes or the prototype renders. Submission readiness requires a stable deployed demonstration, passing software and data-integrity checks, one coherent scenario-to-access workflow, a defensible feasibility section, and explicit disclosure of all remaining real-world validation limits.
