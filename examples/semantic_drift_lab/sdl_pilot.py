#!/usr/bin/env python3
"""SDL-OOA-VT v1 pilot. Synthetic validation + live GOV.UK collector.
Real-world drift remains NOT_MEASURED; synthetic tests validate math only."""
import hashlib, json, re, sys, urllib.parse, urllib.request
from datetime import datetime, timezone
import numpy as np

rng = np.random.default_rng(42)

def sha(b): return hashlib.sha256(b).hexdigest()
def jsd(p, q):
    p, q = np.asarray(p, float), np.asarray(q, float)
    p, q = p / p.sum(), q / q.sum(); m = 0.5 * (p + q)
    f = lambda a, b: np.sum([x * np.log2(x / y) for x, y in zip(a, b) if x > 0])
    return float(0.5 * f(p, m) + 0.5 * f(q, m))

# --- Test 1: Semantic Conservation — sense shift at constant frequency ---
def sense_test(p_a, p_b, n=400, reps=2000):
    a = rng.multinomial(n, p_a); b = rng.multinomial(n, p_b)
    obs = jsd(a, b)
    pooled = np.concatenate([np.repeat(i, a[i] + b[i]) for i in range(len(a))])
    null = []
    for _ in range(reps):
        rng.shuffle(pooled)
        null.append(jsd(np.bincount(pooled[:n], minlength=len(a)),
                        np.bincount(pooled[n:], minlength=len(a))))
    return obs, float(np.mean(np.array(null) >= obs)), float(np.quantile(null, .95))

shift = sense_test([.8, .1, .1], [.2, .7, .1])   # "must": legal -> persuasion
control = sense_test([.8, .1, .1], [.8, .1, .1]) # no shift

# --- Test 2: VT translation — learn A->B map, held-out vs baselines ---
d, n = 32, 240
A = rng.normal(size=(n, d)); A /= np.linalg.norm(A, axis=1, keepdims=True)
R, _ = np.linalg.qr(rng.normal(size=(d, d)))
B = A @ R + 0.3 + rng.normal(scale=.05, size=(n, d))
tr, te = slice(0, 180), slice(180, None)
def mse(pred, true): return float(np.mean((pred - true) ** 2))
identity = mse(A[te], B[te])
mean_shift = mse(A[te] + (B[tr] - A[tr]).mean(0), B[te])
X = np.hstack([A[tr], np.ones((180, 1))])
W = np.linalg.solve(X.T @ X + 1.0 * np.eye(d + 1), X.T @ B[tr])
ridge = mse(np.hstack([A[te], np.ones((60, 1))]) @ W, B[te])
perm = rng.permutation(180)
Xs = np.hstack([A[tr][perm], np.ones((180, 1))])
Ws = np.linalg.solve(Xs.T @ Xs + 1.0 * np.eye(d + 1), Xs.T @ B[tr])
shuffled = mse(np.hstack([A[te], np.ones((60, 1))]) @ Ws, B[te])

# --- Live collector: GOV.UK Search + Content API, hash-chained manifest ---
def getj(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'SDL-OOA-VT-pilot/0.1'})
    with urllib.request.urlopen(req, timeout=25) as r:
        raw = r.read(); return json.loads(raw), raw

manifest, prev = [], '0' * 64
if '--collect' in sys.argv:
    q = urllib.parse.urlencode({'count': '10', 'order': '-public_timestamp',
        'filter_public_timestamp': 'from:2026-12-14,to:2026-12-16',
        'filter_organisations': 'ministry-of-justice',
        'fields': 'title,link,public_timestamp,format'})
    search, _ = getj('https://www.gov.uk/api/search.json?' + q)
    for r in search['results'][:10]:
        doc, raw = getj('https://www.gov.uk/api/content' + r['link'])
        body = (doc.get('details') or {}).get('body', '') or ''
        text = re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', body)).strip().lower()
        entry = {'title': doc.get('title'), 'url': 'https://www.gov.uk' + r['link'],
            'content_id': doc.get('content_id'),
            'published_at': doc.get('first_published_at'),
            'updated_at': doc.get('public_updated_at'),
            'retrieved_at': datetime.now(timezone.utc).isoformat(),
            'raw_hash': sha(raw), 'normalized_hash': sha(text.encode()),
            'body_chars': len(text), 'prev_hash': prev}
        entry['entry_hash'] = sha(json.dumps(entry, sort_keys=True,
            separators=(',', ':')).encode())
        prev = entry['entry_hash']; manifest.append(entry)

result = {
 'status': 'synthetic pipeline validation; real drift NOT_MEASURED',
 'sense_shift_constant_frequency': {'jsd': shift[0], 'null_p': shift[1], 'null_95': shift[2]},
 'sense_no_shift_control': {'jsd': control[0], 'null_p': control[1], 'null_95': control[2]},
 'vt_translation_heldout_mse': {'identity': identity, 'mean_shift': mean_shift,
   'affine_ridge': ridge, 'shuffled_ridge': shuffled,
   'gain_ridge_vs_identity': 1 - ridge / identity,
   'gain_ridge_vs_mean_shift': 1 - ridge / mean_shift},
 'collected_documents': len(manifest), 'manifest': manifest}
print(json.dumps(result, indent=2))
