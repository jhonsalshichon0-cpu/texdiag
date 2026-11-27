TexDiag visual - Python + Streamlit + CLIPS

Archivos:
- app.py: interfaz visual
- texdiag_reglas.clp: reglas CLIPS (30)
- test_texdiag.py: script de pruebas
- requirements.txt: dependencias

Windows / VS Code:
1. Abrir esta carpeta en VS Code.
2. Abrir Terminal > New Terminal.
3. Instalar: python -m pip install -r requirements.txt
4. Ejecutar test: python test_texdiag.py texdiag_reglas.clp
5. Ejecutar interfaz: python -m streamlit run app.py

Streamlit abrirá una URL local (normalmente http://localhost:8501) en el navegador.
