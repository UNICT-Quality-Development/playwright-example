Feature: Profile

Scenario: Student ID
    Given I am logged in as "mario" with password "password123"
    When I go to the profile page
    Then I see the student ID "1000012345"