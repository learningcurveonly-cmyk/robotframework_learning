*** Settings ***
Library    SeleniumLibrary
Library    ../../libraries/commonFunctions.py
Resource   ../../configs/configs.robot
Resource   Login.robot
Library    ../../libraries/jira/markStatus.py    
Library    ../../libraries/jira/markResult.py
Test Setup        Test Setting Up
Test Teardown     Test Tearing Down

*** Variables ***

*** Test Cases ***

Products on Home page
    [Tags]    smoke
    #Connect To PostgreSQL
    ${rows}=    Fire Any Select Query    select * from testdata.login_credentials
    Login to SauceLab URL    ${rows[3][1]}    ${rows[3][2]}   
    Page Should Contain    Sauce Labs Backpack

Mark Status and Result in JIRA    
    markStatus.Mark Status In Attlasian JIRA    DEMO-2    RESOLVED
    markResult.Mark Test Result In Attlasian JIRA   DEMO-2    PASSED   


*** Keywords ***     
Test Setting Up
    Log To Console   Doing Test Setup
Test Tearing Down
    Log To Console   Doing Test Teardown
    Capture Page Screenshot
    Close Browser