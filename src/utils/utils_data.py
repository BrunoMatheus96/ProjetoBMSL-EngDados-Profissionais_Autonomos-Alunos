from datetime import datetime

meses = [
    "Janeiro",
    "Fevereiro",
    "Março",
    "Abril",
    "Maio",
    "Junho",
    "Julho",
    "Agosto",
    "Setembro",
    "Outubro",
    "Novembro",
    "Dezembro",
]


def data_hoje():
    return datetime.now().strftime("%d/%m/%Y")


def mes_atual():
    return meses[datetime.now().month - 1]

def retornar_dias_da_semana():
    DIAS_SEMANA = {
        "segunda": 0,
        "segunda-feira": 0,
        "terça": 1,
        "terca": 1,
        "terça-feira": 1,
        "terca-feira": 1,
        "quarta": 2,
        "quarta-feira": 2,
        "quinta": 3,
        "quinta-feira": 3,
        "sexta": 4,
        "sexta-feira": 4,
        "sábado": 5,
        "sabado": 5,
        "domingo": 6,
    }
    return DIAS_SEMANA