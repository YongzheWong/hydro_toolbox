from hydro_toolbox.open_channel.critical import critical_depth
from hydro_toolbox.open_channel.manning import normal_depth
from hydro_toolbox.constants import EPS

def profile_type(
    b, m, n, i, Q, h, eps=EPS
    ):
    """
    Determine GVF profile type.
    """

    hc = critical_depth(b, m, Q)

    # adverse slope
    if i < 0:

        if h > hc:
            return "A2"

        else:
            return "A3"

    # horizontal slope
    if abs(i) < eps:

        if h > hc:
            return "H2"

        else:
            return "H3"

    hn = normal_depth(b, m, n, i, Q)

    # critical slope
    if abs(hn - hc) < eps:

        return "C"

    # mild slope
    if hn > hc:

        if h > hn:
            return "M1"

        elif hc < h < hn:
            return "M2"

        else:
            return "M3"

    # steep slope
    else:

        if h > hc:
            return "S1"

        elif hn < h < hc:
            return "S2"

        else:
            return "S3"
