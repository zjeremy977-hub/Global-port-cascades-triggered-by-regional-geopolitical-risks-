# -*- coding: utf-8 -*-
"""
Regional geopolitical instability index (RGII) of ports.

Every political-violence event influences a port through a raised-cosine
kernel of the great-circle distance d between the event and the port:

    f(d) = 0.5 * (1 + cos(pi * d / D))   for 0 <= d < D
    f(d) = 0                             for d >= D

so an event at the port contributes 1, an event at D/2 contributes 0.5, and
events at or beyond the cutoff radius D contribute nothing. The RGII of a
port is the sum of f over all events:

    RGII_i = sum_e f(d_ie)

The plain number of events within D is returned alongside for reference.
In the paper the index is used only to choose seed ports for the
conflict scenarios; it does not enter the cascade model.
"""

from typing import Iterable, Tuple

import numpy as np
import pandas as pd

EARTH_RADIUS_KM = 6371.0088  # mean Earth radius


def haversine_km(lat1, lon1, lat2, lon2):
    """Great-circle distance in km; all coordinates in degrees, broadcastable."""
    lat1, lon1, lat2, lon2 = map(np.radians, (lat1, lon1, lat2, lon2))
    a = (np.sin((lat2 - lat1) / 2.0) ** 2
         + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2.0) ** 2)
    return 2.0 * EARTH_RADIUS_KM * np.arcsin(np.sqrt(a))


def raised_cosine(d, D: float):
    """Raised-cosine kernel f(d) with cutoff radius D (same unit as d)."""
    d = np.asarray(d, dtype=float)
    w = 0.5 * (1.0 + np.cos(np.pi * d / D))
    return np.where(d < D, w, 0.0)


def select_events(events: pd.DataFrame,
                  year: int,
                  event_types: Iterable[str],
                  year_col: str,
                  type_col: str,
                  lat_col: str,
                  lon_col: str) -> pd.DataFrame:
    """Events of the given year and event types that have coordinates.

    Works with an ACLED export; pass the column names used in your file.
    """
    mask = (events[year_col] == year) & (events[type_col].isin(list(event_types)))
    out = events.loc[mask, [lat_col, lon_col, type_col]].dropna(subset=[lat_col, lon_col])
    return out.astype({lat_col: float, lon_col: float})


def compute_rgii(port_lat, port_lon, event_lat, event_lon,
                 D: float) -> Tuple[np.ndarray, np.ndarray]:
    """RGII and event count within D for each port.

    Parameters
    ----------
    port_lat, port_lon : port coordinates (degrees), one value per port.
    event_lat, event_lon : event coordinates (degrees), one value per event.
    D : cutoff radius in km.

    Returns
    -------
    rgii : array, accumulated raised-cosine influence per port.
    n_events : array, number of events closer than D to each port.
    """
    port_lat = np.asarray(port_lat, dtype=float)
    port_lon = np.asarray(port_lon, dtype=float)
    ev_lat = np.asarray(event_lat, dtype=float)
    ev_lon = np.asarray(event_lon, dtype=float)
    rgii = np.empty(len(port_lat), dtype=float)
    n_events = np.empty(len(port_lat), dtype=int)
    for i in range(len(port_lat)):
        d = haversine_km(port_lat[i], port_lon[i], ev_lat, ev_lon)
        n_events[i] = int((d < D).sum())
        rgii[i] = float(raised_cosine(d, D).sum())
    return rgii, n_events
