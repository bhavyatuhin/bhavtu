import { useEffect, useState } from 'react';

type Props = { studyId: string; date: string };
type Asset = { href?: string; type?: string; title?: string; roles?: string[] };
type GfmItem = {
  id: string;
  properties?: { datetime?: string; anomaly_detected?: boolean; flooded_pixels?: number };
  assets?: Record<string, Asset>;
};
type Evidence = { item: GfmItem; preview?: Asset; floodAsset?: Asset };

const AOI: Record<string, string> = {
  savar: '90.15,23.75,90.35,23.90',
  bhayli: '73.10,22.20,73.30,22.40',
};

export default function GfmCatalogEvidence({ studyId, date }: Props) {
  const [evidence, setEvidence] = useState<Evidence | null>(null);
  const [state, setState] = useState<'loading' | 'ready' | 'empty' | 'error'>('loading');
  const [message, setMessage] = useState('');

  useEffect(() => {
    const bbox = AOI[studyId];
    if (!bbox || !date) {
      setEvidence(null);
      setState('empty');
      return;
    }
    const controller = new AbortController();
    setState('loading');
    setMessage('');
    setEvidence(null);
    const selected = new Date(`${date}T00:00:00Z`);
    const start = new Date(selected.getTime() - 3 * 86400000).toISOString();
    const end = new Date(selected.getTime() + 3 * 86400000).toISOString();
    const url = new URL('https://stac.eodc.eu/api/v1/search');
    url.searchParams.set('collections', 'GFM');
    url.searchParams.set('bbox', bbox);
    url.searchParams.set('datetime', `${start}/${end}`);
    url.searchParams.set('limit', '100');

    fetch(url, { signal: controller.signal })
      .then(async (response) => {
        if (!response.ok) throw new Error(`GFM catalogue returned HTTP ${response.status}`);
        return response.json();
      })
      .then((result: { features?: GfmItem[] }) => {
        const candidates = (result.features ?? [])
          .filter((item) => item.assets?.ensemble_flood_extent?.href)
          .sort((a, b) => Number(b.properties?.flooded_pixels ?? 0) - Number(a.properties?.flooded_pixels ?? 0));
        const item = candidates[0];
        if (!item) {
          setState('empty');
          setMessage('No GFM ensemble flood-extent scene was returned for this area and date window.');
          return;
        }
        const assets = Object.entries(item.assets ?? {});
        const previewEntry = assets.find(([key, asset]) =>
          /preview|rendered|quicklook/i.test(key) && /^image\//i.test(asset.type ?? ''),
        );
        setEvidence({
          item,
          preview: previewEntry?.[1],
          floodAsset: item.assets?.ensemble_flood_extent,
        });
        setState('ready');
      })
      .catch((error: unknown) => {
        if (controller.signal.aborted) return;
        setState('error');
        setMessage(error instanceof Error ? error.message : 'GFM catalogue request failed.');
      });

    return () => controller.abort();
  }, [studyId, date]);

  return (
    <div className="gfm-catalog-evidence" aria-live="polite">
      <div className="row-between">
        <strong>Independent GFM catalogue evidence</strong>
        <span className={`mini-status ${state}`}>{state === 'ready' ? 'Scene found' : state === 'loading' ? 'Searching' : state === 'empty' ? 'No scene' : 'Unavailable'}</span>
      </div>
      {state === 'loading' && <p className="note">Searching the official Copernicus GFM STAC catalogue around {date}…</p>}
      {state === 'empty' && <p className="note">{message}</p>}
      {state === 'error' && <p className="note note-bad">{message}</p>}
      {state === 'ready' && evidence && (
        <>
          <p className="note">
            {evidence.item.properties?.datetime ?? 'Acquisition date unavailable'} · {Number(evidence.item.properties?.flooded_pixels ?? 0).toLocaleString()} flooded pixels reported by the GFM catalogue.
            {evidence.item.properties?.anomaly_detected === true ? ' Flood anomaly flagged.' : ' No anomaly flag reported.'}
          </p>
          {evidence.preview?.href ? (
            <a href={evidence.preview.href} target="_blank" rel="noopener noreferrer" className="gfm-preview-link">
              <img src={evidence.preview.href} alt={`Official GFM rendered preview for ${evidence.item.id}`} loading="lazy" />
              <span>Open original GFM preview ↗</span>
            </a>
          ) : (
            <p className="note">No rendered preview asset was published for this scene; the original flood-extent raster is available below.</p>
          )}
          {evidence.floodAsset?.href && (
            <a href={evidence.floodAsset.href} target="_blank" rel="noopener noreferrer">Open original ensemble flood-extent raster ↗</a>
          )}
          <p className="note">This catalogue scene is independent source evidence, not a locally surveyed flood boundary. The preview is not a georeferenced map overlay. Confirm the scene footprint and interpretation before treating it as a study-area flood observation.</p>
        </>
      )}
    </div>
  );
}
