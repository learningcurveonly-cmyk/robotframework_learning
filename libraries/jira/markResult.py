from atlassian import Jira

def mark_test_result_in_attlasian_JIRA(issue_key, result):

    jira = Jira(
        url='https://learningcurveonly.atlassian.net',
        username='learningcurveonly@gmail.com',
        password='ATATT3xFfGF0WM8wCt6v4W8Ppuhlt2kkyNZoorTu4CK5SotKVcSdUkVjO4ICidh0dcIJG_njlgNEGlwlzE8TtyGaieaNrP73r1VF_NkXDd-GP6guVPNlZRI__K8G6ZD0hvZSP6_KU6ZMZQFRh7oGtAAropYDI886V76uG05GvpRqiXMuvkkzrDw=55D2D422'
    )


    # Replace with your details--
    jira.issue_update(issue_key, fields={
    "customfield_10053": {"value": result}
    })


    print(f"Issue {issue_key} updated with Test Result = {result}")

