"""
DetectorInterface -- the contract every CV detection algorithm implements
(Template Matching, ORB, AKAZE, Histogram, Edge, OCR context). Implemented
under app/ai_engine/detectors/ in the AI engine implementation phase.
"""

from abc import ABC, abstractmethod
from typing import Any


class DetectorInterface(ABC):
    @abstractmethod
    async def detect(self, page_image: Any, reference_image: Any) -> list[dict]:
        """
        Returns a list of candidate detections, each with a bounding box and
        a 0-1 confidence score specific to this algorithm. Fused into a
        final_confidence by app/ai_engine/fusion.py.
        """
        ...
