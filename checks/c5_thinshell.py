"""C5: low-curvature field jump of a uniform sphere and shell vs Eqs. (50)-(51) (sympy)."""
import hashlib, json, os
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
r, a, k2rho, G, rho = sp.symbols("r a kappa2rho G rho", positive=True)
res = {}
def radial_solution(s_in, r_in):
    """Solve (1/r^2)(r^2 u')' = -s on r_in<r<a, 0 elsewhere; u regular, u(inf)=0. Returns u(0), u(r_in), u(a)."""
    C1, C2, C3 = sp.symbols("C1 C2 C3")
    u_mid = -s_in * r ** 2 / 6 + C1 / r + C2
    u_out = C3 / r
    eqs = [sp.Eq(u_mid.subs(r, a), u_out.subs(r, a)), sp.Eq(sp.diff(u_mid, r).subs(r, a), sp.diff(u_out, r).subs(r, a))]
    if r_in == 0:
        eqs.append(sp.Eq(C1, 0))
    else:  # interior constant: u' = 0 at r_in
        eqs.append(sp.Eq(sp.diff(u_mid, r).subs(r, r_in), 0))
    sol = sp.solve(eqs, [C1, C2, C3], dict=True)[0]
    um = sp.simplify(u_mid.subs(sol))
    return sp.simplify(um.subs(r, r_in) if r_in else um.subs(r, 0)), sp.simplify(um.subs(r, a)), sol[C3]
# low curvature: R << kappa^2 rho, so nabla^2 f_R = -kappa^2 rho / 3 inside the body; Delta f_R = f_R(r) - f_R(inf) = -u
s = k2rho / 3
u0, ua, C3 = radial_solution(s, 0)
Phi_a = G * (sp.Rational(4, 3) * sp.pi * rho * a ** 3) / a
sub = {k2rho: 8 * sp.pi * G * rho}
res["sphere"] = {"u_centre_over_k2rho_a2": str(sp.simplify(u0 / (k2rho * a ** 2))), "u_surface_over_k2rho_a2": str(sp.simplify(ua / (k2rho * a ** 2))),
                 "u_surface_equals_two_thirds_Phi": sp.simplify(ua.subs(sub) - sp.Rational(2, 3) * Phi_a) == 0,
                 "exterior_u_equals_2GM_over_3r": sp.simplify(C3.subs(sub) - sp.Rational(2, 3) * G * sp.Rational(4, 3) * sp.pi * rho * a ** 3) == 0}
ui, ua2, C3s = radial_solution(s, sp.Rational(9, 10) * a)
res["shell_0.9a_to_a"] = {"u_inner_over_k2rho_a2": str(sp.nsimplify(sp.simplify(ui / (k2rho * a ** 2)))), "u_surface_over_k2rho_a2": str(sp.simplify(ua2 / (k2rho * a ** 2))),
                          "u_inner_float": float(sp.simplify(ui / (k2rho * a ** 2))), "u_surface_float": float(sp.simplify(ua2 / (k2rho * a ** 2)))}
res["eq51_prefactor"] = 1
res["ratio_eq51_to_max_low_curvature_jump_sphere"] = float(1 / sp.simplify(u0 / (k2rho * a ** 2)))
res["ratio_eq51_to_global_criterion_sphere"] = float(1 / sp.simplify(ua / (k2rho * a ** 2)))
res["_script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
json.dump(res, open(os.path.join(HERE, "out", "c5_thinshell.json"), "w"), indent=1)
print(json.dumps(res["sphere"]), res["ratio_eq51_to_max_low_curvature_jump_sphere"])
