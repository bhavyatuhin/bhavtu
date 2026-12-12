# Final-day submission scorecard — WFEO 2027 Challenge 4

**Review date:** 13 December 2026  
**Repository revision reviewed:** evidence branch `evidence/savar-lged-maintenance-notice`; population evidence is maintained separately on PR #104. These validation branches remain open and are not represented as merged into main.  
**Purpose:** distinguish demonstrated strengths from submission blockers; this is not a claim that the entry is complete.

## Executive judgement

R-ACCESS has a stronger-than-typical digital engineering prototype and a substantial reproducible GIS/network analysis. Its most defensible differentiator is the chain from location-specific hazard evidence, through explicit human verification, to population-weighted essential-service access consequences under a hypothetical road disruption.

The main award risk is **proof and presentation**, not missing software volume. The repository is unusually careful about uncertainty, but the judges must be able to see one coherent, working, useful result in five minutes. Do not try to present every pipeline or both case studies at equal depth.

## Score against the published Challenge 4 criteria

The published weights are Innovation 15%, Engineering Design 20%, Feasibility 20%, Affordability/Sustainability 15%, Inclusion/Scalability/Impact 20%, and Prototype/Demonstration 10%. Source: https://worldengineeringday.net/hackathon/2027-challenge-4/

| Criterion | Current evidence | Remaining weakness | Last-day action |
|---|---|---|---|
| Innovation & creativity (15%) | Human-verified alert-to-action chain; network recomputation; two contrasting study contexts | Novelty is buried under many GIS audits and features | Lead with the key idea: an alert never closes a road; a verified disruption triggers an auditable access-impact assessment |
| Engineering design & technical quality (20%) | Directed road graphs, topology QA, population weighting, scenario exports, fail-closed alert states, API and browser workflows | Physical sensor is a proposal, not a tested device; some evidence layers are proxies | Show architecture and one actual live prototype run; label synthetic and hypothetical inputs on screen |
| Feasibility & implementation (20%) | Component-level BOM, indicative cost, deployment/maintenance discussion, staged pilot | No physical device inspection or measured power budget; remote software fail-safe checks only; authority partnership and calibrated thresholds remain future-pilot requirements | Present a modest one-site pilot plan with explicit commissioning/maintenance gates; do not imply procurement-ready design |
| Affordability & sustainability (15%) | Indicative hardware subtotal around ₹5,716; planning range ₹7,216–₹8,716 excluding installation and other costs | Desktop listing estimates, not supplier quotations or total lifecycle cost | State exactly what the estimate excludes and how modular repair/replacement works |
| Inclusion, scalability & impact (20%) | Focus on healthcare access; modelled population-weighted analysis; local-language/multi-channel design intent | Four selected healthcare features now have remote cross-source identity/location matches; live operation, public access and current capacity remain unobserved; no beneficiary interviews or measured outcomes | Explain who benefits and how non-smartphone users are included; state that impact is a target, not measured |
| Prototype & demonstration (10%) | Operator-reviewed backend scenario; exact removed OSM segment identities; facility routes and population-weighted access computed on the same closure graph; backend route geometry on the shared map; downloadable decision record; synthetic alert state machine | Vercel production deployment remains rate-limited, but Vercel marked two branch previews Ready: PR #103 at 12 December 2026 18:26 UTC (https://wfeo-git-evidence-savar-lged-maintenan-0d2621-tuhin-s-projects1.vercel.app) and PR #104 at 18:50 UTC (https://wfeo-git-population-verified-bhayli-ce-b1cd60-tuhin-s-projects1.vercel.app). Both are previews, not production. The PR #103 preview was built for the current application/evidence branch; the PR #104 preview confirms the population branch deployment. Neither preview's API/scenario flow has been independently clean-browser tested in this audit. No live sensor or authority feed | Keep Vercel as the deployment target. Use the Ready PR preview for recording only after confirming it matches the latest PR head and that /api/health, /api/network/scenarios and the Savar scenario work in a clean browser. Do not label a PR preview as production. After the production build quota resets, verify the latest main deployment. Show closure identity MATCH, same-scenario population impact and map routes, export the decision record, and show stale/outage -> UNKNOWN |

## Strongest defensible results to foreground

