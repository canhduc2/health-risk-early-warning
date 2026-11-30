import json
import os
import argparse
from collections import Counter
from pathlib import Path
import sys

parser = argparse.ArgumentParser(description='Run the AI4I27 equal-weight sensitivity control.')
parser.add_argument('--output', type=Path, default=Path('weight_review.json'))
output = parser.parse_args().output.resolve()
ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
sys.path.insert(0, str(ROOT))
os.environ['OMP_NUM_THREADS']='2'
from scripts.run_weight_sensitivity import augment_from_nhanes
import sklearn
if sklearn.__version__ != '1.8.0':
    raise RuntimeError('Use scikit-learn 1.8.0 with the saved risk model.')
from src.config import Config
from src.core.pipeline import assess_patient
from src.tier3_risk.scoring import RiskScorer

patients = augment_from_nhanes(150)
assert len(patients) == 150
results = {}
for label, weights in [('configured', None), ('equal', dict.fromkeys(('stat','knowledge','ml','trend'),0.25))]:
    cfg=Config()
    if weights is not None: cfg.risk_weights = weights
    scorer=RiskScorer(cfg)
    results[label] = [assess_patient(f.copy(),cfg,scorer) for f in patients.values()]
base, equal = results.values()
assert all(a['ml_score'] is not None and a['ml_score'] == b['ml_score'] for a,b in zip(base,equal))
summary = {'n':len(patients),'distribution': {k:dict(Counter(r['risk_level'] for r in rs)) for k,rs in results.items()},'transitions':dict(Counter(a['risk_level']+' → '+b['risk_level'] for a,b in zip(base,equal) if a['risk_level'] != b['risk_level'])),'agreement':sum(a['risk_level']==b['risk_level'] for a,b in zip(base,equal)), 'mean_abs_delta':sum(abs(a['risk_score']-b['risk_score']) for a,b in zip(base,equal))/len(base)}
print(summary)
output.write_text(json.dumps(summary, ensure_ascii=False), encoding='utf-8')
