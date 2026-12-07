"""Prepare rigid assemblies componentwise after native multi-solid CoACD failure.

Original STL, mass, inertia and body frame are unchanged. Each closed component
uses the simulator's existing near-convex rule or native 0.5 mm CoACD call.
"""
import os
for _key in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_key] = '1'
from pathlib import Path
import json
import shutil
import hashlib
import numpy as np
import dashas_drop_sim.geometry as geometry

ROOT = Path(__file__).resolve().parents[1] / 'outputs/industrial-components-20261207'
SOURCE = Path('C:/Users/Shieff/Documents/DropSim/IndustrialWorkpieces_STL')
PARTS = ('Connector', 'MetalBracket', 'WagoConnector')


def sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def main():
    original_decompose, original_quality = geometry._convex_parts, geometry._quality
    prep = ROOT / 'geometry_preparation'
    prep.mkdir(exist_ok=True)
    shutil.copyfile(__file__, prep / Path(__file__).name)
    records = {}
    for name in PARTS:
        source, mesh = SOURCE / f'{name}.stl', ROOT / 'inputs' / f'{name}.stl'
        if not mesh.exists():
            shutil.copyfile(source, mesh)
        assert sha(source) == sha(mesh)
        detail = []

        def decompose(centered_m, volume_gap):
            components = list(centered_m.split(only_watertight=False))
            assert sum(len(c.faces) for c in components) == len(centered_m.faces)
            hulls = []
            for index, component in enumerate(components):
                geometry._validate_solid(component, mesh)
                hull_volume = float(component.convex_hull.volume)
                gap = max(0., (hull_volume - float(component.volume)) / hull_volume)
                print(f'{name}: component {index + 1}/{len(components)}, {len(component.faces)} triangles, gap {gap:.6f}', flush=True)
                parts, method = original_decompose(component, gap)
                hulls.extend(parts)
                source_volume_mm3 = float(component.volume) * 1e9
                collision_volume_mm3 = float(sum(part.volume for part in parts)) * 1e9
                detail.append(dict(component=index, triangles=len(component.faces), method=method,
                                   source_volume_mm3=source_volume_mm3, convexity_gap_fraction=gap,
                                   collision_parts=len(parts), collision_summed_volume_mm3=collision_volume_mm3,
                                   collision_summed_volume_relative_error=(collision_volume_mm3 - source_volume_mm3) / source_volume_mm3))
            return hulls, 'componentwise_native_coacd'

        def quality(original_mm, centered_m, parts, method):
            result = original_quality(original_mm, centered_m, parts, method)
            result.update(coacd_threshold_mm=geometry._COACD_THRESHOLD_M * 1000.,
                          preparation='closed connected components decomposed independently; all collision meshes remain one rigid body',
                          component_preparation=detail, helper_sha256=sha(__file__),
                          original_stl_unchanged=True, original_mass_and_inertia_preserved=True)
            return result

        geometry._convex_parts, geometry._quality = decompose, quality
        cache = ROOT / 'runs' / name / '.mesh_cache'
        part = geometry.prepare_part(mesh, cache, 1.15)
        original = geometry._load_mesh(mesh)
        expected_inertia = np.asarray(original.moment_inertia) * 1.15e-12
        expected_inertia = .5 * (expected_inertia + expected_inertia.T)
        assert part.mass_kg == float(original.volume * 1.15 * 1e-6)
        assert np.array_equal(part.inertia_com_kg_m2, expected_inertia)
        assert np.array_equal(part.center_mass_source_mm, original.center_mass)
        assert sha(source) == sha(mesh)
        record = dict(mesh_sha256=sha(mesh), helper_sha256=sha(__file__),
                      source_dimensions_mm=original.extents.tolist(), source_volume_mm3=float(original.volume),
                      mass_kg=part.mass_kg, center_mass_source_mm=part.center_mass_source_mm.tolist(),
                      inertia_com_kg_m2=part.inertia_com_kg_m2.tolist(), quality=part.collision_quality,
                      collision_files_sha256={p.name: sha(p) for p in part.collision_mesh_paths})
        records[name] = record
        (prep / f'{name}.json').write_text(json.dumps(record, indent=2) + '\n', encoding='utf-8')
        print(f'{name}: geometry prepared with {len(part.collision_mesh_paths)} collision parts; mass/inertia exact', flush=True)
    (prep / 'index.json').write_text(json.dumps(records, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
