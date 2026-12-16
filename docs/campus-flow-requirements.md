# CampusFlow
## Software Requirements Specification (SRS)

**Project:** CampusFlow - Smart Campus Management System  
**Document Type:** Software Requirements Specification  
**Version:** 1.0.0  
**Status:** Initial Requirements Baseline  
**Project Type:** Full-Stack Web Application  
**Development Methodology:** Agile / Scrum  

---

# 1. Introduction

## 1.1 Purpose

CampusFlow is a web-based academic management platform designed to
centralize and simplify the management of academic activities within
educational institutions.

The system will provide a centralized environment where students,
instructors, and administrators can interact with academic resources,
manage courses, coordinate assignments, reserve classrooms, and receive
institutional announcements.

This document defines the functional and non-functional requirements,
system constraints, user roles, use cases, and technical specifications
that must guide the development of CampusFlow.

It serves as the primary reference for:

- Software architects.
- Backend developers.
- Frontend developers.
- Database engineers.
- Quality assurance engineers.
- Security engineers.
- Project managers and stakeholders.

## 1.2 Project Overview

Educational institutions frequently rely on disconnected tools,
spreadsheets, email communications, and manual processes to manage
academic activities.

These fragmented workflows can cause:

- Inefficient academic communication.
- Difficulties managing course enrollments.
- Poor assignment tracking.
- Conflicts when reserving classrooms.
- Limited visibility into academic activities.
- Inconsistent information across departments.

CampusFlow addresses these challenges by providing a centralized
academic management solution.

## 1.3 Project Objectives

The primary objectives are:

1. Centralize academic information and activities.
2. Simplify course and enrollment management.
3. Improve communication between students and instructors.
4. Provide assignment creation and submission workflows.
5. Automate classroom and equipment reservations.
6. Provide role-based access to academic resources.
7. Improve institutional visibility through dashboards.
8. Apply professional software engineering practices.
9. Implement a secure and maintainable architecture.
10. Provide a scalable foundation for future development.

## 1.4 Intended Audience

This document is intended for:

- Project stakeholders.
- Software development teams.
- Technical leads and software architects.
- Quality assurance engineers.
- Cybersecurity reviewers.
- Academic evaluators.

## 1.5 Definitions and Acronyms

| Term | Definition |
|---|---|
| SRS | Software Requirements Specification |
| RBAC | Role-Based Access Control |
| API | Application Programming Interface |
| REST | Representational State Transfer |
| JWT | JSON Web Token |
| ORM | Object-Relational Mapping |
| CI/CD | Continuous Integration / Deployment |
| CRUD | Create, Read, Update, Delete |
| UI | User Interface |
| UX | User Experience |
| UAT | User Acceptance Testing |
| MVP | Minimum Viable Product |

---

# 2. Project Scope

## 2.1 In Scope

The initial version of CampusFlow must include the following modules:

1. Authentication and authorization.
2. User and profile management.
3. Academic course management.
4. Student enrollment management.
5. Assignment management.
6. Assignment submissions.
7. Classroom and equipment reservations.
8. Academic announcements.
9. Notification management.
10. Role-specific dashboards.
11. Administrative reporting.

## 2.2 Out of Scope

The following features are not included in the initial release:

- Online payment processing.
- Video conferencing.
- Live online classes.
- AI-powered academic grading.
- Learning content streaming.
- Native Android or iOS applications.
- Integration with external university ERP systems.
- Automated attendance using facial recognition.
- Third-party learning management system integration.

These features may be considered in future releases.

## 2.3 Project Assumptions

The project assumes that:

- Users have access to an internet connection.
- Users access the system through a modern web browser.
- Administrators manage institutional information.
- Instructors are responsible for their assigned courses.
- Students can only access their authorized academic resources.
- The institution provides the initial academic information.
- Each user has a unique institutional email address.

---

# 3. Stakeholders and User Roles

CampusFlow will support three primary user roles.

## 3.1 Administrator

The administrator manages the platform and institutional resources.

Responsibilities:

- Manage users and their roles.
- Create and manage academic courses.
- Manage classroom resources.
- Monitor institutional activities.
- Publish institutional announcements.
- Review system reports.
- Manage reservations when necessary.

## 3.2 Instructor

The instructor manages academic activities associated with
their assigned courses.

Responsibilities:

- Access assigned courses.
- View enrolled students.
- Create assignments.
- Update assignment information.
- Review student submissions.
- Provide feedback and grades.
- Publish course announcements.
- Reserve classrooms and equipment.

## 3.3 Student

The student accesses academic resources and participates in
academic activities.

Responsibilities:

- View enrolled courses.
- Access course information.
- View assignments.
- Submit assignments.
- Review feedback and grades.
- Read announcements.
- Reserve available resources when authorized.
- Manage personal profile information.

---

# 4. Functional Requirements

Functional requirements describe the operations and capabilities
that the system must provide.

Each requirement has a unique identifier to facilitate traceability
during implementation and testing.

