from behave import given, when, then
from src.calculadora import Calculadora
from src.funcoes import _to_number


@given("que eu tenho uma calculadora")
def step_impl(context):
    context.calc = Calculadora()


@when("eu multiplico {a} por {b}")
def step_impl(context, a, b):
    a_num = _to_number(a)
    b_num = _to_number(b)
    context.resultado = context.calc.multiplicar(a_num, b_num)


@then("o resultado deve ser {esperado}")
def step_impl(context, esperado):
    esperado_num = _to_number(esperado)
    # Comparação tolerante a floats
    if isinstance(esperado_num, float):
        assert (
            abs(float(context.resultado) - esperado_num) < 1e-9
        ), f"Esperado {esperado_num}, obtido {context.resultado}"
    else:
        assert (
            context.resultado == esperado_num
        ), f"Esperado {esperado_num}, obtido {context.resultado}"
