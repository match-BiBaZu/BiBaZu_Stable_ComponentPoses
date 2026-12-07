"""Reclassify saved Connector trials using the existing Kk4a support families.

Writes a reviewable publication snapshot in the workspace only. No drops run.
"""
from __future__ import annotations

from collections import Counter
import copy
import csv
import hashlib
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

import yaml

WORK = Path(__file__).resolve().parent
OUTPUT = WORK.parent / 'outputs/industrial-connector-round-features-20261207'
PUBLISHED = OUTPUT / 'published'
SOURCE = Path('C:/Users/Shieff/.codex/worktrees/industrial-components/BiBaZu_Stable_ComponentPoses/IndustrialComponents')
SIMULATOR = Path('C:/Users/Shieff/.codex/worktrees/connector-large-features/BiBaZu_PoseFindingDropSim')
REGRESSION = WORK.parent / 'outputs/connector-large-feature-regression'
PREVIOUS = '7a536c99a71672f19775f8fdde1468f39bef32f6'
sys.path.insert(0, str(SIMULATOR / 'src'))

from dashas_drop_sim.grouping import analyze_groups
from dashas_drop_sim.runner import wilson_interval


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def write(path, value):
    Path(path).write_text(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + '\n', encoding='utf-8')


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def csv_read(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def csv_write(path, rows, fields=None):
    fields = fields or list(rows[0])
    with Path(path).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator='\n', extrasaction='ignore')
        writer.writeheader()
        writer.writerows({key: json.dumps(value, separators=(',', ':')) if isinstance(value, (dict, list)) else value
                         for key, value in row.items()} for row in rows)


def jsonl(path):
    return [json.loads(line) for line in Path(path).read_text(encoding='utf-8').splitlines() if line]


def inventory(folder):
    return {p.relative_to(folder).as_posix(): sha(p) for p in sorted(folder.rglob('*')) if p.is_file()}


def checksum(folder):
    write(folder / 'files.sha256.json', {p.relative_to(folder).as_posix(): sha(p) for p in sorted(folder.rglob('*'))
                                       if p.is_file() and p != folder / 'files.sha256.json'})


def card(part, pose, *, detail=False):
    title = pose['id'] if detail else f"Pose {pose['display_pose_id']}"
    tag = f"Source orientation · {pose['count']} trials" if detail else f"Group {pose['group_id']}"
    return (f'<article class="pose"><img src="{html.escape(part + "/" + pose["image"])}" alt="{html.escape(title)}">'
            f'<div class="caption"><h3>{html.escape(title)}</h3><span class="badge">{html.escape(tag)}</span>'
            f'<strong>{pose["count"]}%</strong><small>{pose["count"]} of 100 drops</small></div></article>')


def html_index(families):
    sections = []
    for part in ('Connector', 'MetalBracket', 'WagoConnector'):
        data = read(PUBLISHED / part / 'poses.json')
        content = []
        if part == 'Connector':
            for family in families:
                content.append(f'<div class="family" id="Connector_pose_{family["display_pose_id"]}">'
                               f'<h3>Pose {family["display_pose_id"]} · Group {family["group_id"]} · {family["count"]}%</h3>'
                               f'<p>{len(family["member_poses"])} measured source orientations. Shaft direction: '
                               f'{html.escape(family["axis_family"])}. Clocking is ignored by the same support rule as Kk4a.</p>'
                               '<div class="grid">' + ''.join(card(part, p, detail=True) for p in family['member_poses']) + '</div></div>')
        else:
            content.append('<div class="grid">' + ''.join(card(part, p) for p in data['poses']) + '</div>')
        outcome = ', '.join(f'{key}: {value}' for key, value in data['status_counts'].items())
        sections.append(f'<section id="{part}"><h2>{part}</h2><p>Validation name: {html.escape(data["validation_alias"])} · '
                        f'{data["settled_trials"]}/100 settled · {len(data["poses"])} displayed pose classes</p>'
                        f'<p>{html.escape(outcome)}</p><p><a href="{part}/README.md">Detailed catalogue</a> · '
                        f'<a href="{part}/poses.json">Pose JSON</a> · <a href="{part}/frequencies.csv">Frequency CSV</a> · '
                        f'<a href="{part}/native_trials.jsonl">Raw trials</a></p>' + ''.join(content) + '</section>')
    document = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Industrial component poses</title><style>