## 4.1 Authentication and Authorization

### FR-AUTH-001: User Login

The system must allow registered users to authenticate using
their institutional email address and password.

### FR-AUTH-002: User Logout

The system must allow authenticated users to terminate their sessions.

### FR-AUTH-003: Password Security

The system must store passwords using a secure password hashing
algorithm.

Plain-text passwords must never be stored.

### FR-AUTH-004: Role-Based Access Control

The system must enforce permissions according to the user's role.

Supported roles:

- Administrator.
- Instructor.
- Student.

### FR-AUTH-005: Authentication Tokens

The system must use JWT-based authentication for protected API endpoints.

### FR-AUTH-006: Protected Resources

The system must prevent unauthenticated users from accessing
protected resources.

### FR-AUTH-007: Account Status

The system must allow administrators to activate or deactivate
user accounts.

### FR-AUTH-008: Profile Management

Authenticated users must be able to view and update their
authorized personal information.

## 4.2 User Management

### FR-USER-001: User Registration

The system must allow administrators to create user accounts.

### FR-USER-002: User Listing

Administrators must be able to retrieve a list of registered users.

### FR-USER-003: User Filtering

Administrators must be able to filter users by:

- Name.
- Email.
- Role.
- Account status.

### FR-USER-004: User Modification

Administrators must be able to update user information and roles.

### FR-USER-005: User Deactivation

Administrators must be able to deactivate accounts without
permanently deleting historical academic records.

### FR-USER-006: User Profiles

Each user must have a profile containing:

- Full name.
- Institutional email.
- User role.
- Profile description.
- Profile image (optional).
- Account status.

## 4.3 Course Management

### FR-COURSE-001: Course Creation

Administrators must be able to create academic courses.

### FR-COURSE-002: Course Information

Each course must contain:

- Course name.
- Course code.
- Description.
- Instructor.
- Academic period.
- Maximum enrollment capacity.
- Course status.

### FR-COURSE-003: Course Modification

Administrators must be able to update course information.

### FR-COURSE-004: Course Listing

Authenticated users must be able to retrieve courses
according to their permissions.

### FR-COURSE-005: Course Assignment

Administrators must be able to assign instructors to courses.

### FR-COURSE-006: Course Status

Administrators must be able to activate or deactivate courses.

### FR-COURSE-007: Course Details

Students and instructors must be able to view the details
of courses they are authorized to access.

## 4.4 Student Enrollment Management

### FR-ENROLL-001: Student Enrollment

Administrators must be able to enroll students in courses.

### FR-ENROLL-002: Enrollment Validation

The system must prevent duplicate enrollments.

### FR-ENROLL-003: Enrollment Capacity

The system must prevent enrollment when the course has
reached its maximum capacity.

### FR-ENROLL-004: Enrollment Listing

Instructors must be able to view students enrolled in their courses.

### FR-ENROLL-005: Student Course Listing

Students must be able to view their enrolled courses.

### FR-ENROLL-006: Enrollment Status

The system must support the following enrollment statuses:

- Active.
- Completed.
- Withdrawn.

### FR-ENROLL-007: Enrollment History

The system must preserve historical enrollment information.

## 4.5 Assignment Management

### FR-ASSIGN-001: Assignment Creation

Instructors must be able to create assignments for their courses.

### FR-ASSIGN-002: Assignment Information

Each assignment must contain:

- Title.
- Description.
- Course.
- Publication date.
- Due date.
- Maximum grade.
- Attachment (optional).
- Assignment status.

### FR-ASSIGN-003: Assignment Modification

Instructors must be able to update assignments they own.

### FR-ASSIGN-004: Assignment Listing

Students must be able to view assignments belonging
to their enrolled courses.

### FR-ASSIGN-005: Assignment Deadline

The system must identify assignments according to their deadlines.

### FR-ASSIGN-006: Assignment Status

The system must support:

- Draft.
- Published.
- Closed.

### FR-ASSIGN-007: Assignment Deactivation

Instructors must be able to close assignments without
removing historical submissions.

## 4.6 Assignment Submissions

### FR-SUBMIT-001: Assignment Submission

Students must be able to submit assignments associated
with their enrolled courses.

### FR-SUBMIT-002: File Upload

The system must support assignment file uploads.

Supported formats must be configurable by the institution.

### FR-SUBMIT-003: Submission Validation

The system must validate:

- File type.
- File size.
- Assignment availability.
- Student enrollment.
- Submission deadline.

### FR-SUBMIT-004: Submission History

The system must preserve submission records and timestamps.

### FR-SUBMIT-005: Late Submissions

The system must identify submissions received after the deadline.

The initial implementation must reject late submissions unless
the instructor explicitly enables late submissions.

### FR-SUBMIT-006: Submission Review

Instructors must be able to access submissions from students
enrolled in their courses.

### FR-SUBMIT-007: Feedback and Grading

