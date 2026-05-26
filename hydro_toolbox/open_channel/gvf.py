from hydro_toolbox.geometry.trapezoidal import TrapezoidalSection
from hydro_toolbox.open_channel.flow import OpenChannelFlow
from hydro_toolbox.constants import EPS
def compute_backwater_profile(
        b, m, n, i, Q, L, h_downstream, dh, eps=EPS
        ):
    section = TrapezoidalSection(b, m)
    flow = OpenChannelFlow(Q)

    x = [0]
    h = [h_downstream]
    s_total = 0

    h1 = h_downstream

    while s_total < L:
        h2 = h1 + dh

        if h2 <= 0:
            raise ValueError("Water depth <= 0, check your parameters.")
        
        E1 = flow.specific_energy(section, h1)
        E2 = flow.specific_energy(section, h2)

        dE = E2 - E1

        J1 = flow.friction_slope(section, h1, n)
        J2 = flow.friction_slope(section, h2, n)

        J_avg = (J1 + J2) * 0.5

        denominator = i - J_avg

        if abs(denominator) < eps:
            raise ValueError("i - J \\approx 0")
        
        dS = dE / denominator

        s_total += abs(dS)

        x.append(s_total)
        h.append(h2)

        h1 = h2

    return x, h