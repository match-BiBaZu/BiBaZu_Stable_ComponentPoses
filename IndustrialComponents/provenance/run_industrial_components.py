"""Run and package 100 moving-belt drops per supplied industrial STL."""
from __future__ import annotations

import os
for _key in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_key] = '1'
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from collections import Counter
import csv
from dataclasses import replace
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import time

import yaml
from PyQt6.QtGui import QGuiApplication
from scipy.spatial.transform import Rotation
import numpy as np

from dashas_drop_sim.cli import _config
from dashas_drop_sim.grouping import analyze_groups
from dashas_drop_sim.observed import observations_from_trials
from dashas_drop_sim.pose_image import render_pose_image
from dashas_drop_sim.runner import run_experiment, SETTLED_STATUSES, wilson_interval

WORK = Path(__file__).resolve().parent
ROOT = WORK.parent / 'outputs/industrial-components-20261207'
LIVE = Path('C:/Users/Shieff/Documents/DropSim')
INPUT = LIVE / 'IndustrialWorkpieces_STL'
PARTS = ('Connector', 'MetalBracket', 'WagoConnector')
ALIASES = {'Connector': 'RoundConnector', 'WagoConnector': 'WagoKlemme', 'MetalBracket': 'MetalBracket'}
EXPECTED_COMMIT = 'e890ae90998c17bac7e3a67b6dfaf2deea8047b9'


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n', encoding='utf-8')
    for attempt in range(10):
        try:
            temporary.replace(path)
            return
        except PermissionError:
            time.sleep(.1 * (attempt + 1))
    temporary.replace(path)


def csv_write(path, data, fields=None):
    fields = fields or list(dict.fromkeys(k for row in data for k in row))
    with Path(path).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator='\n', extrasaction='ignore')
        writer.writeheader()
        writer.writerows({k: json.dumps(v, separators=(',', ':')) if isinstance(v, (list, dict)) else v
                         for k, v in row.items()} for row in data)


def jsonl_write(path, data):
    with Path(path).open('w', encoding='utf-8') as stream:
        for row in data:
            stream.write(json.dumps(row, separators=(',', ':'), allow_nan=False) + '\n')


def raw_rows(folder):
    rows = sorted([json.loads(line) for line in (folder / 'trials.jsonl').read_text(encoding='utf-8').splitlines() if line], key=lambda r: r['trial'])
    assert len(rows) == 100 and [r['trial'] for r in rows] == list(range(100))
    assert len({r['seed'] for r in rows}) == 100
    assert all(r.get('stop_observation') is None for r in rows)
    summary = read(folder / 'summary.json')
    assert not summary['cancelled'] and summary['completed_trials'] == 100
    assert dict(Counter(r['status'] for r in rows)) == summary['status_counts']
    return rows


