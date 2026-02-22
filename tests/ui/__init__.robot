
*** Settings ***

Library    SeleniumLibrary
Resource   ../../configs/configs.robot
Suite Setup       Connect To PostgreSQL
Suite Teardown    Disconnect PostgreSQL

*** Variables ***
${SAUCE_LAB_URL}    https://www.saucedemo.com
${Browser}    chrome    
${DBNAME}    robotframework
${DBUSER}    postgres
${DBPASS}    admin
${DBHOST}    127.0.0.1
${DBPORT}    5432

*** Keywords ***     

Connect To PostgreSQL
    ${connection}=  Connect To Database    psycopg2    ${DBNAME}    ${DBUSER}    ${DBPASS}    ${DBHOST}    ${DBPORT}
    Log To Console   Database connection successful
Disconnect PostgreSQL
    Disconnect From Database
    Log To Console   Database connection closed
