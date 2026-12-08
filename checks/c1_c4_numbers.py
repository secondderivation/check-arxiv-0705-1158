"""C1-C4: scale, field-relation, Compton-wavelength, solar-system and galactic-bound numerics (sympy + mpmath)."""
import hashlib, json, os
import sympy as sp
import mpmath as mp
mp.mp.dps = 30
HERE = os.path.dirname(os.path.abspath(__file__))
PV = json.load(open(os.path.join(HERE, "..", "paper_values.json")))
K = PV["constants_cgs"]
G, c, Mpc, pc, rsun, GMsun = (mp.mpf(str(K[k])) for k in ("G", "c", "Mpc", "pc", "r_sun", "GM_sun"))
H100 = mp.mpf(1e7) / Mpc  # 100 km/s/Mpc in s^-1
res = {}

def match(x, printed, sig):
    """True if x rounds to printed at `sig` significant figures."""
    return float(mp.nstr(x, sig)) == float(mp.nstr(mp.mpf(str(printed)), sig))

# ---- C1 ----
Om, n = sp.symbols("Omega_m n", positive=True)
R0m2 = 3 * (1 + 4 * (1 - Om) / Om)
res["C1"] = {"R0_over_m2_simplifies_to_12_over_Om_minus_9": sp.simplify(R0m2 - (12 / Om - 9)) == 0,
             "R0_over_m2_at_0.24": float(R0m2.subs(Om, sp.Rational(24, 100)))}
omh2 = mp.mpf("0.13")
m_inv_Mpc = (c / H100) / mp.sqrt(omh2) / Mpc
rhobar0 = 3 * H100 ** 2 / (8 * mp.pi * G) * omh2  # g cm^-3
coef = rhobar0 / (3 * mp.mpf("1e-24"))
res["C1"].update({"m_inverse_Mpc": float(m_inv_Mpc), "m_inverse_matches_8315": match(m_inv_Mpc, 8315, 4),
                  "rhobar0_g_cm3": float(rhobar0), "fRg_coefficient": float(coef),
                  "fRg_coefficient_matches_8.14e-7": match(coef, 8.14e-7, 3)})
# symbolic check of the ratio relation: f_R ~ R^-(n+1)  ->  (f_Rg/f_R0)^(1/(n+1)) = R0/R_g
R, Rg, R0, A = sp.symbols("R R_g R_0 A", positive=True)
fR = lambda r: -A * r ** (-(n + 1))
res["C1"]["ratio_relation_holds"] = sp.simplify(sp.powsimp((fR(Rg) / fR(R0)) ** (1 / (n + 1)), force=True) - R0 / Rg) == 0

# ---- C2 ----
fRR = sp.diff(-A * R ** (-(n + 1)), R)  # d f_R / dR
res["C2"] = {"fRR_equals_(n+1)|fR|/R": sp.simplify(fRR - (n + 1) * A * R ** (-(n + 1)) / R) == 0}
# lambda^2 = 3 (n+1) |f_R0| (coef X / rho')^(n+1) * (m^-2) * coef / rho'   with X = (R0/m^2)(Omh2/0.13), rho' = rho/1e-24
# m^-2 * coef/rho' = 1/R since R = 3 m^2 rho/rhobar0.  Prefactor with (coef)^((n-1)/2) pulled out:
lam_pref_pc = mp.sqrt(3) * m_inv_Mpc * Mpc / pc * coef ** mp.mpf(1.5)
res["C2"].update({"prefactor_pc": float(lam_pref_pc), "prefactor_matches_10.6pc": match(lam_pref_pc, 10.6, 3),
                  "exponents_derived": {"coef": "(n-1)/2 after factoring coef^(3/2) into the prefactor",
                                        "X": "(n+1)/2", "rho": "-(n+2)/2", "f": "1/2 on (n+1)|f_R0|"}})
ns = sp.symbols("n_s")
exps = {"coef_total": sp.Rational(1, 2) * (ns + 1) + sp.Rational(1, 2), "rho_total": -sp.Rational(1, 2) * (ns + 1) - sp.Rational(1, 2)}
res["C2"]["coef_exponent_total_minus_3/2_equals_(n-1)/2"] = sp.simplify(exps["coef_total"] - sp.Rational(3, 2) - (ns - 1) / 2) == 0
res["C2"]["rho_exponent_equals_-(n+2)/2"] = sp.simplify(exps["rho_total"] + (ns + 2) / 2) == 0
def lam_rsun(nv, X, fR0=1, rho_prime=1):
    return lam_pref_pc * pc / rsun * coef ** (mp.mpf(nv - 1) / 2) * mp.sqrt((nv + 1) * fR0) * X ** (mp.mpf(nv + 1) / 2) * rho_prime ** (-mp.mpf(nv + 2) / 2)