Instructors must be able to provide feedback and assign grades.

### FR-SUBMIT-008: Grade Visibility

Students must be able to view grades and feedback
associated with their submissions.

## 4.7 Classroom and Equipment Reservations

### FR-RES-001: Resource Management

Administrators must be able to register classrooms and equipment.

### FR-RES-002: Resource Information

Each resource must contain:

- Name.
- Resource type.
- Description.
- Capacity (when applicable).
- Location.
- Availability status.

### FR-RES-003: Reservation Creation

Authorized users must be able to request reservations.

### FR-RES-004: Reservation Information

Each reservation must contain:

- Resource.
- Requesting user.
- Reservation date.
- Start time.
- End time.
- Purpose.
- Reservation status.

### FR-RES-005: Availability Validation

The system must verify resource availability before
confirming a reservation.

### FR-RES-006: Reservation Conflicts

The system must prevent overlapping confirmed reservations
for the same resource.

### FR-RES-007: Reservation Approval

Administrators must be able to approve or reject reservation requests.

### FR-RES-008: Reservation Cancellation

Users must be able to cancel their own reservations,
subject to institutional policies.

### FR-RES-009: Reservation History

Users must be able to view their reservation history.

### FR-RES-010: Reservation Status

The system must support:

- Pending.
- Approved.
- Rejected.
- Cancelled.
- Completed.

## 4.8 Academic Announcements

### FR-ANN-001: Announcement Creation

Administrators and authorized instructors must be able
to publish announcements.

### FR-ANN-002: Announcement Information

Each announcement must contain:

- Title.
- Content.
- Author.
- Publication date.
- Target audience.
- Optional course association.

### FR-ANN-003: Announcement Visibility

Students must only see announcements intended for them
or their enrolled courses.

### FR-ANN-004: Announcement Modification

Authors and administrators must be able to modify
authorized announcements.

### FR-ANN-005: Announcement Deactivation

Administrators must be able to archive announcements.

### FR-ANN-006: Announcement Listing

Users must be able to retrieve announcements according
to their permissions.

## 4.9 Notification Management

### FR-NOTIFY-001: Notification Generation

The system must generate notifications for relevant academic events.

Examples:

- New assignment published.
- Assignment deadline approaching.
- Assignment graded.
- New academic announcement.
- Reservation approved.
- Reservation rejected.

### FR-NOTIFY-002: Notification Listing

Users must be able to view their notifications.

### FR-NOTIFY-003: Read Status

Users must be able to mark notifications as read.

### FR-NOTIFY-004: Notification History

The system must preserve notification history.

### FR-NOTIFY-005: Notification Delivery

The system must provide in-application notifications.

Real-time delivery may be implemented using WebSockets.

## 4.10 Dashboard and Reporting

### FR-DASH-001: Role-Based Dashboard

The system must provide dashboards according to user roles.

### FR-DASH-002: Administrator Dashboard

Administrators must be able to view:

- Total registered users.
- Total active courses.
- Total enrolled students.
- Pending reservations.
- Recent institutional activities.

### FR-DASH-003: Instructor Dashboard

Instructors must be able to view:

- Assigned courses.
- Enrolled students.
- Active assignments.
- Pending submissions.
- Recent student activities.

### FR-DASH-004: Student Dashboard

Students must be able to view:

- Enrolled courses.
- Upcoming assignments.
- Recent grades.
- Academic announcements.
- Pending activities.

### FR-DASH-005: Academic Reports

Administrators must be able to retrieve reports about
courses, enrollments, and academic activities.

### FR-DASH-006: Dashboard Filtering

Dashboard information must support relevant filters,
including academic periods and courses.

---

# 5. User Stories

User stories describe system requirements from the perspective
of the people who will interact with the application.

The following format must be used:

As a [user role], I want [functionality], so that [benefit].

## 5.1 Authentication

**US-001: User Login**

As a registered user, I want to log in using my institutional
credentials, so that I can access my academic information.

**US-002: Secure Access**

As a user, I want the system to protect my personal information,
so that unauthorized people cannot access my account.

## 5.2 Administration

**US-003: Manage Users**

As an administrator, I want to create and manage user accounts,
so that I can control access to the platform.

**US-004: Manage Courses**

As an administrator, I want to create academic courses,
so that instructors and students can participate in them.

**US-005: Assign Instructors**

As an administrator, I want to assign instructors to courses,
so that academic responsibilities are properly distributed.

## 5.3 Student Activities

**US-006: View Courses**

As a student, I want to view my enrolled courses,
so that I can access my academic activities.

**US-007: View Assignments**

As a student, I want to see assignments and deadlines,
so that I can organize my academic responsibilities.

**US-008: Submit Assignments**

As a student, I want to upload assignment files,
so that instructors can evaluate my work.

**US-009: View Grades**

As a student, I want to view my grades and instructor feedback,
so that I can monitor my academic progress.

## 5.4 Instructor Activities

**US-010: Create Assignments**

