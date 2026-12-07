import pandas as pd

def predecir_fraude(modelo, step, tipo, monto, saldo_origen, saldo_destino):

    es_salida = tipo in ["TRANSFER", "CASH_OUT"]

    proporcion = 0
    saldo_restante = 0

    if es_salida:
        saldo_restante = saldo_origen - monto

        if saldo_origen > 0:
            proporcion = monto / max(saldo_origen, 0.01)

    datos = {
        "step": step,
        "amount": monto,
        "oldbalanceOrg": saldo_origen,
        "oldbalanceDest": saldo_destino,
        "proporcion_retirada": proporcion,
        "saldo_restante": saldo_restante,

        "vacia_cuenta": int(
            es_salida and abs(saldo_restante) < 0.01
            and saldo_origen > 0
        ),

        "destino_sin_saldo": int(saldo_destino == 0),

        "monto_supera_saldo": int(
            es_salida and monto > saldo_origen
        ),

        "type_CASH_IN": int(tipo == "CASH_IN"),
        "type_CASH_OUT": int(tipo == "CASH_OUT"),
        "type_DEBIT": int(tipo == "DEBIT"),
        "type_PAYMENT": int(tipo == "PAYMENT"),
        "type_TRANSFER": int(tipo == "TRANSFER")
    }

    entrada = pd.DataFrame([datos])

    entrada = entrada[modelo.feature_names_in_]

    probabilidad = modelo.predict_proba(entrada)[0][1]

    return probabilidad