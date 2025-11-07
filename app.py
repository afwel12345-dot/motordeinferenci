import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Diagnóstico de Automóvil", layout="wide")
st.title("🚗 Motor de Inferencia: Diagnóstico de Automóvil")
st.write("Responde las siguientes preguntas sobre tu vehículo:")

# Diccionario para almacenar respuestas
respuestas = {}

# Preguntas con al menos 4 opciones cada una
preguntas = {
    "1. ¿Qué ocurre al encender el motor?": [
        "Arranca normalmente",
        "Hace ruido extraño",
        "No arranca",
        "Arranca con dificultad"
    ],
    "2. ¿Cómo funcionan las luces del tablero?": [
        "Todas funcionan",
        "Algunas no funcionan",
        "No funcionan",
        "Parpadean"
    ],
    "3. Estado de la batería": [
        "Carga completa",
        "Carga baja",
        "Desconocido",
        "Se descarga rápidamente"
    ],
    "4. Olor a combustible": [
        "No hay olor",
        "Hay leve olor",
        "Hay fuerte olor",
        "Olor a quemado"
    ],
    "5. Humo al arrancar": [
        "No hay humo",
        "Humo blanco",
        "Humo negro/gris",
        "Humo azul"
    ],
    "6. Motor se apaga mientras conduces": [
        "Nunca",
        "Ocasionalmente",
        "Frecuentemente",
        "Siempre"
    ],
    "7. Problemas de frenos": [
        "Ninguno",
        "Frenan lento",
        "Frenan mal/no funcionan",
        "Frenan con ruido"
    ],
    "8. Presión de las ruedas": [
        "Correcta",
        "Baja en algunas",
        "Todas bajas",
        "Variable según el camino"
    ],
    "9. Fugas de aceite": [
        "No",
        "Pequeñas",
        "Grandes",
        "Se mezcla con agua"
    ],
    "10. Transmisión": [
        "Funciona normal",
        "Dificultad al cambiar",
        "No funciona",
        "Hace ruidos extraños"
    ],
    "11. Ruidos metálicos al acelerar": [
        "No",
        "Sí, leves",
        "Sí, fuertes",
        "A veces"
    ],
    "12. Consumo de combustible": [
        "Normal",
        "Un poco alto",
        "Muy alto",
        "Variable según el camino"
    ],
    "13. Check engine encendido": [
        "No",
        "Sí",
        "Parpadea",
        "Se apaga después de encender"
    ],
    "14. Aire acondicionado": [
        "Funciona normal",
        "Funciona débil",
        "No funciona",
        "Hace ruidos"
    ],
    "15. Otras observaciones": [
        "Ninguna",
        "Vibraciones",
        "Otros ruidos",
        "Olores extraños"
    ],
}

# Mostrar preguntas con selectbox
for q, opciones in preguntas.items():
    respuestas[q] = st.selectbox(q, opciones, key=q)

# Motor de inferencia
def diagnosticar(respuestas):
    fallas = []

    # Reglas de inferencia simples
    if respuestas["1. ¿Qué ocurre al encender el motor?"] == "No arranca" and respuestas["2. ¿Cómo funcionan las luces del tablero?"] == "No funcionan":
        fallas.append("🔋 Posible problema con la batería")

    if respuestas["1. ¿Qué ocurre al encender el motor?"] == "No arranca" and respuestas["3. Estado de la batería"] == "Carga completa":
        fallas.append("⚙️ Posible problema en el motor de arranque")

    if respuestas["4. Olor a combustible"] in ["Hay leve olor", "Hay fuerte olor", "Olor a quemado"] or \
       respuestas["5. Humo al arrancar"] in ["Humo blanco", "Humo negro/gris", "Humo azul"]:
        fallas.append("⛽ Posible fuga de combustible o problema en inyección")

    if respuestas["7. Problemas de frenos"] != "Ninguno":
        fallas.append("🛑 Revisar sistema de frenos")

    if respuestas["9. Fugas de aceite"] != "No":
        fallas.append("🛢️ Revisar motor y sellos de aceite")

    if respuestas["10. Transmisión"] != "Funciona normal":
        fallas.append("⚙️ Posible falla en la transmisión")

    if respuestas["13. Check engine encendido"] in ["Sí", "Parpadea"]:
        fallas.append("🔧 Consultar código de error con escáner OBD-II")

    if respuestas["12. Consumo de combustible"] in ["Un poco alto", "Muy alto", "Variable según el camino"]:
        fallas.append("⛽ Revisar filtros y sistema de combustible")

    if respuestas["14. Aire acondicionado"] != "Funciona normal":
        fallas.append("❄️ Revisar sistema de aire acondicionado")

    if respuestas["15. Otras observaciones"] != "Ninguna":
        fallas.append("🔎 Revisar observaciones adicionales reportadas")

    return fallas

# Botón para diagnosticar
if st.button("🔍 Diagnosticar"):
    resultados = diagnosticar(respuestas)
    if resultados:
        st.success("Resultados del diagnóstico:")
        for f in resultados:
            st.write(f)
    else:
        st.info("No se detectaron problemas evidentes según las respuestas.")