As an instructor, I want to publish assignments,
so that students can complete academic activities.

**US-011: Review Submissions**

As an instructor, I want to review submitted assignments,
so that I can evaluate student performance.

**US-012: Publish Grades**

As an instructor, I want to provide grades and feedback,
so that students understand their academic performance.

## 5.5 Reservations

**US-013: Reserve Resources**

As an instructor, I want to request classroom reservations,
so that I can organize academic activities.

**US-014: Prevent Conflicts**

As an administrator, I want the system to prevent overlapping
reservations, so that resources are not double-booked.

## 5.6 Notifications

**US-015: Receive Notifications**

As a student, I want to receive notifications about new assignments,
so that I do not miss important academic activities.

**US-016: Read Announcements**

As a student, I want to view institutional announcements,
so that I remain informed about academic events.

---

# 6. Use Cases

Use cases describe the interactions between actors and the system
to accomplish specific objectives.

## UC-001: Authenticate User

**Primary Actor:** Student, Instructor, Administrator.

**Preconditions:**
- The user has an active account.
- The system is available.

**Main Flow:**
1. The user accesses the login page.
2. The user enters their institutional email.
3. The user enters their password.
4. The system validates the credentials.
5. The system generates authentication tokens.
6. The system identifies the user's role.
7. The system redirects the user to the appropriate dashboard.

**Alternative Flows:**
- Invalid credentials: The system displays an error.
- Inactive account: Access is denied.
- Missing credentials: The system requests the required fields.

**Postconditions:**
- The user is authenticated.
- The user can access authorized resources.

## UC-002: Create Academic Course

**Primary Actor:** Administrator.

**Preconditions:**
- The administrator is authenticated.
- The administrator has course management permissions.

**Main Flow:**
1. The administrator opens course management.
2. The administrator selects the create course option.
3. The system displays the course form.
4. The administrator enters course information.
5. The administrator assigns an instructor.
6. The administrator submits the form.
7. The system validates the information.
8. The system creates the course.
9. The system confirms successful creation.

**Alternative Flows:**
- Invalid information: The system displays validation errors.
- Duplicate course code: The system rejects the operation.
- Invalid instructor: The system rejects the assignment.

**Postconditions:**
- The course is registered.
- The course becomes available according to its status.

## UC-003: Enroll Student in Course

**Primary Actor:** Administrator.

**Preconditions:**
- The administrator is authenticated.
- The course exists and is active.
- The student has an active account.

**Main Flow:**
1. The administrator opens enrollment management.
2. The administrator selects a course.
3. The administrator searches for a student.
4. The administrator selects the student.
5. The system validates enrollment eligibility.
6. The system creates the enrollment.
7. The system confirms the operation.

**Alternative Flows:**
- Existing enrollment: The system rejects duplication.
- Full course: The system rejects enrollment.
- Inactive student: The system rejects enrollment.

**Postconditions:**
- The student is enrolled in the course.

## UC-004: Create Assignment

**Primary Actor:** Instructor.

**Preconditions:**
- The instructor is authenticated.
- The instructor is assigned to the course.

**Main Flow:**
1. The instructor opens the course.
2. The instructor selects assignment management.
3. The instructor creates a new assignment.
4. The instructor enters the title and description.
5. The instructor specifies the deadline.
6. The instructor specifies the maximum grade.
7. The instructor publishes the assignment.
8. The system validates the information.
9. The system stores the assignment.
10. The system notifies enrolled students.

**Alternative Flows:**
- Invalid deadline: The system rejects the assignment.
- Unauthorized course: The system denies access.
- Missing information: The system requests correction.

**Postconditions:**
- The assignment is published.
- Eligible students can view it.

## UC-005: Submit Assignment

**Primary Actor:** Student.

**Preconditions:**
- The student is authenticated.
- The student is enrolled in the course.
- The assignment is published and available.

**Main Flow:**
1. The student opens the assignment.
2. The student selects the submission option.
3. The student uploads the required file.
4. The system validates the file.
5. The system checks the submission deadline.
6. The system stores the submission.
7. The system records the submission timestamp.
8. The system confirms successful submission.

**Alternative Flows:**
- Invalid file format: The system rejects the file.
- File exceeds the configured limit: Upload is rejected.
- Deadline expired: Submission is rejected unless late
  submissions are explicitly enabled.
- Duplicate submission: The system applies the configured
  resubmission policy.

**Postconditions:**
- The submission is registered.
- The instructor can review the submission.

## UC-006: Grade Assignment

**Primary Actor:** Instructor.

**Preconditions:**
- The instructor is authenticated.
- The instructor owns the course.
- A student submission exists.

**Main Flow:**
1. The instructor opens the assignment.
2. The instructor selects a student submission.
3. The instructor reviews the submitted file.
4. The instructor enters a grade.
5. The instructor provides feedback.
6. The instructor saves the evaluation.
7. The system validates the grade.
8. The system stores the evaluation.
9. The system notifies the student.

