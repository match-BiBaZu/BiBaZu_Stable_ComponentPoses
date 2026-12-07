"""Install verified industrial results in the isolated publication and local views."""
import csv
import html
import hashlib
import json
from pathlib import Path
import shutil

WORK = Path(__file__).resolve().parent
OUTPUT = WORK.parent / 'outputs/industrial-components-20261207'
CHECKOUT = Path('C:/Users/Shieff/.codex/worktrees/industrial-components/BiBaZu_Stable_ComponentPoses')
LOCAL = Path('C:/Users/Shieff/Documents/DropSim/IndustrialComponents')
BASE = 'b045887db591ff969b182d4a4ab1e9e14f11ab30'


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def write(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def main():
    run_index = load(OUTPUT / 'run_index.json')
    assert run_index['status'] == 'complete' and run_index['completed_trials'] == 300
    verification = load(OUTPUT / 'verification.json')
    assert verification['passed']
    target = CHECKOUT / 'IndustrialComponents'
    marker = '.industrial_catalogue_origin.json'
    for folder in (target, LOCAL):
        if folder.exists() and any(folder.iterdir()) and not (folder / marker).exists():
            raise RuntimeError(f'Refusing to overwrite an existing unrelated directory: {folder}')
    target.mkdir(exist_ok=True)
    write(target / marker, dict(source=str(OUTPUT), base_commit=BASE, study_trials=300))
    shutil.copytree(OUTPUT / 'catalogues', target, dirs_exist_ok=True)
    evidence = target / 'provenance'
    evidence.mkdir(exist_ok=True)
    for name in ('run_index.json', 'verification.json', 'run_industrial_components.py'):
        shutil.copyfile(OUTPUT / name, evidence / name)
    for path in OUTPUT.glob('*prep*.json'):
        shutil.copyfile(path, evidence / path.name)
    if (OUTPUT / 'geometry_preparation').is_dir():
        shutil.copytree(OUTPUT / 'geometry_preparation', evidence / 'geometry_preparation', dirs_exist_ok=True)
    for path in WORK.glob('*industrial*prep*.py'):
        shutil.copyfile(path, evidence / path.name)
    # Retain exact helper/code snapshots even when the preparation helper uses another name.
    for name in ('prepare_connector_assembly.py', 'prepare_industrial_assembly.py'):
        path = WORK / name
        if path.exists():
            shutil.copyfile(path, evidence / name)
    shutil.copyfile(__file__, evidence / Path(__file__).name)
    entries = []
    for part, result in run_index['parts'].items():
        # Ship the exact collision model so a rerun uses the verified geometry,
        # including the assembly preparation required for Connector.
        model = target / part / 'collision_model'
        model.mkdir(exist_ok=True)
        shutil.copytree(OUTPUT / 'runs' / part / '.mesh_cache', model / '.mesh_cache', dirs_exist_ok=True)
        portable_path = target / part / 'config.json'
        portable = load(portable_path)
        portable['output_dir'] = './collision_model'
        write(portable_path, portable)
        page = target / part / 'README.md'
        note = ('\n## Prepared collision model\n\nThe [prepared collision geometry](collision_model/.mesh_cache/) '
                'contains the exact convex meshes used for these trials. The portable configuration writes to '
                '`collision_model/` and reuses this included cache. Source STL bytes, mass, centre of mass and inertia '
                'are preserved. Preparation and relocation checks are retained in the [provenance folder](../provenance/).\n')
        if part == 'Connector':
            note += ('\nThe 17 closed source solids form **one rigid simulated assembly**. Collision decomposition was '
                     'performed separately for its connected components at the existing 0.5 mm target tolerance.\n')
        page.write_text(page.read_text(encoding='utf-8') + note, encoding='utf-8')
        part_dir = target / part
        write(part_dir / 'files.sha256.json', {p.relative_to(part_dir).as_posix(): sha(p) for p in sorted(part_dir.rglob('*'))
                                             if p.is_file() and p != part_dir / 'files.sha256.json'})
        catalogue = load(target / part / 'poses.json')
        entry = dict(workpiece=part, validation_alias=catalogue['validation_alias'],
                     path=f'IndustrialComponents/{part}/README.md',
                     catalogue=f'IndustrialComponents/{part}/poses.json',
                     trials=100, settled=result['settled'], poses=result['poses'], groups=result['groups'],
                     belt_mode='running', belt_speed_mm_s=100, belt_speed_variation_mm_s=3,
                     source_stl_sha256=catalogue['geometry']['stl_sha256'],
                     native_trial_sha256=result['native_trial_sha256'])
        entries.append(entry)
    sections = []
    for entry in entries:
        part = entry['workpiece']
        catalogue = load(target / part / 'poses.json')
        cards = []
        for pose in catalogue['poses']:
            cards.append(f'<article class="pose"><img src="{html.escape(part + "/" + pose["image"])}" '
                         f'alt="{html.escape(part)} pose {pose["display_pose_id"]}"><div class="caption">'
                         f'<h3>Pose {pose["display_pose_id"]}</h3><span class="badge">Group {pose["group_id"]}</span>'
                         f'<strong>{pose["count"]}%</strong><small>{pose["count"]} of 100 drops · '
                         f'{len(pose["reference_quaternions_xyzw"])} measured orientations</small></div></article>')
        sections.append(f'<section id="{part}"><h2>{part}</h2><p>Validation name: {html.escape(entry["validation_alias"])} · '
                        f'{entry["settled"]}/100 settled · {entry["poses"]} poses · {entry["groups"]} groups</p>'
                        f'<p><a href="{part}/README.md">Detailed catalogue</a> · <a href="{part}/poses.json">Pose JSON</a> · '
                        f'<a href="{part}/frequencies.csv">Frequency CSV</a> · <a href="{part}/native_trials.jsonl">Raw trials</a></p>'
                        '<div class="grid">' + ''.join(cards) + '</div></section>')
    (target / 'index.html').write_text('''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Industrial component poses</title>
<style>body{margin:0;background:#f3f6fa;color:#17283e;font:16px/1.6 system-ui,Segoe UI,sans-serif}
header{background:#142c46;color:white;padding:40px max(24px,calc((100vw - 1200px)/2))}h1{font-size:34px;margin:0 0 8px}
header p{max-width:850px;color:#d4e4f2}main{max-width:1200px;margin:auto;padding:20px 24px 60px}a{color:#176890}
nav{display:flex;gap:12px;flex-wrap:wrap;margin:20px 0}nav a{padding:8px 18px;background:white;border-radius:20px;text-decoration:none}
section{padding:18px 0 35px;border-bottom:1px solid #ccd8e3}h2{font-size:28px;margin-bottom:0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(265px,1fr));gap:18px}
.pose{background:white;border:1px solid #d5dfe8;border-radius:12px;overflow:hidden}.pose img{display:block;width:100%;height:auto}.caption{padding:12px 18px 20px}
h3{display:inline;font-size:19px}.badge{float:right;background:#e5f1f1;color:#225c60;border-radius:12px;padding:2px 10px;font-size:13px}
strong{display:block;font-size:28px;color:#14596c}small{color:#576c7f}.note{padding:18px;background:#e7eef5;border-radius:8px}
</style></head><body><header><h1>Industrial component poses</h1><p>100 moving-belt drops per component · 100 ±3 mm/s · 300 primary trials. Individual poses and groups are ranked by simulated incidence.</p></header><main>
<nav>''' + ''.join(f'<a href="#{e["workpiece"]}">{e["workpiece"]}</a>' for e in entries) + '</nav>' +
        '<p class="note">Baseline settings: belt/wall friction 0.10/0.05, damping 0.19, elliptic cones and first-second impulses. '
        'Each percentage uses all 100 drops. Uniform density 1.15 g/cm³ is an inherited assumption. '
        'Connector is one rigid assembly containing 17 closed solids. Generated pose numbers are independent of physical test labels.</p>' +
        ''.join(sections) + '</main></body></html>\n', encoding='utf-8')
    (target / 'OpenPoseList.cmd').write_text('@echo off\nstart "" "%~dp0index.html"\n', encoding='utf-8')
    overview = target / 'README.md'
    overview.write_text(overview.read_text(encoding='utf-8') +
        '\n## Local visual pose list\n\nOpen **OpenPoseList.cmd** or [index.html](index.html) for the visual pose list. '
        'Connector contains 17 closed solids, simulated together as one rigid assembly. Its collision geometry was prepared '
        'component by component using the existing collision tolerance; the original STL, mass and inertia were preserved. '
        'Preparation scripts and evidence are retained in [provenance](provenance/).\n', encoding='utf-8')
    with (target / 'summary.csv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(entries[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(entries)
    root_index = load(CHECKOUT / 'index.json')
    root_index['industrial_components'] = entries
    write(CHECKOUT / 'index.json', root_index)
    readme = CHECKOUT / 'README.md'
    text = readme.read_text(encoding='utf-8')
    banner = ('This **IndustrialComponents** branch also contains [three industrial component pose lists]'
              '(IndustrialComponents/README.md), generated from **100 moving-belt drops per component at '
              '100 ±3 mm/s**. Their 300 trials are separate from the benchmark dataset below.\n\n')
    if banner not in text:
        first, rest = text.split('\n\n', 1)
        readme.write_text(first + '\n\n' + banner + rest, encoding='utf-8')
    attributes = CHECKOUT / '.gitattributes'
    attr_text = attributes.read_text(encoding='utf-8')
    extra = '\n# Preserve exact industrial model, documentation and raw-result checksum bytes.\nIndustrialComponents/** -text\n'
    if 'IndustrialComponents/** -text' not in attr_text:
        attributes.write_text(attr_text.rstrip() + '\n' + extra, encoding='utf-8')
    # Record hashes after all published support files have been added.
    write(target / 'publication.json', dict(base_commit=BASE, branch='IndustrialComponents', primary_drop_trials=300,
          simulator_commit=run_index['provenance']['simulator_commit'],
          observation='moving virtual exit, post-exit braking disabled',
          classification='saved trial orientations; symmetry-aware individual classes and geometric basin groups',
          additional_stability_assessments=False, physical_label_allocation=False))
    write(target / 'files.sha256.json', {p.relative_to(target).as_posix(): sha(p) for p in sorted(target.rglob('*'))
                                       if p.is_file() and p != target / 'files.sha256.json'})
    # Copy the same reviewable catalogue tree into the simulator's local ignored folder.
    LOCAL.mkdir(exist_ok=True)
    write(LOCAL / marker, load(target / marker))
    shutil.copytree(target, LOCAL, dirs_exist_ok=True)
    exclude = Path('C:/Users/Shieff/Documents/DropSim/.git/info/exclude')
    exclusions = exclude.read_text(encoding='utf-8') if exclude.exists() else ''
    if '/IndustrialComponents/' not in exclusions.splitlines():
        exclude.write_text(exclusions.rstrip() + '\n/IndustrialComponents/\n', encoding='utf-8')
    assert all(sha(LOCAL / name) == digest for name, digest in load(target / 'files.sha256.json').items())
    print(json.dumps(dict(local_pose_list=str(LOCAL / 'README.md'), publication_checkout=str(target), results=entries), indent=2))


if __name__ == '__main__':
    main()
