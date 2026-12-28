# Telemetry in the hosting package

Services use our shared hosting package. To send telemetry, a service calls `add_telemetry()` in its startup code and sets its name and collector address. Every service must send traces, metrics and logs.

A service can pass its own exporter. Payments does, because its data goes through a redacting collector. Explicit configuration must always win over anything the package sets.

The collector needs credentials for each service. The observability team issues them on request.