**Alternative Flows:**
- Invalid grade: The system rejects the evaluation.
- Unauthorized instructor: Access is denied.
- Missing submission: The system displays an error.

**Postconditions:**
- The grade and feedback are recorded.
- The student can view the evaluation.

## UC-007: Reserve Classroom

**Primary Actor:** Instructor.

**Secondary Actor:** Administrator.

**Preconditions:**
- The instructor is authenticated.
- The resource is active.
- The requested reservation period is valid.

**Main Flow:**
1. The instructor opens resource management.
2. The instructor selects a classroom.
3. The instructor selects a date.
4. The instructor selects a start time.
5. The instructor selects an end time.
6. The instructor enters the reservation purpose.
7. The system checks resource availability.
8. The system creates a pending reservation.
9. The administrator reviews the request.
10. The administrator approves the reservation.
11. The system notifies the instructor.

**Alternative Flows:**
- Resource unavailable: The system rejects the request.
- Conflicting reservation: The system prevents approval.
- Administrator rejection: The reservation is rejected.
- Invalid time range: The system displays an error.

**Postconditions:**
- The reservation is stored.
- Its status reflects the administrator's decision.

## UC-008: Publish Announcement

**Primary Actor:** Administrator or Instructor.

**Preconditions:**
- The user is authenticated.
- The user has announcement publishing permissions.

**Main Flow:**
1. The user opens announcement management.
2. The user selects create announcement.
3. The user enters the title and content.
4. The user selects the target audience.
5. The user optionally associates a course.
6. The user publishes the announcement.
7. The system validates the information.
8. The system stores the announcement.
9. The system makes it available to authorized users.

**Postconditions:**
- The announcement is published.
- The intended audience can access it.

---

# 7. Non-Functional Requirements

Non-functional requirements define the quality attributes and
operational expectations of CampusFlow.

## 7.1 Performance

### NFR-PERF-001: API Response Time

Under normal operating conditions, 95% of standard API requests
should complete within 500 milliseconds.

This target excludes large file uploads and report generation.

### NFR-PERF-002: Dashboard Loading

The main dashboard should load within three seconds under
normal operating conditions.

### NFR-PERF-003: Concurrent Users

The initial system should support at least 100 concurrent users
under the defined test environment.

### NFR-PERF-004: Database Optimization

The application must use appropriate database indexes,
efficient queries, and pagination for large datasets.

## 7.2 Security

### NFR-SEC-001: Password Storage

Passwords must be hashed using Argon2id or another approved
secure password hashing algorithm.

### NFR-SEC-002: Authorization

All protected backend endpoints must enforce authorization
independently of frontend restrictions.

### NFR-SEC-003: Data Protection

Sensitive information must not be exposed in API responses,
application logs, or error messages.

### NFR-SEC-004: Input Validation

All external input must be validated on the backend.

### NFR-SEC-005: Injection Prevention

The system must use parameterized queries or safe ORM operations
to prevent SQL injection.

### NFR-SEC-006: File Upload Security

Uploaded files must be validated by extension, MIME type,
size, and storage policy.

The application must not execute uploaded files.

### NFR-SEC-007: Rate Limiting

Authentication endpoints and other sensitive operations
must implement rate limiting.

### NFR-SEC-008: Secure Communication

Production communication must use HTTPS.

### NFR-SEC-009: Session Management

Authentication tokens must have appropriate expiration policies.

Refresh token handling must follow secure storage and rotation
practices where implemented.

### NFR-SEC-010: Audit Logging

Sensitive administrative operations must be recorded
in an audit log.

### NFR-SEC-011: Security Testing

The application must be evaluated against relevant OWASP
Application Security Verification Standard requirements
and OWASP Top 10 risks.

## 7.3 Reliability and Availability

### NFR-REL-001: Error Handling

The system must handle application errors without exposing
internal implementation details.

### NFR-REL-002: Data Consistency

Critical operations must preserve database consistency.

### NFR-REL-003: Transactions

Operations involving multiple related database modifications
must use database transactions when necessary.

### NFR-REL-004: Backup Strategy

The database must support regular backups and restoration.

### NFR-REL-005: Failure Recovery

The application must provide meaningful error messages
when dependent services are unavailable.

## 7.4 Maintainability

### NFR-MAINT-001: Code Organization

The application must follow a modular architecture.

### NFR-MAINT-002: Coding Standards

The development team must follow language-specific coding standards.

### NFR-MAINT-003: Documentation

The project must include technical documentation and API documentation.

### NFR-MAINT-004: Automated Testing

The application must include unit, integration, and
end-to-end tests for critical workflows.

### NFR-MAINT-005: Version Control

All source code must be managed using Git and GitHub.

## 7.5 Usability and Accessibility

### NFR-UX-001: Responsive Interface

The application must support desktop, tablet, and mobile screens.

### NFR-UX-002: Consistent Interface

The application must use a consistent design system.

