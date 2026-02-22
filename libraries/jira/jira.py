from atlassian import Jira

# Replace with your details
jira = Jira(
    url='https://learningcurveonly.atlassian.net',
    username='learningcurveonly@gmail.com',
    password='ATATT3xFfGF0WM8wCt6v4W8Ppuhlt2kkyNZoorTu4CK5SotKVcSdUkVjO4ICidh0dcIJG_njlgNEGlwlzE8TtyGaieaNrP73r1VF_NkXDd-GP6guVPNlZRI__K8G6ZD0hvZSP6_KU6ZMZQFRh7oGtAAropYDI886V76uG05GvpRqiXMuvkkzrDw=55D2D422'
)

projects = jira.projects()
for project in projects:
    print(f"{project['key']} - {project['name']}")

issue_key = "DEMO-7"
issue = jira.issue(issue_key)
print(issue.get('fields').get('summary'))
