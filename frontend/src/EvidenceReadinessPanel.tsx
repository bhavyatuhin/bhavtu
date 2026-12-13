import { useEffect, useState } from 'react';

const RAW = 'https://raw.githubusercontent.com/bhavyatuhin/wfeo/main/';

type AuditRow = Record<string, string>;
type PopulationAudit = {
  report_date: string;
  overall_status: string;
  validation_gates: Record<string, string>;
  worldpop_2025_circle_sums: {
    savar_raster_fraction_sum: number;
    bhayli_raster_fraction_sum: number;
    interpretation: string;
  };
};
type HardwareAudit = {
  report_date: string;
  overall_status: string;
  software_fail_safe: { status: string; scenarios: Array<{ input_quality_state: string; expected_state: string }> };
  physical_hardware: { status: string; observation_count: number; excluded_items: string[] };
};

function parseCsv(source: string): AuditRow[] {
  const rows: string[][] = [];
  let row: string[] = [];
  let field = '';
  let quoted = false;
  for (let i = 0; i < source.length; i += 1) {
    const char = source[i];
    if (char === '"') {
      if (quoted && source[i + 1] === '"') { field += '"'; i += 1; }
      else quoted = !quoted;
    } else if (char === ',' && !quoted) {
      row.push(field); field = '';
    } else if ((char === '\n' || char === '\r') && !quoted) {
      if (char === '\r' && source[i + 1] === '\n') i += 1;
      row.push(field); field = '';
      if (row.some((value) => value.length > 0)) rows.push(row);
      row = [];
    } else {
      field += char;
    }
  }
  if (field.length || row.length) { row.push(field); rows.push(row); }
  const headers = rows.shift() ?? [];
  return rows.map((values) => Object.fromEntries(headers.map((header, index) => [header, values[index] ?? ''])));
}

function countLabel(value: number) {
  return value.toLocaleString();
}

export default function EvidenceReadinessPanel({ studyId }: { studyId: 'savar' | 'bhayli' }) {
  const [data, setData] = useState<{
    roads: AuditRow[];
    facilities: AuditRow[];
    population: PopulationAudit;
    hardware: HardwareAudit;
  } | null>(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let cancelled = false;
    Promise.all([
      fetch(RAW + 'data/validation/road_condition_source_register.csv').then((response) => {
        if (!response.ok) throw new Error('Road evidence register unavailable.');
        return response.text();
      }),
      fetch(RAW + 'data/validation/healthcare_facility_verification.csv').then((response) => {
        if (!response.ok) throw new Error('Healthcare verification register unavailable.');
        return response.text();
      }),
      fetch(RAW + 'data/validation/population_remote_validation_2026-12-13.json').then((response) => {
        if (!response.ok) throw new Error('Population validation report unavailable.');
        return response.json() as Promise<PopulationAudit>;
      }),
      fetch(RAW + 'data/validation/remote_hardware_validation_scope_2026-12-13.json').then((response) => {
        if (!response.ok) throw new Error('Hardware validation report unavailable.');
        return response.json() as Promise<HardwareAudit>;
      }),
    ]).then(([roadCsv, facilityCsv, population, hardware]) => {
      if (!cancelled) setData({
        roads: parseCsv(roadCsv).filter((row) => row.study_id === studyId),
        facilities: parseCsv(facilityCsv).filter((row) => row.study_id === studyId),
        population,
        hardware,
      });
    }).catch((reason: unknown) => {
      if (!cancelled) setError(reason instanceof Error ? reason.message : 'Evidence readiness reports unavailable.');
    }).finally(() => {
      if (!cancelled) setLoading(false);
    });
    return () => { cancelled = true; };
  }, [studyId]);

  if (loading) return <section className="network-card evidence-readiness-panel" aria-label="Evidence readiness by domain"><p className="network-muted">Loading road, healthcare, population and hardware validation registers…</p></section>;
  if (error || !data) return <section className="network-card evidence-readiness-panel" aria-label="Evidence readiness by domain"><p className="network-muted">{error || 'Evidence readiness data unavailable.'}</p></section>;

  const confirmedFacilities = data.facilities.filter((row) => row.match_decision === 'confirmed_match').length;
  const unknownOperations = data.facilities.filter((row) => row.observed_operating_status === 'unknown').length;
  const circlePopulation = studyId === 'savar'
    ? data.population.worldpop_2025_circle_sums.savar_raster_fraction_sum
    : data.population.worldpop_2025_circle_sums.bhayli_raster_fraction_sum;
  const populationBoundaryStatus = data.population.validation_gates.project_circle_admin_boundary_crosswalk;
  const hardwareStatus = data.hardware.physical_hardware.status;

  return (
    <section className="network-card evidence-readiness-panel" aria-label="Evidence readiness by domain">
      <div className="network-card-title">
        <div><span>VALIDATION GATES · {data.hardware.report_date}</span><h3>Evidence readiness by domain</h3></div>
        <small>Remote audit · field verification remains separate</small>
      </div>
      <div className="evidence-readiness-grid">
        <article>
          <span>ROAD CONDITION</span>
          <strong>Not yet acquired</strong>
          <p>{data.roads.length} source leads recorded for this study. Current section-level pavement condition, complete geometry crosswalk and flood-time passability are not verified.</p>
        </article>
        <article>
          <span>HEALTHCARE FACILITIES</span>
          <strong>{confirmedFacilities}/{data.facilities.length} remote matches</strong>
          <p>{unknownOperations} record(s) still have unknown observed operating status. Identity/location corroboration does not establish current opening, public access, staffing or usable capacity.</p>
        </article>
        <article>
          <span>POPULATION</span>
          <strong>{populationBoundaryStatus.replace(/_/g, ' ')}</strong>
          <p>WorldPop 2025 modelled circle-weight sum: {countLabel(Math.round(circlePopulation))}. No total is assigned from an administrative census to the project circle; census-to-grid calibration has not been performed.</p>
        </article>
        <article>
          <span>PHYSICAL HARDWARE</span>
          <strong>{hardwareStatus.replace(/_/g, ' ')}</strong>
          <p>{data.hardware.software_fail_safe.scenarios.length} synthetic fail-safe cases are covered by software tests. Physical observations: {data.hardware.physical_hardware.observation_count}. Calibration, power, radio, enclosure and commissioning are not certified.</p>
        </article>
      </div>
      <p className="network-method">Interpretation: these are evidence gates, not feature-completion badges. Remote source matches, modelled population weights and synthetic software tests must not be presented as field-verified conditions.</p>
    </section>
  );
}
