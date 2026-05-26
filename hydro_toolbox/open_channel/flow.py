from dataclasses import dataclass

from hydro_toolbox.constants import G
from hydro_toolbox.geometry.base import Section


@dataclass
class OpenChannelFlow:
    """
    Open channel flow state.
    """

    Q: float

    def velocity(self, section: Section, h: float) -> float:
        """
        Mean velocity.
        """

        A = section.area(h)

        return self.Q / A

    def chezy_number(self, section: Section, h: float, n: float) -> float:
        """
        Chezy number.
        """

        R = section.hydraulic_radius(h)

        return R ** (1 / 6) / n
    
    def froude_number(self, section: Section, h: float) -> float:
        """
        Froude number.
        """

        v = self.velocity(section, h)

        D = section.hydraulic_depth(h)

        return v / (G * D) ** 0.5

    def friction_slope(self, section: Section, h: float, n: float) -> float:
        """
        Friction slope.
        """

        v = self.velocity(section, h)

        R = section.hydraulic_radius(h)

        return (n * v / R ** (2 / 3)) ** 2
    
    def specific_energy(self, section: Section, h: float) -> float:
        """
        Specific energy.
        """

        v = self.velocity(section, h)

        return h + v**2 / (2 * G)