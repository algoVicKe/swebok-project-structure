# SWEBOK Chapter 1.4: Functional Requirements (Acceptance Criteria-Based Specification)
# Language: English

Feature: User Story Integration Testing Template
  As a product owner
  I want to specify requirements in Given-When-Then format
  So that they can be automatically verified via Cucumber or Gherkin parser test frameworks

  Background: System Database Setup
    Given the database is populated with standard reference metrics
    And the application service is running in local environment

  @smoke @priority-high
  Scenario Outline: Standard Transaction Verification
    Given a user with role "<UserRole>" is logged in
    And their account balance is <InitialBalance>
    When they initiate a transfer of <Amount> to user "<TargetUser>"
    Then the transfer should be <Status>
    And their new balance should be <FinalBalance>

    Examples:
      | UserRole | InitialBalance | Amount | TargetUser | Status      | FinalBalance |
      | Customer | 100            | 50     | Alice      | Approved    | 50           |
      | Customer | 30             | 50     | Bob        | Rejected    | 30           |
      | Partner  | 500            | 200    | Charlie    | Approved    | 300          |

  @error-handling
  Scenario: Transfer with Insufficient Permissions
    Given a guest user is browsing the system
    When they attempt to transfer 50 to user "Alice"
    Then the system should reject the request with error "Authentication Required"
