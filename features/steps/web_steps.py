from behave import when, then
import requests

BASE_URL = "http://localhost:5000"

@when('I visit "{url}"')
def step_impl(context, url):
    context.response = requests.get(BASE_URL + url)

@when('I send PUT to "{url}"')
def step_impl(context, url):
    context.response = requests.put(BASE_URL + url, json={
        "name": "Updated",
        "category": "Elektronik",
        "available": True
    })

@when('I send DELETE to "{url}"')
def step_impl(context, url):
    context.response = requests.delete(BASE_URL + url)

@then('I should see status {status:d}')
def step_impl(context, status):
    assert context.response.status_code == status