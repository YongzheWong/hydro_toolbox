from dataclasses import dataclass
from hydro_toolbox.geometry.base import Section

@dataclass
class TrapezoidalSection(Section):
    """
    梯形渠道断面

    参数：
    b : float
        底宽 (m)

    m : float
        边坡系数 (水平 : 垂直)
    """

    b: float
    m: float

    def area(self, h: float) -> float:

        return h * (self.b + self.m * h)

    def wetted_perimeter(self, h: float) -> float:

        return self.b + 2 * h * (1 + self.m ** 2) ** 0.5

    def hydraulic_radius(self, h: float) -> float:

        A = self.area(h)

        P = self.wetted_perimeter(h)

        return A / P
    
    def top_width(self, h: float) -> float:

        return self.b + 2 * self.m * h
