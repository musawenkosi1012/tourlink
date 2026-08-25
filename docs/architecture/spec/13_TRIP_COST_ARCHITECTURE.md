# 13. Deterministic Trip Cost Architecture

All cost calculations are performed deterministically in Spring Boot Java code.

---

## Cost Calculation Formula
$$\text{Trip Total USD} = \sum_{i=1}^{N} \text{LodgingNightlyRate}_i + \sum_{j=1}^{M} \text{ActivityEntryFee}_j + \sum_{k=1}^{P} \text{TransportTransferRate}_k$$

If transport is included in the itinerary, transport cost MUST be greater than 0 and included in the trip total.
