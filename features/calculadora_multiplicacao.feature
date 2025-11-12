# language: pt
@multiplicacao
Funcionalidade: Calculadora de multiplicação
  Como uma pessoa usuária que precisa realizar cálculos rápidos
  Quero multiplicar dois números
  Para obter o resultado de forma confiável e reutilizável

  Contexto:
    Dado que eu tenho uma calculadora

  Cenário: Multiplicar dois números inteiros positivos
    Quando eu multiplico 6 por 7
    Então o resultado deve ser 42

  Esquema do Cenário: Multiplicações comuns
    Quando eu multiplico <a> por <b>
    Então o resultado deve ser <resultado>

    Exemplos:
      | a   | b   | resultado |
      | 0   | 99  | 0         |
      | 5   | 0   | 0         |
      | 3   | 4   | 12        |
      | -3  | 4   | -12       |
      | -3  | -4  | 12        |
      | 2.5 | 4   | 10.0      |
      | 1.2 | 0.5 | 0.6       |

  Cenário: Multiplicar números com casas decimais
    Quando eu multiplico 2.5 por 4.0
    Então o resultado deve ser 10.0
