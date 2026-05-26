import hydro_toolbox.numerics.root_finding
from hydro_toolbox.constants import G
from hydro_toolbox.geometry.trapezoidal import TrapezoidalSection

def critical_depth(b, m, Q,
                   alpha=1.0,
                   h_min=0.0001,
                   h_max=100.0):
    """
    计算梯形渠道临界水深

    参数：
    b : 底宽
    m : 侧坡系数
    Q : 流量
    alpha : 能量修正系数

    返回：
    hc : 临界水深
    """

    section = TrapezoidalSection(b, m)
    
    def f(h):
        B = section.top_width(h)
        A = section.area(h)

        return A ** 3 / B - alpha * Q ** 2 / G

    return hydro_toolbox.numerics.root_finding.bisection(f, h_min, h_max)