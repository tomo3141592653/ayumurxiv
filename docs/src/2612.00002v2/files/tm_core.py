# smuthi（T行列・多粒子散乱）で凝集体の吸収・散乱・非対称因子を出す。向きは入射方向を球面上に散らして平均
import numpy as np, smuthi.simulation, smuthi.initial_field, smuthi.layers, smuthi.particles
import smuthi.postprocessing.far_field as ff
import smuthi.utility.logging as slog
def cross_sections(X_nm, r_nm, m, lam, lmax=2, ndir=4, seed=0):
    """X_nm: 粒の中心(nm)。m: n+ik（吸収は正の虚部）。戻り値 Cabs, Csca, g（nm^2）"""
    rng = np.random.default_rng(seed)
    ls = smuthi.layers.LayerSystem(thicknesses=[0, 0], refractive_indices=[1, 1])
    out = []
    for k in range(ndir):
        # 入射の向きの代わりに粒の配置を回す（入射は常に +z）
        Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        Y = X_nm @ Q.T
        parts = [smuthi.particles.Sphere(position=list(p), refractive_index=m, radius=r_nm, l_max=lmax) for p in Y]
        for pol in (0, 1):
            f = smuthi.initial_field.PlaneWave(vacuum_wavelength=lam, polar_angle=0, azimuthal_angle=0, polarization=pol)
            with slog.LoggerMuted():
                sim = smuthi.simulation.Simulation(layer_system=ls, particle_list=parts, initial_field=f,
                                                   solver_type='gmres', solver_tolerance=1e-5, store_coupling_matrix=True,
                                                   log_to_terminal=False)
                sim.run()
                dcs = ff.scattering_cross_section(initial_field=f, particle_list=parts, layer_system=ls)
                Csca = dcs.integral()[0] + dcs.integral()[1]
                # 非対称因子: ∫ cosθ dCsca / Csca（上下の半球をまとめた角度の格子で）
                I = dcs.signal[0] + dcs.signal[1]
                th = dcs.polar_angles; ph = dcs.azimuthal_angles
                w = np.trapz(I, ph, axis=1)
                g = np.trapz(w * np.sin(th) * np.cos(th), th) / np.trapz(w * np.sin(th), th)
                ext = ff.extinction_cross_section(initial_field=f, particle_list=parts, layer_system=ls)
                Cext = ext.real if np.isscalar(ext) else (ext['top'] + ext['bottom']).real if isinstance(ext, dict) else float(np.real(ext))
            out.append((Cext - Csca, Csca, g))
    o = np.array(out); return o.mean(0)
