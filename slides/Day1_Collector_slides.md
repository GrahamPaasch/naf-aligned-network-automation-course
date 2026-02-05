# Day 1 Slides / Talk Track — Collector

## Why Collector is its own block

- Reading the network is *operationally safer* than writing
- But “read” can still harm you (rate limits, CPU spikes, credential sprawl)
- Collectors must be:
  - repeatable
  - testable (fixtures)
  - normalized
  - audited (raw artifacts)

## Interfaces and data sources

- CLI/SSH
- REST APIs
- NETCONF/RESTCONF
- SNMP
- Syslog
- Streaming telemetry
- Flow (NetFlow/sFlow)
- Packet captures / traces (advanced)

## Non-negotiables for Day 1

- A single `Observation` schema
- Saved raw artifacts per run
- Normalization layer
- Unit tests for parsers/normalizers

