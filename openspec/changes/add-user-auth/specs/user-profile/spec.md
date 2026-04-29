## ADDED Requirements

### Requirement: Quiz results associate with logged-in user
The system SHALL associate quiz answers and results with the authenticated user's account.

#### Scenario: Submit answers as logged-in user
- **WHEN** an authenticated user submits quiz answers
- **THEN** the system stores `user_id` in the `user_answers` table

#### Scenario: View personal quiz history
- **WHEN** an authenticated user requests their quiz history
- **THEN** the system returns only the quizzes submitted by that user

### Requirement: Error notebook isolates by user
The system SHALL store error notebook entries per user, so each user sees only their own mistakes.

#### Scenario: Error recorded with user ID
- **WHEN** an authenticated user makes a mistake on a quiz question
- **THEN** the error is saved to `error_notebook` with the user's `user_id`

#### Scenario: View personal error book
- **WHEN** an authenticated user visits the error notebook page
- **THEN** the system shows only their own error entries

### Requirement: Assessment records associate with user
The system SHALL link AI assessment reports to the authenticated user.

#### Scenario: Assessment recorded with user ID
- **WHEN** a quiz is completed by an authenticated user
- **THEN** the AI assessment result is saved with the user's `user_id`

#### Scenario: View personal assessment history
- **WHEN** an authenticated user requests past assessments
- **THEN** the system returns only their own assessment records