def publish_local(part, cfg, folder, provenance):
    rows = raw_rows(folder)
    manifest = read(folder / 'manifest.json')
    summary = read(folder / 'summary.json')
    raw_hash = sha(folder / 'trials.jsonl')
    observations, annotated = observations_from_trials(cfg.mesh_path, rows, manifest['recognition'])
    analysis = analyze_groups(cfg.mesh_path, observations['poses'], manifest['recognition'],
                              alpha_deg=cfg.alpha_deg, beta_deg=cfg.beta_deg,
                              barrier_mm=.5, max_angle_deg=60, step_deg=.1)
    members = {p['id']: p for p in observations['poses']}
    groups = sorted(analysis['groups'], key=lambda ids: (-sum(members[k]['count'] for k in ids), tuple(sorted(ids))))
    assert len([k for group in groups for k in group]) == len(set(k for group in groups for k in group)) == len(members)
    group_lookup = {key: i for i, group in enumerate(groups) for key in group}
    ranked = sorted(members.values(), key=lambda p: (-p['count'], p['id']))
    target = ROOT / 'catalogues' / part
    target.mkdir(parents=True, exist_ok=True)
    (target / 'images').mkdir(exist_ok=True)
    shutil.copyfile(cfg.mesh_path, target / f'{part}.stl')
    poses, trial_map, memberships = [], {}, []
    for display_id, original in enumerate(ranked):
        count = original['count']
        group_id = group_lookup[original['id']]
        group_count = sum(members[key]['count'] for key in groups[group_id])
        low, high = wilson_interval(count, 100)
        quat, position = original['quaternion_xyzw'], original['position_com_chute_mm']
        transform = np.eye(4)
        transform[:3, :3] = Rotation.from_quat(quat).as_matrix()
        transform[:3, 3] = np.asarray(position) - transform[:3, :3] @ manifest['center_mass_source_mm']
        pose = {**original, 'display_pose_id': display_id, 'label': f'Pose {display_id}',
                'group_id': group_id, 'frequency_percent': float(count),
                'frequency_settled_percent': 100 * count / summary['settled_trials'],
                'ci95_percent': [100 * low, 100 * high],
                'transform_chute_from_source_mm': transform.tolist(),
                'image': f"images/{original['id']}.png"}
        image = render_pose_image(cfg.mesh_path, manifest['center_mass_source_mm'], quat, position)
        if not image.save(str(target / pose['image']), 'PNG'):
            raise OSError('Could not save pose image')
        pose['image_sha256'] = sha(target / pose['image'])
        poses.append(pose)
        for trial in original['trial_ids']:
            assert trial not in trial_map
            trial_map[trial] = pose
        memberships.append(dict(phase='transport', pose_id=pose['id'], display_pose_id=display_id,
                                group_id=group_id, basin_id=f'group_{group_id:03d}',
                                pose_count=count, group_count=group_count, completed_trials=100,
                                group_incidence_percent=float(group_count), meets_one_percent=group_count >= 1,
                                trial_ids=original['trial_ids']))
    settled = [row for row in rows if row['status'] in SETTLED_STATUSES]
    assert set(trial_map) == {row['trial'] for row in settled}
    assert sum(p['count'] for p in poses) == len(settled) == summary['settled_trials']
    classified = []
    for row in annotated:
        pose = trial_map.get(row['trial'])
        classified.append({**row, 'pose_id': pose['id'] if pose else None,
                           'display_pose_id': pose['display_pose_id'] if pose else None,
                           'catalogue_group_id': pose['group_id'] if pose else None})
    catalogue = {**observations, 'workpiece': part, 'validation_alias': ALIASES[part],
                 'settled_trials': len(settled), 'status_counts': summary['status_counts'],
                 'observation_length_mm': cfg.length_mm,
                 'frequency_denominator': 'all 100 completed moving-belt drop trials',
                 'observation': 'virtual exit while the belt runs; no post-exit braking observation',
                 'density_assumption_g_cm3': 1.15, 'length_unit': 'mm',
                 'geometry': {'stl': f'{part}.stl', 'stl_sha256': sha(cfg.mesh_path),
                              'center_mass_source_mm': manifest['center_mass_source_mm']},
                 'source': provenance, 'native_trial_sha256': raw_hash,
                 'pose_ordering': 'descending incidence then original source ID',
                 'group_ordering': 'descending combined incidence then sorted source member IDs',
                 'grouping_assessments_performed': False, 'poses': poses}
    write(target / 'poses.json', catalogue)
    (target / 'poses.yaml').write_text(yaml.safe_dump(catalogue, allow_unicode=True, sort_keys=False), encoding='utf-8')
    write(target / 'grouping_evidence.json', analysis)
    write(target / 'source_poses.json', observations)
    csv_write(target / 'group_memberships.csv', memberships,
              ['phase', 'pose_id', 'display_pose_id', 'group_id', 'basin_id', 'pose_count', 'group_count',
               'completed_trials', 'group_incidence_percent', 'meets_one_percent', 'trial_ids'])
    csv_write(target / 'frequencies.csv', poses,
              ['id', 'display_pose_id', 'group_id', 'count', 'frequency_percent', 'frequency_settled_percent', 'ci95_percent'])
    csv_write(target / 'trials.csv', classified)
    jsonl_write(target / 'trials.jsonl', classified)
    for name in ('config.json', 'manifest.json', 'summary.json', 'trials.jsonl', 'trials.csv'):
        shutil.copyfile(folder / name, target / f'native_{name}')
    portable = cfg.to_dict()
    portable.update(mesh_path=f'{part}.stl', output_dir='./local_results', catalog_cad_dir=None)
    write(target / 'config.json', portable)
    write(target / 'catalogue_summary.json', dict(completed_trials=100, settled_trials=len(settled),
          status_counts=summary['status_counts'], poses=len(poses), groups=len(groups),
          native_run_directory=str(folder), native_trial_sha256=raw_hash, provenance=provenance))
    lines = [f'# {part}', '', '[Industrial component index](../README.md)', '',
             f'100 moving-belt drop trials on a 500 mm chute; **{len(settled)} settled outcomes**. '
             'Incidence uses all 100 completed trials. Pose 0 is the most frequent individual orientation; '
             'Group 0 has the highest combined incidence. Ties use original source IDs.', '',
             f'Validation-list alias: **{ALIASES[part]}**. No physical-label allocation is inferred from filenames. ', '',
             'The original STL is interpreted in millimetres. Uniform density **1.15 g/cm³** is retained from the '
             'baseline profile for every component, including MetalBracket; it is an assumption, not a measured material density.', '',
             '| Pose | Group | Image | Count | Incidence | 95% Wilson interval |',
             '| --- | --- | --- | ---: | ---: | ---: |']
    for p in poses:
        lines.append(f"| Pose {p['display_pose_id']} | Group {p['group_id']} | ![{p['id']}]({p['image']}) | {p['count']} | {p['frequency_percent']:.0f}% | {p['ci95_percent'][0]:.2f}–{p['ci95_percent'][1]:.2f}% |")
    if not poses:
        lines += ['', 'No settled orientation was observed in this series.']
    lines += ['', 'Outcome counts: ' + ', '.join(f'{k}: {v}' for k, v in sorted(summary['status_counts'].items())) + '.', '',
              '## Settings and classification', '',
              'Seed 42; four workers; belt speed 100 ±3 mm/s; 100 mm release height; belt/wall friction 0.10/0.05; '
              'contact damping ratio 0.19; elliptic friction cones; baseline 49.05 mm/s equivalent impulses, mean interval '
              '0.2 s, active in the first second. The virtual-exit outcome is recorded while the belt runs. '
              'Post-exit braking and additional disturbance assessments are disabled.', '',
              'Individual pose classes use the simulator’s symmetry-aware 5° complete-link classification. '
              'All measured orientations are retained, and the first settled trial supplies each new class anchor. '
              'Groups use the existing saved-orientation basin procedure: 0.5 mm equivalent-lift barrier, '
              '60° whole-group diameter guard, 0.1° path sampling and directed absorption. '
              'This postprocessing adds no drops and does not claim disturbance-assessed representatives. '
              'Every source pose remains visible, including groups below 1%.', '',
              '[Pose JSON](poses.json) · [Pose YAML](poses.yaml) · [Frequencies](frequencies.csv) · '
              '[Group memberships](group_memberships.csv) · [Grouping evidence](grouping_evidence.json) · '
              '[Classified trials](trials.csv) · [Original raw trials](native_trials.jsonl) · '
              '[Original configuration](native_config.json) · [Original manifest](native_manifest.json) · '
              '[Original summary](native_summary.json) · [Portable configuration](config.json)', '',
              f"Simulator commit: `{provenance['simulator_commit']}`. Original IDs, measured quaternions, input hashes and grouping evidence are retained.", '']
    (target / 'README.md').write_text('\n'.join(lines), encoding='utf-8')
    assert sha(folder / 'trials.jsonl') == raw_hash
    assert read(target / 'poses.json') == yaml.safe_load((target / 'poses.yaml').read_text(encoding='utf-8'))
    write(target / 'files.sha256.json', {p.relative_to(target).as_posix(): sha(p) for p in sorted(target.rglob('*')) if p.is_file() and p.name != 'files.sha256.json'})
    return dict(trials=100, settled=len(settled), status_counts=summary['status_counts'], poses=len(poses),
                groups=len(groups), native_run_dir=str(folder), catalogue_dir=str(target), native_trial_sha256=raw_hash)


