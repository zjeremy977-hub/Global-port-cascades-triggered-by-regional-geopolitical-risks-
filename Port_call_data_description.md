# Port-call (voyage) data: general information

*Global port cascades triggered by regional geopolitical risks*

## 1. Source

- **Provider:** Bomao Xin (Beijing) Technology Co., Ltd. (BOMAO), under a commercial licence. The data are not publicly available (see the paper's Data Availability statement).
- **Content:** AIS-derived voyage records of container vessels. Each record is one voyage leg: a vessel leaving a port of departure and calling at a port of arrival.

## 2. Data items of the voyage / port-call records

| Item | Format / unit | Description |
|---|---|---|
| Voyage number | text | Voyage number |
| Voyage ID | text or integer | Unique identifier of the voyage leg |
| MMSI | integer, 9 digits | Maritime Mobile Service Identity of the vessel |
| Departure port | text | Name of the port of departure |
| Departure port ID | integer | ID of the port of departure; links to the port attribute table |
| Departure country | text | Country of the port of departure |
| Departure time | date and time | Actual time of departure from the port of departure |
| Arrival port | text | Name of the port of arrival |
| Arrival port ID | integer | ID of the port of arrival; links to the port attribute table |
| Arrival country | text | Country of the port of arrival |
| Anchoring time | date and time | Time the vessel anchored at the port of arrival |
| Berthing time | date and time | Time the vessel berthed at the port of arrival |
| Estimated time of arrival (ETA) | date and time | Estimated time of arrival at the port of arrival |
| Sailing distance | float, nautical miles | Sailing distance of the voyage leg |
| Voyage duration | float, hours | Duration of the voyage leg |
| Deadweight tonnage (DWT) | float, tonnes | Deadweight tonnage of the vessel |
| TEU capacity | float, TEU | Container capacity of the vessel |

## 3. How the data items are used

- **Network (2022):** links join the departure port and arrival port in either direction. The link weight is the sum of TEU capacity over all voyages on the link, and the link distance is the mean sailing distance. Records are dropped if an item is missing, if the departure and arrival port are the same, or if the sailing distance, TEU capacity or voyage duration is not positive.
- **Validation (2026):** the call time at the port of arrival is the berthing time; where that is missing, the anchoring time; where both are missing, the ETA. Calls are counted per port and per day (or week).