X41 = mp.mpf(41)
v62 = lam_rsun(4, X41)
res["C2"].update({"n4_coefficient_rsun_R0m2_41_omh2_0.13": float(v62), "n4_matches_8300": match(v62, 8300, 2),
                  "n4_rho_exponent": -(4 + 2) / 2,
                  "n4_coefficient_sensitivity_omh2": {str(o): float(lam_rsun(4, X41 * mp.mpf(str(o)) / mp.mpf("0.13"))) for o in (0.12, 0.13, 0.14)},
                  "corona_base_rho_1e-15_rsun_per_sqrt_fR0": float(v62 * mp.mpf("1e9") ** -3),
                  "corona_base_order_of_magnitude_1e-23": abs(mp.log10(v62 * mp.mpf("1e9") ** -3) + 23) <= 0.5})

# ---- C3 ----
phi_sun = GMsun / (c ** 2 * rsun)
bound_fRg = mp.mpf(PV["cassini_gamma_minus_1"]) * phi_sun
res["C3"] = {"GM_over_c2_rsun": float(phi_sun), "matches_2.12e-6": match(phi_sun, 2.12e-6, 3),
             "fRg_bound": float(bound_fRg), "fRg_bound_matches_4.9e-11": match(bound_fRg, 4.9e-11, 2),
             "prefactor_from_printed_4.9e-11_and_8.14e-7": float(mp.mpf("4.9e-11") / mp.mpf("8.14e-7") ** 2),
             "prefactor_unrounded": float(bound_fRg / coef ** 2),
             "base_from_printed": float(1 / mp.mpf("8.14e-7")), "base_unrounded": float(1 / coef)}
res["C3"]["prefactor_matches_74"] = match(mp.mpf(res["C3"]["prefactor_from_printed_4.9e-11_and_8.14e-7"]), 74, 2)
res["C3"]["base_matches_1.23e6"] = match(mp.mpf(res["C3"]["base_from_printed"]), 1.23e6, 3)
res["C3"]["fR0_bound_R0m2_41_omh2_0.13"] = {str(nv): float(bound_fRg * (coef * X41) ** -(nv + 1)) for nv in (1, 2, 4)}

# ---- C4 ----
f_m = lambda x: mp.log(1 + x) - x / (1 + x)
xmax = mp.findroot(lambda x: mp.diff(lambda t: f_m(t) / t, x), 2.16)
vcoef = mp.sqrt(f_m(xmax) / xmax)
v300 = (mp.mpf(300e5) / c) ** 2
GMrs_exact = v300 / vcoef ** 2
GMrs_print = v300 / mp.mpf("0.46") ** 2
def phi_ratio(x):  # Phi_g(r)/(G M_g/r_s) at r = x r_s
    return mp.log(1 + x) / x
b = lambda GMrs, x=1: mp.mpf(2) / 3 * phi_ratio(x) * GMrs
res["C4"] = {"M_within_5.3rs_over_Mg": float(f_m(mp.mpf("5.3"))), "vmax_radius_rs": float(xmax), "vmax_coefficient": float(vcoef),
             "radius_matches_2.16": match(xmax, 2.16, 3), "coefficient_matches_0.46": match(vcoef, 0.46, 2),
             "bound_rs_exact_coef": float(b(GMrs_exact)), "bound_rs_printed_coef": float(b(GMrs_print)),
             "bound_window_for_2e-6": [1.5e-6, 2.5e-6]}
res["C4"]["bound_reproduced"] = all(1.5e-6 <= res["C4"][k] < 2.5e-6 for k in ("bound_rs_exact_coef", "bound_rs_printed_coef"))
res["C4"]["sensitivity"] = {
    "r_2.16rs": float(b(GMrs_exact, xmax)), "r_0.5rs": float(b(GMrs_exact, mp.mpf("0.5"))),
    # local criterion kappa^2 rho(r_s) r_s^2 = 8 pi G * M_g/(4 pi r_s (2 r_s)^2) * r_s^2 = G M_g/(2 r_s)
    "local_criterion_at_rs": float(GMrs_exact / 2),
    "v230_at_rs": float(b(GMrs_exact) * (mp.mpf(230) / 300) ** 2)}
res["_script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
json.dump(res, open(os.path.join(HERE, "out", "c1_c4_numbers.json"), "w"), indent=1, default=str)
print(json.dumps({k: {kk: vv for kk, vv in v.items() if isinstance(vv, bool)} for k, v in res.items() if isinstance(v, dict)}))
