*** Settings ***
Library    RequestsLibrary
Library    JSONLibrary

*** Variables ***
${BASE_URL}    https://fake-json-api.mock.beeceptor.com

*** Test Cases ***
Get Users Should Return 200
    Create Session    usersAPI    ${BASE_URL}
    ${response}=    Get Request    usersAPI    /users
    Log To Console    ${response}
    Should Be Equal As Integers    ${response.status_code}    200
    Should Be Equal As Strings    ${response[0].id}    1
    Should Be Equal As Strings    ${response[0].name}    Timmy Nader
    Should Be Equal As Strings    ${response[0].email}    Carter_Kovacek32@gmail.com