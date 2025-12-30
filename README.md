# Pytest UI Automation Framework

## Features
- Pytest + Selenium
- Page Object Model
- Environment support (dev/qa)
- Allure reporting
- .env for secrets

## Run Tests
pytest --env=dev --alluredir=allure-results

## Generate Report
allure serve allure-results

## If parallel execution is needed. 
pytest -n auto --env=qa --alluredir=allure-results
-n auto automatically uses CPU core count

## Stakeholders can see the allure report here, we are sending them the link for the same on email. 
Azure DevOps → Pipelines → Run → Artifacts → AllureReport