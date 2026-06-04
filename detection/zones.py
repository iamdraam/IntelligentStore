from shapely.geometry import Point
from shapely.geometry.polygon import Polygon

ENTRY_ZONE = Polygon([
    (0, 300),
    (500, 300),
    (500, 700),
    (0, 700)
])

BILLING_ZONE = Polygon([
    (1500, 100),
    (1900, 100),
    (1900, 800),
    (1500, 800)
])


def inside_zone(x, y, polygon):
    return polygon.contains(Point(x, y))