"""Audit serialized mesh faces separately from effective MuJoCo vertex hulls."""
from pathlib import Path
from dataclasses import replace
import hashlib
import json
import numpy as np
import mujoco
from scipy.spatial.transform import Rotation
from scipy.spatial import ConvexHull
import trimesh
from dashas_drop_sim.cli import _config
from dashas_drop_sim.geometry import prepare_part, _load_mesh
from dashas_drop_sim.physics import ChuteSimulator

ROOT = Path(__file__).resolve().parents[1] / 'outputs/industrial-components-20261207'
LIVE = Path('C:/Users/Shieff/Documents/DropSim')


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def main():
    import shutil
    shutil.copyfile(__file__, ROOT / 'geometry_preparation' / Path(__file__).name)
    for name in ('Connector', 'MetalBracket', 'WagoConnector'):
        mesh = ROOT / 'inputs' / f'{name}.stl'
        cfg = replace(_config(LIVE / 'configs/gui-current.json'), mesh_path=mesh,
                      output_dir=ROOT / 'runs' / name, group_poses=False, compute_stability=False,
                      belt_mode='running', belt_stop_enabled=False, catalog_repo=None,
                      catalog_push=False, observed_catalog_path=None)
        cfg.validate()
        part = prepare_part(mesh, cfg.output_dir / '.mesh_cache', 1.15)
        print(f'{name}: compiling {len(part.collision_mesh_paths)} collision meshes', flush=True)
        sim = ChuteSimulator(cfg, part)
        model = sim.model
        ids = [i for i in range(model.ngeom) if
               (mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_GEOM, i) or '').startswith('part_collision_')]
        assert len(ids) == len(part.collision_mesh_paths)
        bodies = {int(model.geom_bodyid[i]) for i in ids}
        assert len(bodies) == 1
        body = bodies.pop()
        assert int(model.body_jntnum[body]) == model.njnt == 1
        assert np.isclose(model.body_mass[body], part.mass_kg, rtol=1e-10, atol=0)
        q = np.asarray(model.body_iquat[body])
        principal_rotation = Rotation.from_quat(np.r_[q[1:], q[0]]).as_matrix()
        reconstructed_inertia = principal_rotation @ np.diag(model.body_inertia[body]) @ principal_rotation.T
        assert np.allclose(reconstructed_inertia, part.inertia_com_kg_m2, rtol=1e-8, atol=1e-18)
        assert np.allclose(model.body_ipos[body], 0, rtol=0, atol=1e-18)
        allv, anomalies = [], []
        for geom_id, path in zip(ids, part.collision_mesh_paths):
            asset = int(model.geom_dataid[geom_id])
            count, start = int(model.mesh_vertnum[asset]), int(model.mesh_vertadr[asset])
            local = np.asarray(model.mesh_vert[start:start + count], dtype=float)
            effective = ConvexHull(local)
            edges = np.sort(effective.simplices[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
            _, edge_incidence = np.unique(edges, axis=0, return_counts=True)
            assert effective.volume > 0 and np.all(edge_incidence == 2), (path.name, effective.volume)
            assert int(model.mesh_graphadr[asset]) >= 0
            q = np.asarray(model.geom_quat[geom_id])
            positioned = Rotation.from_quat(np.r_[q[1:], q[0]]).apply(local) + np.asarray(model.geom_pos[geom_id])
            allv.append(positioned)
            serialized = trimesh.load_mesh(path, process=True)
            if not serialized.is_volume or not serialized.is_convex:
                hull = serialized.convex_hull
                anomalies.append(dict(file=path.name, watertight=bool(serialized.is_watertight),
                                      winding_consistent=bool(serialized.is_winding_consistent),
                                      is_volume=bool(serialized.is_volume), is_convex=bool(serialized.is_convex),
                                      serialized_volume_m3=float(serialized.volume),
                                      vertex_hull_volume_m3=float(hull.volume),
                                      relative_volume_difference=float((hull.volume - serialized.volume) / hull.volume),
                                      interpretation='OBJ eight-decimal serialization and loader welding flags; effective MuJoCo vertex hull is closed and positive'))
        vertices = np.vstack(allv)
        aabb = np.stack((vertices.min(axis=0), vertices.max(axis=0)))
        original = _load_mesh(mesh)
        expected = (original.bounds - original.center_mass) * .001
        error = float(np.max(np.abs(aabb - expected)) * 1000.)
        assert error <= .5 + 1e-9
        record = dict(passed=True, helper_sha256=sha(__file__), source_sha256=sha(mesh),
                      collision_files_sha256={p.name: sha(p) for p in part.collision_mesh_paths},
                      collision_meshes=len(ids), mesh_assets=model.nmesh, rigid_body_id=body,
                      free_joint_count=model.njnt, compiled_mass_kg=float(model.body_mass[body]),
                      expected_mass_kg=part.mass_kg,
                      compiled_inertia_body_kg_m2=reconstructed_inertia.tolist(),
                      expected_inertia_body_kg_m2=part.inertia_com_kg_m2.tolist(),
                      compiled_collision_union_aabb_m=aabb.tolist(), source_centered_aabb_m=expected.tolist(),
                      compiled_collision_aabb_max_abs_error_mm=error,
                      all_effective_vertex_hulls_closed_positive=True,
                      all_collision_meshes_have_convex_hull_graph=True,
                      serialized_face_anomalies=anomalies, serialized_face_anomaly_count=len(anomalies),
                      physics_drops_executed=0)
        (ROOT / 'geometry_preparation' / f'{name}_mujoco_collision_audit.json').write_text(
            json.dumps(record, indent=2) + '\n', encoding='utf-8')
        print(f'{name}: runtime PASS; {len(ids)} effective hulls, AABB error {error:.9f} mm, serialized-face flags {len(anomalies)}', flush=True)


if __name__ == '__main__':
    main()
