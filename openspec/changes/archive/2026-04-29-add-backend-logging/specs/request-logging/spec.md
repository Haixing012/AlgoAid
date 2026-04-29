## ADDED Requirements

### Requirement: HTTP request logging
The system SHALL log every incoming HTTP request with method, path, query params, status code, client IP, and processing duration.

#### Scenario: Successful request is logged
- **WHEN** a client sends any HTTP request to the API
- **THEN** the system logs the request with method, path, status code, and duration

#### Scenario: Slow request is warned
- **WHEN** a request takes longer than 3 seconds
- **THEN** the system logs a WARNING level entry with the request details and duration

### Requirement: Trace ID for request correlation
Each request SHALL be assigned a unique trace_id that propagates through all log entries within that request lifecycle.

#### Scenario: Trace ID appears in all log entries
- **WHEN** a request is processed
- **THEN** all log entries for that request SHALL include the same trace_id

### Requirement: Error request logging
The system SHALL log full error traceback when a request results in a 5xx error.

#### Scenario: Server error logs stack trace
- **WHEN** a request handler raises an unhandled exception
- **THEN** the system logs ERROR level with full traceback and request context