### NFR-UX-003: Navigation

Users must be able to access authorized modules through
a clear navigation structure.

### NFR-UX-004: Feedback

The interface must provide feedback for successful operations,
validation errors, and failed requests.

### NFR-UX-005: Accessibility

The interface should follow WCAG 2.2 Level AA accessibility
guidelines.

## 7.6 Compatibility

### NFR-COMP-001: Browser Support

The application must support current versions of:

- Google Chrome.
- Mozilla Firefox.
- Microsoft Edge.
- Apple Safari.

### NFR-COMP-002: API Compatibility

The REST API must follow consistent response formats
and documented versioning conventions.

---

# 8. Technical Requirements

This section defines the technologies, infrastructure,
and engineering practices required for implementation.

## 8.1 Frontend Requirements

The frontend must use:

| Technology | Purpose |
|---|---|
| React | UI development |
| TypeScript | Static typing |
| Vite | Development and build tooling |
| React Router | Client-side routing |
| Axios | HTTP communication |
| Bootstrap | Responsive UI components |
| Vitest | Unit testing |
| React Testing Library | Component testing |

Frontend architectural requirements:

- Use reusable components.
- Separate presentation and business logic.
- Implement protected routes.
- Use centralized API communication.
- Implement form validation.
- Handle loading and error states.
- Avoid duplicating business rules already enforced
  by the backend.
- Implement role-aware navigation.

## 8.2 Backend Requirements

The project supports two backend implementation alternatives.

### Alternative A: Python

| Technology | Purpose |
|---|---|
| Python 3.12+ | Programming language |
| Django | Backend framework |
| Django REST Framework | REST API |
| PostgreSQL | Relational database |
| Redis | Caching and optional queues |
| Celery | Background processing |
| Pytest | Automated testing |

### Alternative B: TypeScript

| Technology | Purpose |
|---|---|
| Node.js | Runtime |
| TypeScript | Programming language |
| Express.js | Backend framework |
| Prisma | ORM |
| PostgreSQL | Relational database |
| Redis | Caching and optional queues |
| BullMQ | Background processing |
| Vitest | Automated testing |

Backend architectural requirements:

- Implement a RESTful API.
- Separate business logic from HTTP controllers.
- Validate incoming requests.
- Implement centralized error handling.
- Use environment variables for configuration.
- Implement authentication and authorization middleware.
- Follow consistent API response conventions.
- Document endpoints using OpenAPI.
- Implement automated tests.

## 8.3 Database Requirements

PostgreSQL must be the primary relational database.

The initial data model should include:

| Entity | Description |
|---|---|
| User | System users |
| UserProfile | Additional profile information |
| Role | User roles |
| Course | Academic courses |
| Enrollment | Student-course relationships |
| Assignment | Academic assignments |
| Submission | Student assignment submissions |
| Grade | Assignment evaluations |
| Resource | Classrooms and equipment |
| Reservation | Resource reservation requests |
| Announcement | Academic announcements |
| Notification | User notifications |
| AuditLog | Sensitive system activities |

Database requirements:

- Use primary and foreign keys.
- Define appropriate unique constraints.
- Define appropriate indexes.
- Preserve referential integrity.
- Use database transactions for critical operations.
- Store timestamps consistently in UTC.
- Avoid unnecessary data duplication.
- Implement migrations for schema changes.

## 8.4 Infrastructure Requirements

The application must use Docker and Docker Compose.

The initial infrastructure should include:

- Frontend container.
- Backend container.
- PostgreSQL container.
- Redis container.
- Optional background worker container.

Requirements:

- The development environment must be reproducible.
- Services must communicate through Docker networks.
- Persistent database storage must use Docker volumes.
- Secrets must not be committed to Git.
- The application must support environment-specific configuration.

## 8.5 CI/CD Requirements

GitHub Actions must be used for automation.

The CI pipeline must:

1. Install project dependencies.
2. Run code quality checks.
3. Execute automated tests.
4. Validate application builds.
5. Report failed workflows.

The deployment pipeline must:

1. Run after the required validation succeeds.
2. Build production artifacts or container images.
3. Deploy to the configured hosting environment.
4. Report deployment status.

Deployment must require appropriate environment credentials.

## 8.6 API Requirements

The API must follow REST principles.

Suggested endpoint structure:

| Method | Endpoint | Description |
|---|---|---|
| POST | /api/v1/auth/login | Authenticate user |
| POST | /api/v1/auth/refresh | Refresh authentication |
| GET | /api/v1/users | List users |
| POST | /api/v1/users | Create user |
| GET | /api/v1/courses | List courses |
| POST | /api/v1/courses | Create course |
| GET | /api/v1/courses/:id | Course details |
| POST | /api/v1/enrollments | Enroll student |
| GET | /api/v1/assignments | List assignments |
| POST | /api/v1/assignments | Create assignment |
| POST | /api/v1/submissions | Submit assignment |
| POST | /api/v1/reservations | Request reservation |
| GET | /api/v1/announcements | List announcements |
| GET | /api/v1/notifications | List notifications |