- Savar 2025 WorldPop modelled demand is approximately 362,680; Bhayli is approximately 73,124. These are gridded model estimates, not census counts.
- In the free-flow directed OSM network baseline, 99.98% of Savar and 99.62% of Bhayli modelled population weight can reach at least one mapped healthcare feature. The associated modelled mean nearest-care times (1.49 and 1.78 minutes) are routing outputs under assumed speeds, **not observed journeys or emergency response times**.
- Edge-disjoint route analysis finds 21.2% of Savar and 47.6% of Bhayli reachable population weight has only one edge-disjoint route. This is topological redundancy, not proof that alternate routes survive the same flood.
- Savar's reported 6 October 2023 N5 incident supports waterlogging-related vehicle disruption near a named landmark. The mapped point is a landmark proxy; the selected road-edge removal is hypothetical. In that scenario, 30 of 95 mapped healthcare routes become longer, median detour 322.77 m, and none become newly unreachable.
- Bhayli's mapped-ford removal is also hypothetical: ten healthcare destinations remain reachable and routes lengthen. It is not evidence that the ford flooded or was closed.
- The Bhayli terrain-derived catchments are highly sensitive to depression-filling assumptions. This is useful evidence that the current DEM is a screening tool, not a validated watershed model.

Keep these numbers attached to their study area, data vintage, network version and scenario assumptions. Do not combine the two populations into a single total or call modelled reachability observed access.

### Completed twenty-link stress test

The 20-link workflow completed successfully and the JSON/CSV/GeoJSON outputs were independently checked for unique link identities and arithmetic consistency. Each of twenty links was removed separately in each study; five interventions were compared against the same twenty-link set per study.

