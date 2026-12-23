from pytest_bdd import given, parsers, scenarios, then, when
from solver import solve


scenarios('roots.feature')


@given(parsers.parse('коэффициенты {values}'), target_fixture='numbers')
def coefficients(values):
    return list(map(float, values.split()))


@when('решаем уравнение', target_fixture='roots')
def calculate(numbers):
    return solve(*numbers)


@then(parsers.parse('корни равны {expected}'))
def check_roots(roots, expected):
    assert roots == list(map(float, expected.split()))


@then('подходит любое действительное число')
def check_identity(roots):
    assert roots is None