All endpoints must enforce authentication and authorization
according to their respective requirements.

---

# 9. Business Rules

Business rules define restrictions and conditions that govern
how CampusFlow operates.

## BR-001: Unique User Identity

Each user must have a unique institutional email address.

## BR-002: Course Capacity

A course cannot exceed its configured maximum enrollment capacity.

## BR-003: Enrollment Restrictions

A student cannot be enrolled more than once in the same course
and academic period.

## BR-004: Course Ownership

Only the assigned instructor or an authorized administrator
can manage a course's academic activities.

## BR-005: Assignment Ownership

Instructors can only create or modify assignments associated
with courses they are authorized to manage.

## BR-006: Submission Eligibility

Only enrolled students can submit assignments associated
with their courses.

## BR-007: Grade Validation

Grades must be greater than or equal to zero and must not
exceed the assignment's maximum grade.

## BR-008: Reservation Conflicts

Two approved reservations cannot overlap for the same resource.

## BR-009: Reservation Approval

A reservation request must not be considered confirmed
until it has been approved.

## BR-010: Historical Records

Deactivating a user or course must not automatically remove
historical academic information.

## BR-011: Notification Ownership

Users can only access their own notifications.

## BR-012: Role Restrictions

Users must not be able to perform operations outside
their assigned permissions.

---

# 10. Data Validation Requirements

The backend must validate all incoming data.

Examples:

| Field | Validation |
|---|---|
| Email | Valid format and unique |
| Password | Meets configured security policy |
| Course code | Required and unique |
| Course capacity | Positive integer |
| Assignment title | Required |
| Assignment deadline | Valid date and time |
| Maximum grade | Positive numeric value |
| Submission file | Allowed type and size |
| Reservation date | Valid date |
| Reservation start | Earlier than end |
| Grade | Within the configured range |

Validation must be implemented on the backend even when
equivalent validation exists in the frontend.

---

# 11. System Architecture Requirements

CampusFlow must follow a modular architecture that separates
application responsibilities.

The system should use the following logical layers:

## Frontend

Responsible for:

- User interaction.
- Navigation.
- Data presentation.
- Client-side validation.
- API communication.

## Backend API

Responsible for:

- Request handling.
- Authentication.
- Authorization.
- Business logic.
- Input validation.
- Data processing.

## Persistence Layer

Responsible for:

- Database operations.
- Entity relationships.
- Data integrity.
- Database transactions.

## Infrastructure Layer

Responsible for:

- Containerization.
- Caching.
- Background processing.
- CI/CD.
- Deployment configuration.

The implementation must avoid tightly coupling the frontend
to internal backend implementation details.

---

# 12. Acceptance Criteria

The project will be considered functionally acceptable when
the following conditions are satisfied.

## Authentication

- Users can authenticate using valid credentials.
- Invalid credentials are rejected.
- Inactive accounts cannot authenticate.
- Protected endpoints reject unauthenticated requests.
- Role restrictions are enforced by the backend.

## Course Management

- Administrators can create and update courses.
- Instructors can access their assigned courses.
- Students can access their enrolled courses.
- Duplicate course codes are rejected.

## Assignments

- Instructors can publish assignments.
- Students can view authorized assignments.
- Students can submit valid files.
- Instructors can review submissions.
- Students can view published grades and feedback.

## Reservations

- Users can request reservations.
- Administrators can approve or reject requests.
- Overlapping confirmed reservations are prevented.
- Users receive reservation status notifications.

## Notifications

- Relevant academic events generate notifications.
- Users can view their notifications.
- Users can mark notifications as read.
- Users cannot access other users' notifications.

## Security

- Passwords are securely hashed.
- Backend authorization is enforced.
- Sensitive information is protected.
- Input validation is implemented.
- Critical operations are recorded.

## Quality

- Critical business logic has automated tests.
- API documentation is available.
- The application runs using Docker Compose.
- CI workflows execute successfully.
- The application has a usable responsive interface.

---

# 13. Testing Requirements

The development team must implement a testing strategy
covering multiple levels.

## 13.1 Unit Testing

Test individual components and business logic.

Examples:

- Enrollment validation.
- Grade calculation and validation.
- Reservation time validation.
- Assignment deadline validation.
- Permission checking.

## 13.2 Integration Testing

Test interactions between application components.

Examples:

- Authentication with database persistence.
- Course creation through REST endpoints.
- Assignment submission and file storage.
- Reservation creation and conflict validation.
- Notification generation.

## 13.3 End-to-End Testing

Test complete user workflows.

Examples:

- Administrator creates a course.
- Administrator enrolls a student.
- Instructor creates an assignment.
- Student submits the assignment.
- Instructor grades the submission.
- Student views the grade.

## 13.4 Security Testing

Test common security vulnerabilities.

Examples:

