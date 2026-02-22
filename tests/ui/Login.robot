*** Settings ***
Library    SeleniumLibrary
Library    ../../libraries/commonFunctions.py
Resource   ../../configs/configs.robot

*** Variables ***
 
${implicit_wait}    15s

*** Keywords ***
Login to SauceLab URL    
    [Arguments]    ${username}=    ${password}=
    ${result1}=    Sum Of Two Numbers    5    6
    Log To Console    Result is ${result1}
    Open the sauelaburl
    Set Selenium Implicit Wait    ${implicit_wait}
    Click Element    id=user-name
    Input Text    id=user-name    ${username}
    Click Element    id=password
    Input Text    id=password    ${password}
    Click Element    id=login-button
    Capture Page Screenshot

    

