# R-ACCESS — Five-minute presentation script

**Target runtime:** 5:00  
**Language:** English (if recording in another language, add checked English subtitles)  
**Status:** final recording draft; replace screen references only after testing the actual build  
**Non-negotiable:** keep synthetic readings, hypothetical closures, modelled population and unverified facilities explicitly labelled.

| Time | Visual | Narration |
|---|---|---|
| 0:00–0:30 | Opening: Savar and Bhayli study areas, title, road-to-healthcare graphic | “A road does not need to be destroyed to disconnect a community. A short water-related disruption can lengthen journeys to healthcare. R-ACCESS connects hazard evidence, a human-supervised decision and a reproducible assessment of essential-service access.” |
| 0:30–1:00 | Architecture: evidence → advisory → remote review → network recomputation → access impact → decision record | “Our central rule is simple: a sensor alert never closes a road. The system keeps observed, modelled and synthetic evidence separate. It is designed around robustness, redundancy, resourcefulness and rapidity.” |
| 1:00–1:35 | Savar event map and N5 location proxy; Bhayli area-level evidence | “In Savar, a 6 October 2023 report describes waterlogging-related vehicle disruption near an N5 landmark. Our mapped point is a location proxy, not event GPS. In Bhayli, reports identify recurring waterlogging, but not a surveyed road closure. We use these sources to motivate bounded stress tests, not to claim measured flood extents.” |
| 1:35–2:15 | Live browser: synthetic banner, add three 50 cm samples, show WARNING, acknowledge advisory, confirm scenario assumption | “The monitoring interface demonstrates data-quality and human-review logic. These values are synthetic and the thresholds are illustrative. I acknowledge the advisory and remotely review the selected hypothetical disruption. This is not a site inspection, and it does not confirm a real road closure.” |
| 2:15–3:10 | Click Run Savar N5 server scenario; show backend diagnostics, exact closure segment, alternative route geometry on shared map, facility matrix | “Now the backend independently rebuilds the directed road graph and removes the exact configured segment for this stress test. The returned baseline and alternative routes appear on the shared map. The facility matrix shows which mapped healthcare features remain reachable and which routes become longer. The closure is hypothetical, not an observed event.” |
| 3:10–3:45 | Show **Closure identity: MATCH**, same-scenario population access block and JSON decision record with `population_closure_identity_matches: true` | “The important integration is that population-weighted access is recalculated on the very same directed closure graph—not on a different scenario preset. We report modelled population reachable before and after, newly unreachable demand, longer routes and weighted network distances. These are WorldPop model estimates and mapped healthcare features, not census counts or verified service outcomes.” |
| 3:45–4:15 | Show stale input/outage → UNKNOWN and cleared scenario result; optionally brief Bhayli scenario | “If readings become stale or the feed fails, the state becomes UNKNOWN and the previous scenario result is cleared. The Bhayli ford scenario is a second, separate hypothetical case; its mapped ford tag is not proof of a flooded crossing.” |
| 4:15–4:45 | Catchment sensitivity, topology uncertainty and indicative BOM | “We also checked four official LGED Savar procurement notices for planned RCC road and drainage improvements. These identify candidate road assets and future records to reconcile, but they are not as-built certificates or road-condition measurements. Our terrain screening is sensitive to processing assumptions, and mapped road-waterway intersections are not field-verified hydraulic crossings. The two-node hardware concept has an indicative component planning range of about ₹7,200 to ₹8,700 before installation and commissioning; it is not a tested deployment.” |
| 4:45–5:00 | Closing title and four resilience dimensions | “R-ACCESS makes disruption consequences visible, preserves evidence and supports accountable decisions about essential-service access. It is a reproducible proof of concept; field calibration and an authority-supervised pilot remain necessary.” |

## Recording acceptance checklist

- Record the real running application from a clean browser; do not substitute mockups or archived screenshots for live interactions.
- Show the synthetic alert → remote assumption review → backend scenario → shared map → **Closure identity: MATCH** → same-scenario population impact → decision-record export sequence.
- Keep the synthetic-data banner visible; show stale reading and feed outage each changing the state to UNKNOWN.
- Do not imply synthetic readings infer the fixed closure, that remote review is a site inspection, or that backend scenarios are live flood observations.
- Keep the Savar point labelled as a media-location landmark proxy and the road removal labelled hypothetical.
- Keep population figures labelled as modelled WorldPop demand weights and mapped-OSM healthcare reachability.
- Do not imply the mapped healthcare facilities are independently verified or that network distances are observed travel times.
- Do not show false live feeds, false endorsements, simulated field photographs or invented testimonials.
- Use original visuals and properly licensed music/footage only.
- If any speech is not English, include checked English subtitles.
- Time the final exported video to 5:00 or less and watch the complete export before uploading.
- Confirm the final team names/roles and required consent before including introductions or the team photo.
