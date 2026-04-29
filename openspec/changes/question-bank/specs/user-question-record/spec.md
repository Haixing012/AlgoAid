## ADDED Requirements

### Requirement: Record user attempts on bank questions
The system SHALL record each time a user answers a bank question, tracking their performance.

#### Scenario: First attempt recorded
- **WHEN** a user submits an answer to a question that exists in the question bank
- **THEN** the system creates a `user_question_record` with `user_id`, `question_id`, `attempt_count=1`, `correct_count` (0 or 1), `first_attempt_at`, and `last_attempt_at`

#### Scenario: Subsequent attempt updated
- **WHEN** a user answers the same bank question again
- **THEN** the system increments `attempt_count` and updates `correct_count`, `last_attempt_at`, and `last_answer_correct`

### Requirement: Track if user has seen a question
The system SHALL allow querying whether a user has already attempted a specific bank question.

#### Scenario: Check attempted status
- **WHEN** querying bank questions for a user
- **THEN** the system excludes questions the user has already attempted (when requesting un attempted only)
