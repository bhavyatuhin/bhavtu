# R-ACCESS — Prototype demonstration runbook

Use this runbook to prepare a clean, repeatable five-minute recording. The two network-analysis paths and the synthetic monitoring demonstration are separate; do not present the synthetic readings as inputs to either routing engine.

## 1. Preflight

**Recording deployment fallback:** production Vercel builds are currently rate-limited. A Vercel PR #103 preview was marked Ready at 17:06 UTC on 12 December 2026: https://wfeo-git-evidence-savar-lged-maintenan-0d2621-tuhin-s-projects1.vercel.app. This is a branch preview, not production, and may become stale when the PR changes. Before recording, confirm it corresponds to the latest PR head, then check `/api/health`, `/api/network/scenarios`, and run the Savar scenario in a clean browser. If any check fails, use the local preflight below; do not present a broken preview as a working demo.

1. Use a clean browser window and a stable internet connection.
2. From the repository root, hydrate the data and install dependencies:
   ```bash
   git lfs install
   git lfs pull
   make setup
   ```
3. Open two terminal windows. Run `make backend` in the first and `make frontend` in the second.
4. Confirm the API health endpoint responds at `http://localhost:8000/api/health`.
5. Open the frontend at `http://localhost:5173`.
6. If the API is hosted separately, set `VITE_API_URL` for the frontend build and include the exact frontend origin in the backend `CORS_ORIGINS` allowlist.
7. In a clean browser, confirm both Savar and Bhayli study data load. Do not start recording until the map, Network Analysis workspace and Operations panel are ready.

## 2. Demonstrate the synthetic monitoring state machine

1. Keep the **DEMONSTRATION MODE · SYNTHETIC INPUTS** banner visible.
2. In the water-level input control, set the test value to 50 cm.
3. Select **Add synthetic sample** three times. The state should move from UNKNOWN to WARNING under the illustrative 30 cm watch / 45 cm warning thresholds.
4. Select **Acknowledge advisory**, then **Confirm scenario assumption**. Explain that this is remote human review of a fixed hypothetical closure, not a site inspection or road-status confirmation.
5. Select **Simulate stale reading** or **Simulate feed outage**. The state must return to UNKNOWN, and any prior scenario result/map overlay must be invalidated. Add a fresh sample to restore the test alert state before continuing.
6. State explicitly that readings and thresholds are synthetic/uncalibrated; the selected closure is not inferred from them; and no live sensor, site inspection, road closure or public warning is connected.

## 3. Demonstrate browser-side network recomputation

1. Open the Network Analysis workspace for one study area.
2. Search the screened road candidates by name, highway class, OSM way ID or endpoint-node pair.
3. Select one or more road links as a **hypothetical** closure.
4. Show the recalculated route map, facility accessibility matrix and intervention ranking.
5. Search/filter the facility matrix. Show the before/after distances and any newly disconnected or detoured destinations.
6. Export the active scenario JSON and facility CSV. The JSON is schema version 4 and includes the deterministic ranking rule and model limitations.

## 4. Demonstrate independent backend recomputation

1. Complete the synthetic advisory and remote scenario-assumption review steps above.
2. Select **Run Savar N5 server scenario**. Wait for the backend response. The panel should show graph diagnostics, the fixed closure assumption, exact removed segment IDs, origin snap basis, both facility-route directions and population-weighted access impacts.
3. Confirm the UI displays **Closure identity: MATCH**. In the downloaded decision record, verify `population_closure_identity_matches` is `true`; this is the guard that facility routes and population impacts use the exact same removed OSM segment keys. Show modelled population total, baseline and disrupted reachable population, newly unreachable population, longer-route population and weighted network distances. Keep the WorldPop source/year and limitations visible.
4. The Savar reference scenario is a hypothetical removal of one 111.08 m one-way OSM segment. Its existing facility-route reference result is 95 mapped healthcare features reachable, 30 routes longer and a 322.77 m median detour among affected routes. Population-impact values must be read from the current backend response; do not reuse a separate browser-side closure result or describe the removal as an observed event.
5. Show the returned route geometry on the shared map, then search the facility matrix. Use **Download facility impact CSV**, **Download full server JSON** and **Download incident decision record**. The decision record should include synthetic provenance, remote review state, exact scenario outputs and limitations.
6. If demonstrating Bhayli instead, use **Run Bhayli ford server scenario** and report only values returned by that response. The mapped ford is a hypothetical scenario assumption, not proof of a flooded crossing.

## 5. Failure handling

- If the API is unavailable or inputs are missing, show the visible error. Do not replace it with copied or archived results.
- If the API is slow, wait for the request or stop and retry after checking the service. Do not edit the UI to hide the failure.
- If the map data fails to load, do not record a fabricated or partial success state.
- Do not call the server reference scenario a live sensor response. It is an on-demand recomputation of a fixed, versioned hypothetical scenario.

## 6. Claims to keep out of the recording

- No live sensor is connected.
- Thresholds are illustrative and not locally calibrated.
- The monitoring log is session-only, not a persistent operational audit record.
- The remote scenario-assumption review is not a field inspection or independent verification.
- No road closure or reopening is authorised or changed by the prototype.
- Terrain-derived screening does not prove inundation, hydraulic connectivity or road passability.
- Network distances are not emergency-vehicle travel times.
- The backend's population-weighted result is a modelled estimate using WorldPop cells and mapped healthcare features, not a census count or observed access outcome.
- No field validation, deployment performance, lives saved or avoided losses are claimed.

## Recording acceptance checklist

- [ ] Clean browser; both study areas load.
- [ ] Synthetic banner remains visible during monitoring demonstration.
- [ ] WARNING and outage → UNKNOWN transitions are shown.
- [ ] Browser-side road selection visibly recalculates route/facility impacts.
- [ ] Facility matrix search/filter works.
- [ ] Server-side Savar or Bhayli scenario returns a fresh response.
- [ ] UI displays **Closure identity: MATCH**, and the decision record contains `population_closure_identity_matches: true`.
- [ ] Exact removed OSM segment identities and route geometry are visible.
- [ ] Shared map shows backend-computed baseline/alternative routes.
- [ ] JSON and CSV exports download and open.
- [ ] All scenario assumptions and limitations are stated.
- [ ] Final video is no longer than five minutes.

## 7. Prediction versus scenario analysis

Do not demonstrate or describe the current prototype as a flood forecast. The monitoring panel classifies synthetic sample values against illustrative thresholds; the network engine recomputes deterministic consequences for a selected hypothetical closure/depth assumption. Neither predicts future rainfall, water level, flood probability, inundation timing or road closure.

If asked where the prediction is, state: “This submission demonstrates scenario-based disruption analysis and an auditable fail-safe workflow. A calibrated flood forecast is not yet available because we do not have a suitable time-stamped local rainfall/water-level and independently observed event dataset. We do not present a fabricated prediction.”

A forecast may be added only after a time-based independent validation dataset, explicit forecast horizon, baseline comparison and held-out event evaluation are available. Do not use the same events to tune and validate the model.
