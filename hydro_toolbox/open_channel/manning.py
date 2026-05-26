import hydro_toolbox.numerics.root_finding
from hydro_toolbox.geometry.trapezoidal import TrapezoidalSection

def normal_depth(b, m, n, i, Q,
                 h_min=0.0001,
                 h_max=100.0):
    """
    计算梯形渠道正常水深

    参数：
    b : 底宽(m)
    m : 边坡系数
    n : 曼宁糙率
    i : 底坡
    Q : 流量(m^3/s)

    返回：
    h_0 : 正常水深(m)
    """

    section = TrapezoidalSection(b, m)
    
    def f(h):
        A = section.area(h)
        R = section.hydraulic_radius(h)

        return (1 / n) * R ** (2 / 3) * A * i ** 0.5 - Q

    return hydro_toolbox.numerics.root_finding.bisection(f, h_min, h_max)