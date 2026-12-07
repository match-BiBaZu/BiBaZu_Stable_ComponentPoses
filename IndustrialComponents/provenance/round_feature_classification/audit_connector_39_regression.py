"""Independent numerical regression of all 39 unchanged catalogue workpieces.

Only saved source pose anchors are grouped. No drops or disturbance trials run.
Symmetry caches are audit fixtures seeded from recorded catalogue descriptors;
the actual symmetry detector is forbidden, so no expensive rediscovery occurs.
"""
import argparse
import hashlib
from importlib import metadata
import json
import os
from pathlib import Path
import sys
import time

for key in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '1'

WORK = Path(__file__).resolve().parent
OUTPUT = WORK.parent / 'outputs/connector-large-feature-regression'
SAVED = Path('C:/Users/Shieff/Documents/BiBaZu_StableComponentenPoses')
UPDATED_DF = WORK.parent / 'outputs/disturbance-tuning-20261207/references/Df1a/poses.json'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def write(path, value):
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n', encoding='utf-8')


def fixtures(models):
    result = []
    for part, mesh in sorted(models.items()):
        catalogue_path = UPDATED_DF if part == 'Df1a' else SAVED / part / 'poses.json'
        data = load(catalogue_path)
        assert data['geometry']['stl_sha256'] == sha(mesh), (part, 'fixture STL differs')
        members = [{key: value for key, value in member.items()
                    if key in ('id', 'quaternion_xyzw', 'count', 'position_com_chute_mm')}
                   for member in data['poses']]
        result.append(dict(workpiece=part, source_catalogue=str(catalogue_path), source_sha256=sha(catalogue_path),
                           mesh_sha256=sha(mesh), recognition=data['recognition'], members=members))
    assert len(result) == 39
    return result


def run(mode, source):
    source = source.resolve()
    sys.path.insert(0, str(source / 'src'))
    from dashas_drop_sim.catalog import catalog_models
    from dashas_drop_sim.grouping import analyze_groups
    from dashas_drop_sim.pose_matching import PoseResolver
    from dashas_drop_sim.rolling_basins import scoped_model
    import dashas_drop_sim.grouping as grouping
    import chute_pose
    assert Path(grouping.__file__).resolve().is_relative_to(source / 'src')
    models = catalog_models()
    OUTPUT.mkdir(exist_ok=True)
    fixture_path = OUTPUT / 'saved_catalogue_fixtures.json'
    if mode == 'baseline':
        data = fixtures(models)
        write(fixture_path, data)
    else:
        data = load(fixture_path)
    cache = OUTPUT / 'recorded_descriptor_cache'
    cache.mkdir(exist_ok=True)
    try:
        package_version = metadata.version('bibazu-chute-pose')
    except metadata.PackageNotFoundError:
        package_version = 'unknown'
    def prohibited(*args, **kwargs):
        raise AssertionError('Fresh symmetry detection is not part of this recorded-fixture audit')
    chute_pose.detect_rotational_symmetry = prohibited
    results = []
    started = time.perf_counter()
    for fixture in data:
        part = fixture['workpiece']
        mesh = models[part]
        assert sha(mesh) == fixture['mesh_sha256']
        key = hashlib.sha256(json.dumps(dict(version=2, mesh_sha256=fixture['mesh_sha256'],
                                            package_version=package_version), sort_keys=True).encode()).hexdigest()
        cache_file = cache / f'{key}.json'
        if not cache_file.exists():
            write(cache_file, dict(version=2, **fixture['recognition']))
        resolver = PoseResolver(mesh, original_mesh_path=mesh, cache_dir=cache)
        assert resolver.cache_hit, (part, 'recorded symmetry cache not used')
        descriptor = resolver.recognition_descriptor()
        step_started = time.perf_counter()
        groups = analyze_groups(mesh, fixture['members'], descriptor, alpha_deg=45, beta_deg=0,
                                barrier_mm=.5, max_angle_deg=60, step_deg=.1)
        result = dict(workpiece=part, mesh_sha256=fixture['mesh_sha256'], source_sha256=fixture['source_sha256'],
                      source_poses=len(fixture['members']), descriptor_sha256=digest(descriptor),
                      descriptor=descriptor, scoped_model=scoped_model(mesh),
                      grouping_sha256=digest(groups), grouping_model=groups['model'],
                      groups=len(groups['groups']), grouping_memberships=groups['groups'])
        results.append(result)
        print(f'{mode} {part}: {len(fixture["members"])} source poses, {len(groups["groups"])} groups, '
              f'{time.perf_counter()-step_started:.2f}s', flush=True)
    record = dict(mode=mode, source=str(source), workpieces=39,
                  source_pose_count=sum(r['source_poses'] for r in results),
                  fixture_sha256=sha(fixture_path),
                  recognition_code_sha256=sha(source / 'src/dashas_drop_sim/pose_matching.py'),
                  physics_code_sha256=sha(source / 'src/dashas_drop_sim/physics.py'),
                  recorded_symmetry_caches=True, fresh_geometry_detection=False,
                  no_physics_trials=True, results=results, elapsed_s=time.perf_counter()-started)
    write(OUTPUT / f'{mode}.json', record)
    if mode == 'candidate':
        baseline = load(OUTPUT / 'baseline.json')
        assert record['recognition_code_sha256'] == baseline['recognition_code_sha256']
        assert record['physics_code_sha256'] == baseline['physics_code_sha256']
        assert record['fixture_sha256'] == baseline['fixture_sha256']
        assert record['results'] == baseline['results'], 'An existing workpiece classification changed'
        proof = dict(passed=True, workpieces=39, saved_source_pose_anchors=record['source_pose_count'],
                     descriptor_comparisons=39, exact_full_grouping_comparisons=39,
                     exact_dispatch_comparisons=39, recognition_code_unchanged=True, physics_code_unchanged=True,
                     baseline_sha256=sha(OUTPUT / 'baseline.json'), candidate_sha256=sha(OUTPUT / 'candidate.json'),
                     fixture_sha256=sha(fixture_path),
                     grouping_settings=dict(barrier_mm=.5, max_angle_deg=60, step_deg=.1, alpha_deg=45, beta_deg=0),
                     scope='Numerical full grouping of recorded source orientations, plus cached recorded symmetry descriptors. '
                           'No fresh symmetry detection, no drop or disturbance trials.',
                     per_workpiece_grouping_sha256={r['workpiece']:r['grouping_sha256'] for r in results})
        write(OUTPUT / 'verification.json', proof)
        print(f'PASS: all39 recorded descriptors, dispatch and full grouping outputs identical; {record["source_pose_count"]} source anchors.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=('baseline', 'candidate'))
    parser.add_argument('--source', required=True, type=Path)
    args = parser.parse_args()
    run(args.mode, args.source)
