import hydro_toolbox.open_channel.manning as manning
import hydro_toolbox.open_channel.critical as critical
import hydro_toolbox.open_channel.gvf as gvf
import hydro_toolbox.open_channel.profiles as profiles

b = 20
m = 2.5
n = 0.025
i = 0.0001
Q = 160
L = 41000
h_downstream = 6.0
dh = -0.05

h_0 = manning.normal_depth(b, m, n, i, Q)
h_c = critical.critical_depth(b, m, Q)
x, h = gvf.compute_backwater_profile(b, m, n, i, Q, L, h_downstream, dh)
h_x = h[-2] + (h[-1] - h[-2]) * (L - x[-2]) / (x[-1] - x[-2])
profile = profiles.profile_type(b, m, n, i, Q, h_x)

print("距下游断面距离 (m) | 水深 (m)")
for xi, hi in zip(x, h):
    print(f"{xi:.0f} | {hi:.2f}")
print(f"水流剖面类型: {profile}")
print(f"正常水深: {h_0:.2f} m")
print(f"临界水深: {h_c:.2f} m")
print(f"上游断面水深: {h_x:.2f} m")