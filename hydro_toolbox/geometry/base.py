from abc import ABC, abstractmethod

class Section(ABC):
    """
    Base class for channel cross-sections.
    """

    @abstractmethod
    def area(self, h: float) -> float:
        """
        Flow area.
        """
        pass

    @abstractmethod
    def wetted_perimeter(self, h: float) -> float:
        """
        Wetted perimeter.
        """
        pass

    @abstractmethod
    def top_width(self, h: float) -> float:
        """
        Water surface width.
        """
        pass

    def hydraulic_radius(self, h: float) -> float:
        """
        Hydraulic radius.
        """

        A = self.area(h)
        P = self.wetted_perimeter(h)

        return A / P

    def hydraulic_depth(self, h: float) -> float:
        """
        Hydraulic depth.
        """

        A = self.area(h)
        T = self.top_width(h)

        return A / T
