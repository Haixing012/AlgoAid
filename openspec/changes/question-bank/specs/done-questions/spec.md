## ADDED Requirements

### Requirement: User can view their answered questions
The system SHALL provide a page for authenticated users to review all questions they have attempted, along with their answers and results.

#### Scenario: View done questions list
- **WHEN** an authenticated user navigates to the done questions page
- **THEN** the system displays a paginated list of questions they have attempted, showing question text, their answer, correct answer, and whether they were correct

#### Scenario: Filter by topic
- **WHEN** the user selects a topic filter on the done questions page
- **THEN** the system shows only questions from that topic

#### Scenario: Filter by correct/wrong
- **WHEN** the user selects a correct/wrong filter
- **THEN** the system shows only questions answered correctly or incorrectly accordingly

### Requirement: API for done questions
The system SHALL provide a `GET /api/user/questions/done` endpoint returning the user's attempted questions.

#### Scenario: Returns paginated results
- **WHEN** an authenticated user requests `GET /api/user/questions/done?page=1&per_page=20`
- **THEN** the system returns paginated results with total count, question details, and user's answer
