import json
import os
import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


sys.path.insert(0, str(ROOT))
os.environ['OMP_NUM_THREADS'] = '2'

import numpy as np
import pandas as pd
import sklearn
import lightgbm
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import average_precision_score, roc_auc_score, roc_curve, precision_recall_curve
from sklearn.calibration import calibration_curve
from scripts.run_temporal_validation import FEATURES, fit_model, harrell_c

parser = argparse.ArgumentParser(description='Reproduce the AI4I27 NHANES-LMF analysis.')
parser.add_argument('--output', type=Path, default=Path('lmf_review.json'))
output = parser.parse_args().output.resolve()

frame = pd.read_csv(ROOT / 'data/datasets/nhanes_mortality.csv')
frame = frame.loc[frame.mortstat.notna() & frame.eligstat.eq(1) & frame.age.notna() & frame.systolic_bp.notna()]
train = frame.loc[frame.cycle.eq('2015_2016')]
test = frame.loc[frame.cycle.eq('2017_2018')]
assert not set(train.seqn).intersection(test.seqn) and test.seqn.is_unique
def outcome(f):
    return (f.death_all.eq(1) & f.permth_exm.le(12)).to_numpy(dtype=int)
y0, y = outcome(train), outcome(test)
assert (len(y0), y0.sum(), len(y), y.sum()) == (5048,49,4773,67)
imputer = SimpleImputer(strategy='median').fit(train[FEATURES]); x0, x = imputer.transform(train[FEATURES]), imputer.transform(test[FEATURES])
scale = StandardScaler().fit(x0)
models, predictions = {}, []
for key in ('lr','lgbm'):
    tx, vx = (scale.transform(x0), scale.transform(x)) if key == 'lr' else (x0,x)
    model = fit_model(key, tx, y0)
    models[key] = model.get_params()
    predictions.append(model.predict_proba(vx)[:,1])
def metrics(ix):
    return np.array([[roc_auc_score(y[ix], p[ix]), average_precision_score(y[ix], p[ix])] for p in predictions])
rng = np.random.default_rng(42)
samples=[]
for _ in range(2000):
    ix = rng.integers(0,len(y),len(y))
    if 0 < y[ix].sum() < len(y):
        samples.append(metrics(ix))
samples=np.array(samples)
out={'versions':{'numpy':np.__version__,'pandas':pd.__version__,'sklearn':sklearn.__version__,'lightgbm':lightgbm.__version__},'models':models,'point':metrics(np.arange(len(y))).tolist(),'ci':np.percentile(samples,[2.5,97.5],axis=0).tolist(),'delta_ci':np.percentile(samples[:,0]-samples[:,1],[2.5,97.5],axis=0).tolist(),'n_boot':len(samples),'test_prevalence':float(y.mean()),'train_prevalence':float(y0.mean()),'curves':{}}
follow = test.followup_months.to_numpy(dtype=float, na_value=np.nan)
valid = np.isfinite(follow)
event = test.death_all.to_numpy(dtype=int) == 1
out['survival'] = {'max_test_months':float(follow[valid].max()), 'n_valid':int(valid.sum()), 'n_events_censored_at_60':int((event & (follow>60)).sum()), 'c_index':[harrell_c(np.minimum(follow[valid],60), (event & (follow<=60))[valid], p[valid]) for p in predictions]}
for k,p in zip(('lr','lgbm'),predictions):
    out['curves'][k]={'roc':[a.tolist() for a in roc_curve(y,p)[:2]],'pr':[a.tolist() for a in precision_recall_curve(y,p)[:2]],'calibration':[a.tolist() for a in calibration_curve(y,p,n_bins=5,strategy='quantile')]}
print({k:v for k,v in out.items() if k not in {'curves','models'}})
output.write_text(json.dumps(out), encoding='utf-8')