- **Savar:** the sum of access-loss penalties across twenty independent tests is 572,341.5 person-minutes; none of the twenty individual removals makes additional modelled population unreachable. The largest single-link loss is 124,560.5 person-minutes.
- **Bhayli:** the corresponding sum is 103,921.6 person-minutes; the sum of newly unreachable population weights across the independent tests is 1,157.9, with a maximum single-link impact of 227.4. The highest-consequence tested link is OSM segment key `918117101:8527105016:11841007739:13782`.
- These are independent counterfactual removals. The sums are not simultaneous-failure forecasts and the population sums are not unique people affected. The outputs and independent audit are in workflow run [49001251801](https://github.com/bhavyatuhin/wfeo/actions/runs/49001251801), artifact 16629242930, and `data/validation/twenty_link_analysis_output_validation_2026-12-12.json`.


## Critical submission blockers — do not confuse with code tasks

1. **Vercel deployment and final video:** production builds are rate-limited (`api-deployments-free-per-day`), but Vercel marked the PR #103 preview Ready at 12 December 2026, 17:06 UTC. The preview is `https://wfeo-git-evidence-savar-lged-maintenan-0d2621-tuhin-s-projects1.vercel.app`. It is a branch preview, not the production deployment, and API/scenario behaviour has not yet been independently verified there. Check it against the latest PR head, then test `/api/health`, `/api/network/scenarios`, and the Savar scenario in a clean browser before recording. If the preview is stale or the API fails, use the documented local runbook rather than claiming a live deployment. Keep Vercel as the target; no platform migration is needed. CI is not a video demonstration.
2. **Written submission and video consistency:** the current draft must match the final screen recording, current result tables and exact prototype capabilities.
3. **Team/Zealous fields:** verify the registered team has 3–5 members and an eligible engineering-student/young-engineer lead. Check every required name, role and declaration. If any member is under 18, confirm the required parent/guardian consent is handled through the official process.
4. **Team photo and media rights:** use the real team photo and original/licensed visuals/audio. No fabricated endorsements, field photos or user testimonials.
5. **Actual submission:** verify the Zealous confirmation/receipt. A repository commit, merged PR, or successful deployment is not a submitted competition entry.

The official page lists the deadline as **12 December 2026, 23:59 UTC** (13 December 2026, 05:59 Bangladesh time). Confirm the live Zealous form's deadline and timezone before relying on this conversion.

## Scientific limitations that cannot honestly be repaired overnight

- No event-scale Sentinel-1 flood classification; no event-date image for Savar and no suitable dated event anchor for the Bhayli TP-3/TP-4 report.
- No current Savar LGED section-level condition export, OSM-to-LGED road geometry crosswalk, surveyed flood depth, flood-time road passability observation, drain/culvert invert survey, calibrated hydraulic model, or measured water-level time series. Historical 2017 road inventories, 2022 scheme records and 2026 tender notices establish asset/work history only, not current pavement condition.
- No live sensor-to-routing connection; the monitor uses synthetic/manual readings and session-only state. Remote software tests cover stale input, feed outage and corrupt-payload UNKNOWN states. Physical device validation is out of scope; hardware observation count correctly remains zero and is not represented as a completed bench test.
- The four healthcare features used by the current scenarios have remote cross-source identity/location matches (4/4). This is not a complete health-facility census or field verification. Current operating status and public access remain unknown; Savar's 50 beds are a DGHS registry-reported figure only.
- The official Bhayli Ward 26 Census 2011 workbook was acquired and its unique row verified: 1,929 households and 8,750 people (4,553 male; 4,197 female). Its Ward 26 boundary is not matched to the project study circle. Savar's 12 union-level 2022 records remain partial and do not establish a complete Savar population benchmark.
- Study circles are project-defined analytical extents, not official municipal boundaries.

Do not attempt to erase these gaps with stronger wording, synthetic observations, guessed population values, or visualisations that look like measurements.

## Recommended five-minute narrative

1. **Problem (30 s):** a short water-related road disruption can damage access to essential services.
2. **Core innovation (30 s):** R-ACCESS separates sensor advisory, human verification and authorised road action.
3. **Engineering chain (60 s):** synthetic advisory -> data-quality/freshness checks -> UNKNOWN on stale/outage -> remote human review of a hypothetical closure -> backend recomputation -> same-closure population access impact.
4. **One strongest case (75 s):** Savar N5 reported incident, location-proxy caveat, reproducible hypothetical route impact. Use Bhayli as a short transferability comparison, not an equally validated second flood case.
5. **Live prototype (75 s):** run the Savar backend scenario, show exact removed segment identity, shared-map alternative routes, facility matrix and population impact from the same closure graph, export the incident decision record; then show synthetic monitor's UNKNOWN failure state.
6. **Feasibility and close (30 s):** indicative hardware cost, one-site pilot gates, who benefits, and what must be validated next.

## Final acceptance gate

The entry is ready to submit only when all are true:

- [ ] Final English written submission is the actual file uploaded.
- [ ] Final video is no longer than five minutes, plays correctly, and shows the real prototype.
- [ ] Synthetic-data and hypothetical-closure labels remain visible/audible.
- [ ] A successful backend Savar or Bhayli scenario is shown on the deployed application.
- [ ] The removed-segment identity matches between facility routing and population-impact calculations.
- [ ] Shared map, facility matrix and same-scenario population impacts are visible.
- [ ] Incident decision record export is shown.
- [ ] Stale reading, corrupt payload and feed outage all produce UNKNOWN.
- [ ] Team photo, member details, eligibility and required consent are complete.
- [ ] All Zealous fields are complete and a submission receipt is saved.

**Priority rule:** if time is short, finish the real demo/video and the official submission first. More repository validators will not compensate for a missing video or an unsubmitted entry.

## Predictive forecasting status — 13 December 2026

**Status: not implemented; do not claim flood prediction.** The current product performs deterministic, operator-selected hypothetical road-closure and water-depth stress scenarios. Its synthetic water-level input classifies illustrative threshold states (UNKNOWN/NORMAL/WATCH/WARNING); it does not estimate future water levels, flood probability, time-to-inundation, or a future road-closure likelihood. The fixed Savar N5 and Bhayli ford server scenarios are not inferred from sensor inputs.

A defensible predictive model is blocked by the absence of a time-aligned, quality-controlled local training/validation dataset combining rainfall, observed water levels, surveyed flood extent or road passability, and timestamps/location. No predictive accuracy, lead time, probability calibration or event forecast has been measured. The correct submission claim is **scenario-based resilience analysis and fail-safe advisory workflow**, not predictive flood forecasting.

**Future evidence gate:** acquire timestamped historical rainfall and water-level series plus independent event/road-passability labels; define forecast horizon and spatial unit; use time-separated training/validation/test periods; compare against simple baselines; report false alarms, missed events, calibration and uncertainty; only then expose a forecast with provenance and a clear confidence range. Until that gate passes, keep the forecast capability marked not available.
