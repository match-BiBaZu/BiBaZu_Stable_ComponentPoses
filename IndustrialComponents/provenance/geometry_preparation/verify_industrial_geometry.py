"""Verify componentwise collision assets against exact source mass properties."""
from pathlib import Path
import hashlib
import json
import shutil
import numpy as np
import trimesh
import dashas_drop_sim.geometry as geometry

ROOT = Path(__file__).resolve().parents[1] / 'outputs/industrial-components-20261207'
SOURCE = Path('C:/Users/Shieff/Documents/DropSim/IndustrialWorkpieces_STL')


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def main():
    prep = ROOT / 'geometry_preparation'
    shutil.copyfile(__file__, prep / Path(__file__).name)
    records = {}
    sources = {sha(p): p.name for p in prep.glob('prepare_industrial_geometry*.py')}
    for name in ('Connector', 'MetalBracket', 'WagoConnector'):
        mesh = ROOT / 'inputs' / f'{name}.stl'
        candidates = list((ROOT / 'runs' / name / '.mesh_cache').glob('*/manifest.json'))
        assert len(candidates) == 1, (name, candidates)
        cache = candidates[0]
        data = json.loads(cache.read_text(encoding='utf-8'))
        assert data['settings']['source_sha256'] == sha(mesh) == sha(SOURCE / mesh.name)
        assert data['settings']['density_g_cm3'] == 1.15
        assert data['settings']['coacd_threshold_m'] == .0005
        assert data['settings']['coacd_seed'] == 0
        part = geometry._from_manifest(mesh, sha(mesh), cache.parent, data)
        original = geometry._load_mesh(mesh)
        expected_inertia = np.asarray(original.moment_inertia) * 1.15 * 1e-12
        expected_inertia = .5 * (expected_inertia + expected_inertia.T)
        assert part.mass_kg == float(original.volume * 1.15 * 1e-6)
        assert np.array_equal(part.inertia_com_kg_m2, expected_inertia)
        assert np.array_equal(part.center_mass_source_mm, original.center_mass)
        assert len(part.collision_mesh_paths) == part.collision_quality['collision_part_count']
        helper_hash = part.collision_quality['helper_sha256']
        assert helper_hash in sources, (name, helper_hash, sources)
        runtime_file = prep / f'{name}_mujoco_collision_audit.json'
        runtime = json.loads(runtime_file.read_text(encoding='utf-8'))
        assert runtime['passed'] and runtime['all_effective_vertex_hulls_closed_positive']
        assert runtime['source_sha256'] == sha(mesh)
        assert runtime['collision_files_sha256'] == {p.name: sha(p) for p in part.collision_mesh_paths}
        collision_bounds = []
        for path in part.collision_mesh_paths:
            collision = trimesh.load_mesh(path, process=True)
            collision_bounds.append(collision.bounds)
        actual_aabb = np.stack((np.min([b[0] for b in collision_bounds], axis=0),
                                np.max([b[1] for b in collision_bounds], axis=0)))
        source_aabb = (np.asarray(original.bounds) - np.asarray(original.center_mass)) * .001
        aabb_error_mm = float(np.max(np.abs(actual_aabb - source_aabb)) * 1000.)
        assert aabb_error_mm <= .5 + 1e-9, (name, aabb_error_mm, actual_aabb, source_aabb)
        record = dict(passed=True, mesh_sha256=sha(mesh), preparation_helper_sha256=helper_hash,
                      preparation_helper_file=sources[helper_hash], verification_helper_sha256=sha(__file__),
                      source_dimensions_mm=original.extents.tolist(), source_volume_mm3=float(original.volume),
                      closed_source_components=len(original.split(only_watertight=False)),
                      source_centered_aabb_m=source_aabb.tolist(), collision_union_aabb_m=actual_aabb.tolist(),
                      collision_aabb_max_abs_error_mm=aabb_error_mm,
                      collision_aabb_error_by_coordinate_mm=((actual_aabb - source_aabb) * 1000.).tolist(),
                      runtime_audit_file=runtime_file.name, runtime_audit_sha256=sha(runtime_file),
                      serialized_face_anomaly_count=runtime['serialized_face_anomaly_count'],
                      mass_kg=part.mass_kg, center_mass_source_mm=part.center_mass_source_mm.tolist(),
                      inertia_com_kg_m2=part.inertia_com_kg_m2.tolist(), quality=part.collision_quality,
                      collision_files_sha256={p.name: sha(p) for p in part.collision_mesh_paths},
                      checks=['original STL byte hash unchanged', 'exact source-derived mass, COM and inertia',
                              'all source components remain one rigid body', 'same 0.5 mm CoACD target and native near-convex rule',
                              'union collision AABB preserves original COM-centred positions within 0.5 mm',
                              'every effective MuJoCo collision vertex hull is closed and has positive volume',
                              'serialized OBJ face anomalies are recorded separately without repairing assets'])
        records[name] = record
        (prep / f'{name}.json').write_text(json.dumps(record, indent=2) + '\n', encoding='utf-8')
        print(f"{name}: exact mass/inertia, {record['closed_source_components']} source components, {len(part.collision_mesh_paths)} convex collision meshes; PASS", flush=True)
    (prep / 'index.json').write_text(json.dumps(records, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
