import gradio as gr

def evaluar_embarazo(edad, retraso, hcg, test, sintomas):
    # --- LÓGICA TEMPORAL (luego ponemos tu modelo) ---
    if hcg < 5:
        clasificacion = "Baja probabilidad de embarazo"
        prob = 0.15
        estado = "Negativo (<5 mUI/mL)"
    elif 5 <= hcg <= 25:
        clasificacion = "PROBABILIDAD MEDIA de embarazo"
        prob = 0.56
        estado = "Indeterminado (5–25 mUI/mL)"
    else:
        clasificacion = "Alta probabilidad de embarazo"
        prob = 0.90
        estado = "Positivo (>25 mUI/mL)"

    recomendacion = "Repetir prueba β-hCG en 48–72 horas"

    return f"""
Resultado del sistema GNSTAR

• Clasificación: {clasificacion}
• Probabilidad estimada: {prob}
• Estado hCG: {estado}
• Recomendación: {recomendacion}
"""

with gr.Blocks() as demo:
    gr.Markdown("# GNSTAR – Sistema de Prevalidación de Embarazo")
    gr.Markdown("Sistema de apoyo a la decisión clínica. No reemplaza diagnóstico médico.")

    with gr.Row():
        with gr.Column():
            edad = gr.Number(label="Edad (años)", value=15)
            retraso = gr.Number(label="Días de retraso menstrual", value=15)
            hcg = gr.Number(label="Nivel β-hCG (mUI/mL)", value=11)
            test = gr.Radio([0,1], label="Test rápido (0=Negativo, 1=Positivo)", value=1)
            sintomas = gr.Radio([0,1], label="Síntomas clínicos (0=No, 1=Sí)", value=0)
            btn = gr.Button("Submit")

        with gr.Column():
            output = gr.Textbox(label="Resultado del sistema GNSTAR", lines=8)

    btn.click(
        evaluar_embarazo,
        inputs=[edad, retraso, hcg, test, sintomas],
        outputs=output
    )

demo.launch()