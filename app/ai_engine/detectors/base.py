"""
DetectorInterface re-export point for concrete detectors -- kept here so
detector implementations import from a stable local path rather than
reaching into app.domain.interfaces directly, per Interface Segregation.
"""
from app.domain.interfaces.detector import DetectorInterface

__all__ = ["DetectorInterface"]
