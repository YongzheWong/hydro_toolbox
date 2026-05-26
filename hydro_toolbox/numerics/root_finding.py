from hydro_toolbox.constants import (
    EPS,
    MAX_ITER
    )

def bisection(f, x_min, x_max,
              tol=EPS,
              max_iter=MAX_ITER):
    """
    通用二分法求根

    参数:
    f : 函数
    x_min : 下界
    x_max : 上界
    tol : 精度
    max_iter : 最大迭代次数

    返回:
    x_mid : 方程根
    """

    if f(x_min) * f(x_max) > 0:
        raise ValueError("区间内不存在根")

    for _ in range(max_iter):

        x_mid = (x_min + x_max) / 2

        if abs(f(x_mid)) < tol:
            return x_mid
        
        if f(x_min) * f(x_mid) < 0:
            x_max = x_mid

        else:
            x_min = x_mid

    return x_mid