body{margin:0;background:#f3f6fa;color:#17283e;font:16px/1.6 system-ui,Segoe UI,sans-serif}header{background:#142c46;color:white;padding:40px max(24px,calc((100vw - 1200px)/2))}
h1{font-size:34px;margin:0 0 8px}header p{max-width:850px;color:#d4e4f2}main{max-width:1200px;margin:auto;padding:20px 24px 60px}a{color:#176890}
nav{display:flex;gap:12px;flex-wrap:wrap;margin:20px 0}nav a{padding:8px 18px;background:white;border-radius:20px;text-decoration:none}section{padding:18px 0 35px;border-bottom:1px solid #ccd8e3}
h2{font-size:28px;margin-bottom:0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(265px,1fr));gap:18px}.pose{background:white;border:1px solid #d5dfe8;border-radius:12px;overflow:hidden}
.pose img{display:block;width:100%;height:auto}.caption{padding:12px 18px 20px}h3{font-size:19px;margin:0}.badge{display:block;color:#225c60;font-size:13px}strong{display:block;font-size:28px;color:#14596c}
small{color:#576c7f}.note{padding:18px;background:#e7eef5;border-radius:8px}.family{border:2px solid #527d91;border-radius:14px;padding:20px;margin:22px 0;background:#edf4f7}.family>h3{font-size:24px}
</style></head><body><header><h1>Industrial component poses</h1><p>100 moving-belt drops per component · 100 ±3 mm/s · 300 primary trials. Pose and group numbers rank simulated incidence.</p></header><main>
<nav><a href="#Connector">Connector</a><a href="#MetalBracket">MetalBracket</a><a href="#WagoConnector">WagoConnector</a></nav>
<p class="note">Connector uses the same directed round-part support families as Kk4a: thread and pin clocking does not create a new validation pose. Its two end directions remain separate. All 51 measured source orientations are shown inside their two family boxes. The 39 benchmark workpieces retain their original rules. Percentages use all 100 trials.</p>
'''
    return document + ''.join(sections) + '</main></body></html>\n'


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.images = [], []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ('href', 'src'):
            if key in attrs:
                self.links.append(attrs[key])
        if tag == 'img':
            self.images.append(attrs['src'])


def main():
    OUTPUT.mkdir(exist_ok=True)
    before = inventory(SOURCE)
    # Refresh only this script's workspace snapshot; the source checkout is read-only.
    assert PUBLISHED.resolve().is_relative_to(OUTPUT.resolve())
    shutil.copytree(SOURCE, PUBLISHED, dirs_exist_ok=True)
    connector = PUBLISHED / 'Connector'
    original = read(connector / 'poses.json')
    source_poses = copy.deepcopy(original['poses'])
    source_by_id = {p['id']: p for p in source_poses}
    assert len(source_by_id) == 51 and original['recognition']['symmetry_symbol'] == 'C1'
    raw = jsonl(connector / 'native_trials.jsonl')
    old_trials = jsonl(connector / 'trials.jsonl')
    assert len(raw) == len(old_trials) == 100
    assert {r['trial'] for r in raw} == set(range(100)) and len({r['seed'] for r in raw}) == 100
    analysis = analyze_groups(connector / 'Connector.stl', source_poses, original['recognition'])
    assert analysis['support_family_equivalence']['shared_profile'] == 'Kk4a'
    assert analysis['profile']['directed_axis'] and analysis['axis_tolerance_deg'] == 10
    assert analysis['support_normal_tolerance_deg'] == 5 and not analysis['energy_barrier_applied']
    groups = sorted(analysis['groups'], key=lambda ids: (-sum(source_by_id[key]['count'] for key in ids), tuple(sorted(ids))))
    assert len(groups) == 2
    families, mapping, crosswalk = [], {}, []
    for display_id, ids in enumerate(groups):
        members = [copy.deepcopy(source_by_id[key]) for key in sorted(ids, key=lambda key: source_by_id[key]['display_pose_id'])]
        count = sum(p['count'] for p in members)
        trials = sorted(t for p in members for t in p['trial_ids'])
        first = min(members, key=lambda p: (min(p['trial_ids']), p['id']))
        anchor_trial = min(first['trial_ids'])
        references = sorted({tuple(q) for p in members for q in p['reference_quaternions_xyzw']})
        low, high = wilson_interval(count, 100)
        signature = analysis['contact_evidence'][ids[0]]['signature']
        family_id = f'Connector_family_{display_id + 1:04d}'
        family = dict(id=family_id, display_pose_id=display_id, label=f'Pose {display_id}', group_id=display_id,
                      count=count, frequency_percent=float(count), frequency_settled_percent=count / 86 * 100,
                      ci95_percent=[low * 100, high * 100], trial_ids=trials,
                      quaternion_xyzw=first['quaternion_xyzw'], position_com_chute_mm=first['position_com_chute_mm'],
                      transform_chute_from_source_mm=first['transform_chute_from_source_mm'],
                      source_trial=anchor_trial, representative_trial=anchor_trial,
                      anchor_selection='first observed member trial; illustration only, not stability-assessed',
                      image=first['image'], image_sha256=first['image_sha256'],
                      reference_quaternions_xyzw=[list(q) for q in references], member_pose_ids=sorted(ids),
                      member_poses=members, axis_family=signature[1] + signature[0], support_signature=signature)
        families.append(family)
        for member in members:
            mapping[member['id']] = family
            crosswalk.append(dict(source_pose_id=member['id'], source_display_pose_id=member['display_pose_id'],
                                  family_id=family_id, display_pose_id=display_id, group_id=display_id,
                                  source_count=member['count'], family_count=count, trial_ids=member['trial_ids']))
    assert [f['count'] for f in families] == [44, 42]
    assert [f['axis_family'] for f in families] == ['+X', '-X']
    assert [len(f['member_poses']) for f in families] == [25, 26]
    assigned = [trial for family in families for trial in family['trial_ids']]
    assert len(assigned) == len(set(assigned)) == 86
    assert set(assigned) == {r['trial'] for r in raw if r['status'] == 'settled'}
    classifier_commit = subprocess.check_output(['git', '-C', str(SIMULATOR), 'rev-parse', 'HEAD'], text=True).strip()
    classification = dict(model=analysis['model'], classifier_commit=classifier_commit,
                          native_simulator_commit=original['source']['simulator_commit'],
                          shared_round_profile='Kk4a', source_axis_part=[0, 0, 1],
                          directed_axis=True, axis_tolerance_deg=10, support_normal_tolerance_deg=5,
                          ignored_features=['thread clocking', 'pin clocking'], exact_stl_symmetry_changed=False,
                          raw_trials_rerun=False, original_orientation_classes=51, validation_pose_classes=2,
                          previous_publication_commit=PREVIOUS,
                          classifier_files_sha256={name: sha(SIMULATOR / 'src/dashas_drop_sim' / name)
                                                   for name in ('contact_families.py', 'grouping.py')})
    catalogue = copy.deepcopy(original)
    catalogue.update(poses=families, classification=classification, pose_record_kind='validation_support_family',
                     source_orientation_classes=51, source_orientation_catalogue='source_poses.json',
                     source_pose_ordering=original['pose_ordering'],
                     pose_ordering='descending support-family incidence then sorted original member IDs',
                     source_orientation_recognition=copy.deepcopy(original['recognition']))
    write(connector / 'poses.json', catalogue)
    (connector / 'poses.yaml').write_text(yaml.safe_dump(catalogue, sort_keys=False, allow_unicode=True), encoding='utf-8')
    write(connector / 'classification.json', classification)
    write(connector / 'previous_detailed_poses.json', original)
    write(connector / 'grouping_evidence.json', analysis)
    csv_write(connector / 'pose_crosswalk.csv', crosswalk)
    csv_write(connector / 'frequencies.csv', families,
              ['id', 'display_pose_id', 'group_id', 'count', 'frequency_percent', 'frequency_settled_percent', 'ci95_percent'])
    membership_rows = [dict(phase='transport', pose_id=row['source_pose_id'], source_display_pose_id=row['source_display_pose_id'],
                            family_id=row['family_id'], display_pose_id=row['display_pose_id'], group_id=row['group_id'],
                            basin_id=f'group_{row["group_id"]:03d}', pose_count=row['source_count'], group_count=row['family_count'],
                            completed_trials=100, group_incidence_percent=row['family_count'], meets_one_percent=True,
                            trial_ids=row['trial_ids']) for row in crosswalk]
    csv_write(connector / 'group_memberships.csv', membership_rows)
    classified = []
    for row in old_trials:
        new = copy.deepcopy(row)
        new['source_display_pose_id'] = row.get('display_pose_id')
        family = mapping.get(row.get('source_pose_id'))
        new.update(pose_id=family['id'] if family else None, display_pose_id=family['display_pose_id'] if family else None,
                   catalogue_group_id=family['group_id'] if family else None)
        classified.append(new)
    (connector / 'trials.jsonl').write_text(''.join(json.dumps(row, separators=(',', ':'), allow_nan=False) + '\n' for row in classified), encoding='utf-8')
    csv_write(connector / 'trials.csv', classified)
    summary = read(connector / 'catalogue_summary.json')
    summary.update(poses=2, groups=2, source_orientation_classes=51, classification=classification)
    write(connector / 'catalogue_summary.json', summary)
    page = ['# Connector', '', '[Industrial component index](../README.md)', '',
            '**100 moving-belt drops: 86 settled and 14 unsettled.** The 86 settled outcomes form two validation pose families. '
            'Pose 0 has the highest incidence. Percentages use all 100 trials.', '',
            'Connector uses **the same directed round-part support-family rule as Kk4a**, applied to its large shaft features. '
            'Thread and pin clocking does not create a new validation pose. Opposite end directions remain distinct. '
            'The existing 10° axis-alignment and 5° support-normal checks are unchanged; oblique outcomes would remain separate for review.', '',
            '| Pose | Group | Shaft direction | Illustration | Count | Incidence | Source orientations |',
            '| --- | --- | --- | --- | ---: | ---: | ---: |']
    for f in families:
        page.append(f'| Pose {f["display_pose_id"]} | Group {f["group_id"]} | {f["axis_family"]} | '
                    f'![Pose {f["display_pose_id"]}]({f["image"]}) | {f["count"]} | {f["count"]}% | {len(f["member_poses"])} |')
    page += ['', '## All measured member orientations', '',
             'The original 51 detailed C1 orientation classes and all measured quaternions remain available. '
             'The images below show every source member; each source trial belongs to exactly one family. '
             'The illustrations in the summary table are first-observed anchors, not disturbance-assessed representatives.', '']
    for f in families:
        page += [f'### Pose {f["display_pose_id"]} / Group {f["group_id"]}: {f["count"]}%', '',
                 '| Source orientation | Image | Trials /100 |', '| --- | --- | ---: |']
        page += [f'| {p["id"]} | ![{p["id"]}]({p["image"]}) | {p["count"]} |' for p in f['member_poses']]
        page.append('')
    page += ['## Recognition and simulation provenance', '',
             'This is support-family equivalence using the existing round-part rule. It does not assert exact axial symmetry '
             'of the detailed STL or prove a zero energy barrier. The original C1 recognition descriptor, 5° source-class '
             'recognition and 1° ambiguity margin are preserved. The 39 benchmark workpieces retain their prior classification results.', '',
             'No drop was rerun. The source STL, 17-solid rigid assembly, prepared collision meshes, release inputs and all '
             '100 native outcomes are unchanged. Validation-list alias: **RoundConnector**; no physical label is inferred.', '',
             'Seed 42; four workers; belt speed 100 ±3 mm/s; 500 mm chute; 100 mm release height; belt/wall friction 0.10/0.05; '
             'damping ratio 0.19; elliptic cones; baseline 49.05 mm/s equivalent impulses in the first second with a 0.2 s mean interval. '
             'Outcomes are recorded at the virtual exit while the belt runs. Post-exit braking and additional stability assessments remain disabled. '
             'Uniform density 1.15 g/cm³ is retained as an inherited assumption.', '',
             '[Family JSON](poses.json) · [YAML](poses.yaml) · [Frequencies](frequencies.csv) · '
             '[51-to-2 crosswalk](pose_crosswalk.csv) · [Group memberships](group_memberships.csv) · '
             '[Original source orientations](source_poses.json) · [Original detailed catalogue](previous_detailed_poses.json) · '
             '[Grouping evidence](grouping_evidence.json) · [Classified trials](trials.csv) · [Native trials](native_trials.jsonl) · '
             '[Native manifest](native_manifest.json) · [Portable configuration](config.json) · '
             '[Prepared collision model](collision_model/.mesh_cache/)', '',
             f'[Previous 51-class publication](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/tree/{PREVIOUS}/IndustrialComponents/Connector).', '']
    (connector / 'README.md').write_text('\n'.join(page), encoding='utf-8')
    index = read(PUBLISHED / 'index.json')
    index['workpieces']['Connector'].update(poses=2, groups=2, source_orientation_classes=51, classification=classification)
    index['classification_updates'] = {'Connector': classification}
    write(PUBLISHED / 'index.json', index)
    summary_rows = csv_read(PUBLISHED / 'summary.csv')
    fields = list(summary_rows[0]) + ['source_orientation_classes']
    for row in summary_rows:
        row['source_orientation_classes'] = 51 if row['workpiece'] == 'Connector' else row['poses']
        if row['workpiece'] == 'Connector':
            row.update(poses=2, groups=2)
    csv_write(PUBLISHED / 'summary.csv', summary_rows, fields)
    overview = ['# Industrial component pose catalogues', '',
                '**300 recorded primary drops: 100 moving-belt trials per component at 100 ±3 mm/s.** '
                'The baseline physics and native records are unchanged.', '',
                '| Component | Validation alias | Trials | Settled | Displayed pose classes | Groups |',
                '| --- | --- | ---: | ---: | ---: | ---: |',
                '| [Connector](Connector/README.md) | RoundConnector | 100 | 86 | 2 | 2 |',
                '| [MetalBracket](MetalBracket/README.md) | MetalBracket | 100 | 100 | 9 | 9 |',
                '| [WagoConnector](WagoConnector/README.md) | WagoKlemme | 100 | 100 | 16 | 16 |', '',
                'Connector now uses the same round-part support-family rules as Kk4a on its large features. '
                'Its 51 detailed clocking orientations remain visible inside two family boxes: 44% and 42%, with 14% unsettled. '
                'The end directions remain distinct. No physical trial labels were reassigned and no simulations were repeated.', '',
                'Open **OpenPoseList.cmd** or the [visual pose list](index.html) to see every member image. '
                'The other two industrial catalogues and the 39 benchmark workpieces retain their previous rules and results.', '',
                'Models are interpreted in millimetres. The unchanged uniform-density assumption is 1.15 g/cm³. '
                'These are simulation observations, not measured material properties or physical-label matches.', '',
                '[Reclassification verification](provenance/round_feature_classification/verification.json) · '
                '[39-workpiece regression](provenance/round_feature_classification/benchmark_regression.json) · '
                '[Simulator source](https://github.com/match-BiBaZu/BiBaZu_PoseFindingDropSim)', '']
    (PUBLISHED / 'README.md').write_text('\n'.join(overview), encoding='utf-8')
    (PUBLISHED / 'index.html').write_text(html_index(families), encoding='utf-8')
    publication = read(PUBLISHED / 'publication.json')
    publication.update(classification='Connector: existing Kk4a directed round-part support families on large features; other catalogues unchanged',
                       classification_update=classification)
    write(PUBLISHED / 'publication.json', publication)
    marker_path = PUBLISHED / '.industrial_catalogue_origin.json'
    marker = read(marker_path)
    marker.update(active_classification_source=str(OUTPUT), classifier_commit=classifier_commit,
                  original_raw_result_source=marker['source'])
    write(marker_path, marker)
    evidence = PUBLISHED / 'provenance/round_feature_classification'
    evidence.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(__file__, evidence / Path(__file__).name)
    for name in ('contact_families.py', 'grouping.py'):
        shutil.copyfile(SIMULATOR / 'src/dashas_drop_sim' / name, evidence / name)
    shutil.copyfile(REGRESSION / 'verification.json', evidence / 'benchmark_regression.json')
    for name in ('review_resume.json', 'targeted_tests_resume.log', 'candidate_resume.log',
                 'baseline.json', 'candidate.json', 'saved_catalogue_fixtures.json'):
        shutil.copyfile(REGRESSION / name, evidence / name)
    shutil.copyfile(SIMULATOR / 'tests/test_connector_support.py', evidence / 'test_connector_support.py')
    shutil.copyfile(WORK / 'audit_connector_39_regression.py', evidence / 'audit_connector_39_regression.py')
    regression = read(REGRESSION / 'verification.json')
    assert regression['passed'] and regression['workpieces'] == 39
    assert catalogue['recognition'] == original['recognition']
    assert read(connector / 'poses.json') == yaml.safe_load((connector / 'poses.yaml').read_text(encoding='utf-8'))
    raw_by_trial = {r['trial']: r for r in raw}
    for row in classified:
        assert all(row[k] == v for k, v in raw_by_trial[row['trial']].items())
    assert Counter(r['status'] for r in classified) == Counter({'settled': 86, 'unsettled': 14})
    old_refs = {tuple(q) for p in source_poses for q in p['reference_quaternions_xyzw']}
    new_refs = {tuple(q) for f in families for q in f['reference_quaternions_xyzw']}
    assert old_refs == new_refs
    for part in ('MetalBracket', 'WagoConnector'):
        assert inventory(PUBLISHED / part) == inventory(SOURCE / part), (part, 'unexpected modification')
    protected = [p for p in (SOURCE / 'Connector').rglob('*') if p.is_file() and
                 (p.name.startswith('native_') or p.name == 'Connector.stl' or p.name == 'source_poses.json'
                  or 'images' in p.parts or 'collision_model' in p.parts)]
    assert all(sha(p) == sha(PUBLISHED / p.relative_to(SOURCE)) for p in protected)
    parser = Links()
    parser.feed((PUBLISHED / 'index.html').read_text(encoding='utf-8'))
    assert len(parser.images) == len(set(parser.images)) == 76
    assert all((PUBLISHED / link.split('#')[0]).exists() for link in parser.links if not link.startswith('#'))
    verification = dict(passed=True, primary_trials=300, connector_trials=100, settled=86, unsettled=14,
                        validation_pose_counts=[44, 42], source_members_per_family=[25, 26],
                        original_orientation_classes=51, validation_pose_classes=2, images_retained=76,
                        original_recognition_unchanged=True, native_physics_records_unchanged=True,
                        native_trial_sha256={part: sha(PUBLISHED / part / 'native_trials.jsonl')
                                             for part in ('Connector', 'MetalBracket', 'WagoConnector')},
                        other_industrial_subtrees_byte_identical=True, benchmark_workpieces_unchanged=39,
                        classifier=classification)
    write(evidence / 'verification.json', verification)
    for page_path in PUBLISHED.rglob('README.md'):
        for _, target in re.findall(r'\[([^\]]+)\]\(([^)]+)\)', page_path.read_text(encoding='utf-8')):
            if '://' not in target and not target.startswith('#'):
                assert (page_path.parent / target.split('#')[0]).exists(), (page_path, target)
    checksum(connector)
    checksum(PUBLISHED)
    after = inventory(PUBLISHED)
    changed = sorted(name for name in before if after.get(name) != before[name])
    added = sorted(set(after) - set(before))
    removed = sorted(set(before) - set(after))
    assert not removed
    assert all(name.startswith(('Connector/', 'provenance/round_feature_classification/')) or '/' not in name for name in changed + added)
    write(OUTPUT / 'changes.json', dict(changed=changed, added=added, removed=removed,
          source_publication_commit=PREVIOUS, original_files_sha256=before, current_files_sha256=after))
    print(json.dumps(dict(snapshot=str(PUBLISHED), changed_files=len(changed), added_files=len(added),
                          groups=[dict(pose=f['display_pose_id'], count=f['count'], members=len(f['member_poses']), axis=f['axis_family'])
                                  for f in families], verification=verification), indent=2))


if __name__ == '__main__':
    main()