def main():
    ROOT.mkdir(parents=True, exist_ok=True)
    (ROOT / 'inputs').mkdir(exist_ok=True)
    commit = subprocess.check_output(['git', '-C', str(LIVE), 'rev-parse', 'HEAD'], text=True).strip()
    assert commit == EXPECTED_COMMIT, commit
    provenance = dict(simulator_commit=commit, source_repo='https://github.com/match-BiBaZu/BiBaZu_PoseFindingDropSim',
                      profile_sha256=sha(LIVE / 'configs/gui-current.json'), wrapper_sha256=sha(__file__),
                      engine_files_sha256={p.name: sha(p) for p in sorted((LIVE / 'src/dashas_drop_sim').glob('*.py'))})
    index_path = ROOT / 'run_index.json'
    index = read(index_path) if index_path.exists() else dict(started_utc=datetime.now(timezone.utc).isoformat(), parts={}, provenance=provenance)
    assert index['provenance'] == provenance, 'Saved run provenance differs; do not mix runs.'
    shutil.copyfile(__file__, ROOT / 'run_industrial_components.py')
    app = QGuiApplication.instance() or QGuiApplication([])
    for part in PARTS:
        source, mesh = INPUT / f'{part}.stl', ROOT / 'inputs' / f'{part}.stl'
        if mesh.exists():
            assert sha(source) == sha(mesh)
        else:
            shutil.copyfile(source, mesh)
        record = index['parts'].setdefault(part, dict(source_sha256=sha(mesh), status='pending'))
        assert record['source_sha256'] == sha(mesh)
        cfg = replace(_config(LIVE / 'configs/gui-current.json'), mesh_path=mesh,
                      output_dir=ROOT / 'runs' / part, trials=100, seed=42, workers=4,
                      belt_mode='running', belt_stop_enabled=False, group_poses=False,
                      compute_stability=False, catalog_repo=None, catalog_push=False, observed_catalog_path=None)
        cfg.validate()
        folder = Path(record['native_run_dir']) if record.get('native_run_dir') else None
        complete_native = folder is not None and (folder / 'summary.json').is_file()
        if complete_native:
            assert read(folder / 'config.json') == json.loads(json.dumps(cfg.to_dict()))
            raw_rows(folder)
            print(f'{part}: reusing verified 100-trial native run', flush=True)
        else:
            if folder is not None and folder.exists():
                record.setdefault('archived_partial_runs', []).append(str(folder))
            record.update(status='running', completed=0)
            write(index_path, index)
            def emit(event):
                if event['event'] == 'started':
                    record['native_run_dir'] = event['run_dir']
                    write(index_path, index)
                    print(f"{part}: started {event['run_dir']}", flush=True)
                elif event['event'] == 'progress':
                    record['completed'] = event['completed']
                    write(index_path, index)
                    if event['completed'] % 25 == 0:
                        print(f"{part}: {event['completed']}/100 drops", flush=True)
            result = run_experiment(cfg, emit=emit)
            folder = result.run_dir
        print(f'{part}: classifying poses, computing saved-orientation groups and rendering thumbnails', flush=True)
        publication = publish_local(part, cfg, folder, provenance)
        record.update(status='complete', completed=100, **publication)
        write(index_path, index)
        print(f'{part}: COMPLETE {json.dumps(publication)}', flush=True)
    index.update(status='complete', completed_utc=datetime.now(timezone.utc).isoformat(), completed_trials=300)
    write(index_path, index)
    base = ROOT / 'catalogues'
    lines = ['# Industrial component pose catalogues', '',
             'Three STL components, 100 moving-belt drops each (**300 primary trials total**). '
             'Baseline settings are retained. The 100-trial denominator includes every recorded outcome; '
             'pose grouping is postprocessing of saved orientations and adds no simulation trials.', '',
             '| Component | Validation alias | Trials | Settled | Individual poses | Groups |',
             '| --- | --- | ---: | ---: | ---: | ---: |']
    for part in PARTS:
        row = index['parts'][part]
        lines.append(f"| [{part}]({part}/README.md) | {ALIASES[part]} | 100 | {row['settled']} | {row['poses']} | {row['groups']} |")
    lines += ['', 'Models are interpreted in millimetres. All components use the unchanged uniform-density assumption '
              'of 1.15 g/cm³. These are simulation observations, not measured physical material properties or validation-label matches.', '',
              '[Simulator source](https://github.com/match-BiBaZu/BiBaZu_PoseFindingDropSim) · '
              f'Engine commit `{commit}`. See each component for images, raw trials, settings and membership evidence.', '']
    (base / 'README.md').write_text('\n'.join(lines), encoding='utf-8')
    write(base / 'index.json', dict(schema_version=1, primary_trials=300, provenance=provenance, workpieces=index['parts']))
    print('INDUSTRIAL_STUDY_COMPLETE 300 primary drops', flush=True)


if __name__ == '__main__':
    main()
