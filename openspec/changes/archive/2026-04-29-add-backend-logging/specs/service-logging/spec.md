## ADDED Requirements

### Requirement: AI service call logging
The system SHALL log AI (DeepSeek) API calls including prompt length, response time, token usage (if available), and any errors.

#### Scenario: AI call success is logged
- **WHEN** the system calls the DeepSeek API
- **THEN** the system logs the prompt size, response time, and success status

#### Scenario: AI call failure is logged
- **WHEN** the DeepSeek API returns an error or times out
- **THEN** the system logs ERROR level with the error details and prompt context

### Requirement: Database operation logging
The system SHALL log SQLAlchemy queries that exceed 1 second execution time as WARNING level.

#### Scenario: Slow query is logged
- **WHEN** a database query takes longer than 1 second
- **THEN** the system logs WARNING level with the query text and execution time

### Requirement: Authentication logging
The system SHALL log user authentication events (login success, login failure, token verification, registration).

#### Scenario: Successful login is logged
- **WHEN** a user successfully logs in
- **THEN** the system logs INFO level with user email and timestamp

#### Scenario: Failed login is logged
- **WHEN** a login attempt fails due to wrong credentials
- **THEN** the system logs WARNING level with user email and failure reason

#### Scenario: Registration is logged
- **WHEN** a new user registers
- **THEN** the system logs INFO level with new user email

### Requirement: Quiz service logging
The system SHALL log quiz generation and answer submission events.

#### Scenario: Question generation starts and completes
- **WHEN** question generation starts
- **THEN** the system logs INFO with topic, difficulty, and user_id
- **WHEN** question generation completes
- **THEN** the system logs INFO with number of questions generated and source (bank/AI)
- **WHEN** question generation fails
- **THEN** the system logs ERROR with exception details

#### Scenario: Answer submission is logged
- **WHEN** a user submits answers
- **THEN** the system logs INFO with session_id, total answers, and correct count

### Requirement: Assessment service logging
The system SHALL log assessment generation events.

#### Scenario: Assessment generation is logged
- **WHEN** an AI assessment is generated after a quiz
- **THEN** the system logs INFO with session_id, score, and knowledge level
- **WHEN** assessment generation fails
- **THEN** the system logs ERROR with exception details
