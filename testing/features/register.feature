# File: features/register.feature

Feature: ParaBank User Registration
  As a new user, I want to create an account to access banking services.

  # Positive Case
  Scenario: Successful registration with valid data
    Given the user opens the ParaBank registration page
    When the user enters all valid registration details
    And the user clicks the Register button
    Then the system displays the success message "Your account was created successfully."

  # Negative Case 1
  Scenario: Registration fails due to password mismatch
    Given the user opens the ParaBank registration page
    When the user enters mismatched passwords
    And the user clicks the Register button
    Then the system displays the error message "Passwords did not match."

  # Negative Case 2
  Scenario: Registration fails due to empty required fields
    Given the user opens the ParaBank registration page
    When the user leaves the First Name field empty
    And the user clicks the Register button
    Then the system displays the error message "First name is required."