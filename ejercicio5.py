class OperadorInvalido(Exception):
    pass

def calcular(expresion):
    try:
        n1, operador, n2 = expresion.split()
        n1 = float(n1)
        n2 = float(n2)

        if operador not in "+-*/":
            raise OperadorInvalido("Operador inválido")

        if operador == "+":
            return n1 + n2
        if operador == "-":
            return n1 - n2
        if operador == "*":
            return n1 * n2
        if operador == "/":
            return n1 / n2

    except ZeroDivisionError:
        return "Error: división por cero"
    except ValueError:
        return "Error: valores inválidos"
    except OperadorInvalido as e:
        return e

print(calcular("10 / 2"))
print(calcular("10 / 0"))
print(calcular("a + 3"))
print(calcular("10 & 2"))
