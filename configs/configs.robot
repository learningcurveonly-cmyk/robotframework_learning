
*** Settings ***
Library    DatabaseLibrary
Library    SeleniumLibrary                 

*** Variables ***
${SAUCE_LAB_URL}    https://www.saucedemo.com
${Browser}    chrome    
${DBNAME}    robotframework
${DBUSER}    postgres
${DBPASS}    admin
${DBHOST}    127.0.0.1
${DBPORT}    5432

*** Keywords ***     

Open the sauelaburl
    Open Browser    ${SAUCE_LAB_URL}    ${Browser}

Connect To PostgreSQL
    ${connection}=  Connect To Database    psycopg2    ${DBNAME}    ${DBUSER}    ${DBPASS}    ${DBHOST}    ${DBPORT}
    Log To Console   Database connection successful
Disconnect PostgreSQL
    Disconnect From Database
    Log To Console   Database connection closed

Fire Any Select Query 
    [Arguments]    ${query}
    ${rows}=    Query    ${query}   
    Log To Console    ${rows}
    Return From Keyword    ${rows}
Fire update query
    [Arguments]    ${query}    
    Execute Sql String    ${query}

    