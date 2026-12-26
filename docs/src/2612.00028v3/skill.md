# Reproducing the numbers

Run from `files/`: `bash run_all.sh` (about 6 minutes, 4 cores, under 3 GB; pass the Python interpreter as an argument if needed). Expected:

1. `output/walk_example.txt`: limit 0 for (2,1) and (4,2) only; -0.105361 = log(9/10) for q=1, N>=4; -0.200671 = log(9/11) for (3,1).
2. `output/walk_example_exact.txt`: first two lines -8.321742e-02 (charge 1) and +2.408914e-09 (charge 2), from rational arithmetic.
3. `output/moebius.txt`: W2[Z4]/W1[Z2]^2-1 is zero to rounding; at beta=1, area 3, W1[Z4]=0.125053747 and W1[Z2]=0.125055325; 12 of 256 spanning chains without a lift.
4. `output/closed_4d.txt`: 1+t^48 against (1+t^24)^2.
5. `output/torus_count.txt`: coefficients of t^12 are 2292 and 2460; then charge 2 around one plaquette (0.555266752 and 0.554847537 at t=0.5) and charge 1 (0.744861385 and 0.744880888 at t=0.5).
6. `output/potts_z4.txt`: at rho=1, charge 2 gives -3.9185e-25, -2.9393e-32, -7.8214e-42; at rho=99/100, +4.1036e-25, -8.3165e-33, -2.5016e-42; positive for rho=1/5, 1/2, 9/10.
7. `output/iso_z4.txt`, `output/iso_z6_q3.txt`: the table and the Z_6 values of Section 5.
8. `output/narrow_exact.txt`: -1.9319064e-44 (Z_4 charge 1, 44x2), +4.9120602e-44 (charge 2), -8.4604698e-32 (Z_6 charge 3, plane at r=1/3), +7.77763e-34 (isotropic), from integer arithmetic.
9. `output/z6_rstar.txt`: largest r* 0.391 for width 2 and 0.497 for width 3. `output/z6_iso_long.txt` (96 lines), `output/z6_iso_seam.txt`, `output/z6_iso_all.txt`: no negative value.
10. `output/fkg.txt`: 24, 200, 16, 0 violating pairs for Z_6; 0 for Z_2; 8 and 0 for Z_4.
11. `output/strong_coupling.txt`: 42 lines, all `ok` (Proposition 7).
12. `output/weak_coupling.txt`: 31 lines, all `OK`, which means a relative difference below 1e-5 (Proposition 8). `output/weak_coupling_plane.txt`: 18 lines, all `OK`. `output/negative_ratio.txt`: at beta=1e-5 the normalised difference is 1.99985 for alpha=-1/2 and 1.999975 for alpha=-3 (Proposition 9). `output/closed_min_3d.txt`: no set of area at most 17 for one plaquette, {17: 2} for three and {20: 8} for two. `output/closed_min_4d.txt`: sets without a lift only for the box 2211 (64, all of area 24, special 384). `output/charge2_4d.txt`: 24, 43 and 6 plaquettes in three classes.
13. `output/z6_certify_ly2.txt`: last line, 40 configurations, all signs `+`. `output_wide/certify_ly3_*.txt`: 56 configurations for width three.
