## ADDED Requirements

### Requirement: User can register with email and password
The system SHALL allow a new user to create an account using email and password.

#### Scenario: Successful registration
- **WHEN** user submits email and password (min 6 chars) to `/api/auth/register`
- **THEN** the system returns a success response with user info and JWT token

#### Scenario: Duplicate email registration
- **WHEN** user submits an email that already exists
- **THEN** the system returns 409 Conflict with error message "邮箱已被注册"

#### Scenario: Invalid email format
- **WHEN** user submits an invalid email format
- **THEN** the system returns 422 validation error

#### Scenario: Password too short
- **WHEN** user submits a password with fewer than 6 characters
- **THEN** the system returns 422 validation error

### Requirement: User can login with email and password
The system SHALL authenticate a user by email and password, returning a JWT token.

#### Scenario: Successful login
- **WHEN** user submits correct email and password to `/api/auth/login`
- **THEN** the system returns a JWT token (expires in 7 days) and user info

#### Scenario: Wrong password
- **WHEN** user submits correct email but wrong password
- **THEN** the system returns 401 with error message "邮箱或密码错误"

#### Scenario: Non-existent email
- **WHEN** user submits an email that is not registered
- **THEN** the system returns 401 with error message "邮箱或密码错误"

### Requirement: Authenticated user can access protected endpoints
The system SHALL verify JWT token on protected API routes and reject invalid/expired tokens.

#### Scenario: Valid token access
- **WHEN** user sends request with valid JWT token in `Authorization: Bearer <token>` header
- **THEN** the system processes the request and returns the expected response

#### Scenario: Missing token
- **WHEN** user sends request without Authorization header
- **THEN** the system returns 401 with error message "未登录"

#### Scenario: Expired token
- **WHEN** user sends request with an expired JWT token
- **THEN** the system returns 401 with error message "登录已过期，请重新登录"

### Requirement: User can get current user info
The system SHALL provide an endpoint for the authenticated user to retrieve their profile.

#### Scenario: Get profile
- **WHEN** authenticated user requests `GET /api/auth/me`
- **THEN** the system returns the user's email, registration date, and total quiz count

### Requirement: User model stores email, hashed password, and timestamps
The system SHALL store user credentials securely in the database.

#### Scenario: Password is hashed
- **WHEN** a new user registers
- **THEN** the password is hashed using bcrypt before storage, never stored in plaintext

#### Scenario: Email is unique
- **WHEN** a user registers
- **THEN** the email column MUST have a unique constraint
