# -*- coding: utf-8 -*-
"""Ejecuta los casos de prueba de TexDiag sobre CLIPS (clipspy) y compara con el resultado esperado.
Requisitos:  pip install clipspy   |  Uso:  python test_texdiag.py texdiag_reglas.clp
Cada caso hace (reset), inserta los sintomas, (run) y lee los hechos resultantes; imprime una tabla
ESPERADO vs OBTENIDO que puede copiarse a la seccion 12 del documento."""
import sys, clips

SINTOMAS = {'S1': 'Puntada saltada',
 'S10': 'Tela que no avanza bien',
 'S11': 'Maquina dura o trabada',
 'S12': 'Hilo deshilachado',
 'S2': 'Hilo superior roto',
 'S3': 'Lazadas en el reves de la tela',
 'S4': 'Tela fruncida',
 'S5': 'Aguja doblada o rota',
 'S6': 'Manchas de aceite',
 'S7': 'Ruido anormal',
 'S8': 'Puntada irregular',
 'S9': 'Hilo de bobina enredado'}
# caso: (numero, descripcion, sintomas, diagnosticos esperados, tratamientos esperados, reglas de control esperadas)
CASOS = [(1, 'Aguja defectuosa', ['S1', 'S5'], ['D1'], ['T1'], ['R26']),
 (2, 'Mas de una causa a la vez', ['S2', 'S3', 'S8'], ['D2', 'D3'], ['T2', 'T3'], ['R26', 'R28']),
 (3, 'Exceso de aceite', ['S6'], ['D4'], ['T4'], []),
 (4, 'Un solo sintoma no activa ninguna regla de diagnostico', ['S1'], [], [], ['R30']),
 (5, 'Bobina mal colocada', ['S9', 'S3'], ['D7'], ['T7'], ['R26']),
 (6, 'Aguja o hilo de calibre inadecuado', ['S12', 'S2'], ['D8'], ['T8'], ['R26']),
 (7, 'Mecanismo desajustado (escalamiento)', ['S1', 'S7'], ['D6'], ['T6'], []),
 (8, 'Falta de lubricacion con maquina trabada', ['S11', 'S7'], ['D10'], ['T10', 'T6'], ['R26']),
 (9,
  'Causa mecanica con otra causa simultanea',
  ['S1', 'S5', 'S7'],
  ['D1', 'D6'],
  ['T1', 'T6'],
  ['R26', 'R28', 'R29']),
 (10, 'Tres sintomas de avance de la tela', ['S10', 'S4', 'S8'], ['D5', 'D9'], ['T5', 'T9'], ['R26', 'R28']),
 (11, 'Combinacion sin regla aplicable', ['S4', 'S7'], [], [], ['R30'])]

def ejecutar(env, codigos):
    env.reset()
    tpl = env.find_template('sintoma')
    for c in codigos:
        tpl.assert_fact(codigo=clips.Symbol(c), nombre=SINTOMAS[c])
    env.run()
    diag = sorted({str(f['codigo']) for f in env.facts() if f.template.name == 'diagnostico'})
    trat = sorted({str(f['codigo']) for f in env.facts() if f.template.name == 'tratamiento'})
    avis = sorted({str(f['regla']) for f in env.facts() if f.template.name == 'aviso'})
    reglas = sorted({str(f['regla']) for f in env.facts() if f.template.name in ('diagnostico', 'tratamiento')})
    return diag, trat, avis, reglas

def main(ruta):
    env = clips.Environment(); env.load(ruta)
    n_reglas = len(list(env.rules()))
    print(f'Reglas cargadas en CLIPS: {n_reglas} (esperado: 30)')
    ok_total = n_reglas == 30
    for num, desc, sints, ed, et, ea in CASOS:
        d, t, a, r = ejecutar(env, sints)
        ok = (d == sorted(ed)) and (t == sorted(et)) and (a == sorted(ea))
        ok_total &= ok
        print(f'Caso {num:>2} [{"OK " if ok else "FALLA"}] {desc}')
        print(f'   sintomas : {sints}')
        print(f'   esperado : diag={sorted(ed)} trat={sorted(et)} control={sorted(ea)}')
        print(f'   obtenido : diag={d} trat={t} control={a}  (reglas: {r})')
    print('RESULTADO GLOBAL:', 'TODOS LOS CASOS COINCIDEN' if ok_total else 'HAY DIFERENCIAS')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'texdiag_reglas.clp')