- Broken access control.
- SQL injection.
- Cross-site scripting.
- Authentication weaknesses.
- Insecure file uploads.
- Sensitive information exposure.
- Brute-force authentication attempts.

---

# 14. Development and Project Management Requirements

The project must be managed using GitHub.

## 14.1 Version Control

The development team must:

- Use Git for version control.
- Maintain a shared GitHub repository.
- Create feature branches.
- Use descriptive commit messages.
- Submit pull requests.
- Review code before merging.
- Protect the main branch.

## 14.2 Agile Methodology

The team must follow Scrum principles.

Required artifacts:

- Product Backlog.
- Sprint Backlog.
- Sprint Goals.
- Sprint Reviews.
- Sprint Retrospectives.
- Incremental Deliverables.

## 14.3 GitHub Projects

The team must use GitHub Projects to manage:

- Product requirements.
- User stories.
- Development tasks.
- Bugs.
- Sprint assignments.
- Milestones.
- Task ownership.
- Work progress.

Every issue must be associated with an appropriate milestone
and sprint.

## 14.4 Documentation

The repository must include:

- README.md
- AGENTS.md
- CONTRIBUTING.md
- API documentation.
- Database documentation.
- Architecture documentation.
- Installation instructions.
- Deployment instructions.
- Testing instructions.

---

# 15. AI-Assisted Development Requirements

CampusFlow must be developed using OpenCode as an
AI-assisted software engineering environment.

AI tools are intended to support the development process,
not replace engineering judgment.

## 15.1 Agent Configuration

The development team must configure specialized agents
for different engineering responsibilities.

Recommended agents:

| Agent | Responsibility |
|---|---|
| Software Architect | Architecture and design |
| Backend Engineer | API and business logic |
| Frontend Engineer | UI and frontend architecture |
| Database Engineer | Data modeling and optimization |
| Security Auditor | Security analysis |
| QA Engineer | Testing and quality assurance |
| Code Reviewer | Code review and standards |

## 15.2 Skills

Students must identify and install relevant skills
for their selected technology stack.

Examples:

- Python development.
- Django development.
- TypeScript development.
- Node.js development.
- React development.
- PostgreSQL.
- Docker.
- Automated testing.
- Application security.

## 15.3 Project Instructions

The repository must include an AGENTS.md file defining:

- General coding standards.
- Architectural principles.
- Security requirements.
- Testing expectations.
- Documentation standards.
- Git workflow conventions.

## 15.4 AI Transparency

Students must document:

- Which agents they configured.
- Which skills they installed.
- Which tasks were assisted by AI.
- Important prompts used during development.
- AI-generated code that required correction.
- Technical decisions made independently.
- Bugs introduced by AI and their solutions.

## 15.5 Human Responsibility

Students remain responsible for the correctness, security,
maintainability, and quality of all delivered code.

They must be able to explain and defend their implementation
decisions without relying on the AI agent.

---

# 16. Project Deliverables

The development team must deliver the following artifacts.

| Deliverable | Description |
|---|---|
| Requirements | Approved SRS document |
| UML | Use case and class diagrams |
| Architecture | System architecture diagram |
| Database | ER diagram and migrations |
| Backend | Functional REST API |
| Frontend | Functional React application |
| Security | Security assessment report |
| Testing | Automated test suite |
| DevOps | Docker and CI/CD configuration |
| Documentation | Technical documentation |
| OpenCode | Agent and skill configurations |
| Deployment | Running application |
| Presentation | Final project demonstration |

---

# 17. Definition of Done

A feature or user story can only be considered complete when:

1. The implementation satisfies its acceptance criteria.
2. The code follows the established coding standards.
3. Relevant automated tests have been implemented.
4. All relevant tests pass.
5. Backend authorization has been verified.
6. The code has been reviewed.
7. Documentation has been updated when necessary.
8. The pull request has been approved.
9. The implementation has been merged into the appropriate branch.
10. The feature has been demonstrated when required.

---

# 18. Future Enhancements

The following capabilities may be considered after the initial release:

- Email notifications.
- Calendar integration.
- Advanced academic analytics.
- Attendance management.
- Mobile applications.
- External identity providers.
- Integration with institutional systems.
- AI-assisted academic recommendations.
- Advanced reporting and data visualization.

These enhancements must not interfere with the delivery
of the initial project scope.

---

# 19. Final Project Success Criteria

CampusFlow will be considered successful when:

- All primary user roles can use the application.
- Core academic workflows operate correctly.
- Business rules are enforced by the backend.
- Data integrity is maintained.
- Security requirements are implemented.
- Critical workflows have automated tests.
- The application can be deployed reproducibly.
- The technical documentation is complete.
- The development team demonstrates responsible use of OpenCode.
- Students can explain the architecture and implementation.

---

**End of Software Requirements Specification**

**Document:** CampusFlow SRS  
**Version:** 1.0.0  
**Status:** Initial Requirements Baseline
