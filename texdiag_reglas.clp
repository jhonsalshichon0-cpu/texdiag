;;; TexDiag - Sistema experto para diagnostico de defectos en maquinas de coser rectas industriales
;;; BORRADOR generado a partir del catalogo del documento: 12 sintomas, 10 diagnosticos, 10 tratamientos, 30 reglas.
;;; NO HA SIDO EJECUTADO en CLIPS por quien lo genero: cargarlo, correr test_texdiag.py y capturar la evidencia real.
;;; Uso:  (clear) (load "texdiag_reglas.clp") (reset) (assert (sintoma (codigo S1) (nombre "Puntada saltada"))) (run) (facts)

(deftemplate sintoma
   (slot codigo (type SYMBOL))
   (slot nombre (type STRING) (default "")))

(deftemplate diagnostico
   (slot codigo (type SYMBOL))
   (slot nombre (type STRING) (default ""))
   (slot regla (type SYMBOL)))

(deftemplate tratamiento
   (slot codigo (type SYMBOL))
   (slot nombre (type STRING) (default ""))
   (slot accion (type STRING) (default ""))
   (slot regla (type SYMBOL)))

;;; Avisos de las reglas de control y cautela (R26-R30)
(deftemplate aviso
   (slot tipo (type SYMBOL))
   (slot texto (type STRING) (default ""))
   (slot regla (type SYMBOL)))

;;; ===== REGLAS DE DIAGNOSTICO (Nivel 1 -> Nivel 2): R1-R15 =====

(defrule R1-aguja-defectuosa
   (sintoma (codigo S1) (nombre ?n1))
   (sintoma (codigo S5) (nombre ?n2))
   =>
   (assert (diagnostico (codigo D1) (nombre "Aguja defectuosa") (regla R1)))
   (printout t "[R1] S1 (" ?n1 ") y S5 (" ?n2 ") => D1: Aguja defectuosa" crlf))

(defrule R2-tension-incorrecta
   (sintoma (codigo S2) (nombre ?n1))
   (sintoma (codigo S3) (nombre ?n2))
   =>
   (assert (diagnostico (codigo D2) (nombre "Tension incorrecta") (regla R2)))
   (printout t "[R2] S2 (" ?n1 ") y S3 (" ?n2 ") => D2: Tension incorrecta" crlf))

(defrule R3-enhebrado-erroneo
   (sintoma (codigo S2) (nombre ?n1))
   (sintoma (codigo S8) (nombre ?n2))
   =>
   (assert (diagnostico (codigo D3) (nombre "Enhebrado erroneo") (regla R3)))
   (printout t "[R3] S2 (" ?n1 ") y S8 (" ?n2 ") => D3: Enhebrado erroneo" crlf))

(defrule R4-exceso-de-aceite
   (sintoma (codigo S6) (nombre ?n1))
   =>
   (assert (diagnostico (codigo D4) (nombre "Exceso de aceite") (regla R4)))
   (printout t "[R4] S6 (" ?n1 ") => D4: Exceso de aceite" crlf))

(defrule R5-presion-avance-mal-regulado
   (sintoma (codigo S4) (nombre ?n1))
   (sintoma (codigo S8) (nombre ?n2))
   =>
   (assert (diagnostico (codigo D5) (nombre "Presion/avance mal regulado") (regla R5)))
   (printout t "[R5] S4 (" ?n1 ") y S8 (" ?n2 ") => D5: Presion/avance mal regulado" crlf))

(defrule R6-mecanismo-desajustado
   (sintoma (codigo S1) (nombre ?n1))
   (sintoma (codigo S7) (nombre ?n2))
   =>
   (assert (diagnostico (codigo D6) (nombre "Mecanismo desajustado") (regla R6)))
   (printout t "[R6] S1 (" ?n1 ") y S7 (" ?n2 ") => D6: Mecanismo desajustado" crlf))

(defrule R7-bobina-mal-colocada
   (sintoma (codigo S9) (nombre ?n1))
   (sintoma (codigo S3) (nombre ?n2))
   =>
   (assert (diagnostico (codigo D7) (nombre "Bobina mal colocada") (regla R7)))
   (printout t "[R7] S9 (" ?n1 ") y S3 (" ?n2 ") => D7: Bobina mal colocada" crlf))

(defrule R8-calibre-aguja-hilo-inadecuado
   (sintoma (codigo S12) (nombre ?n1))
   (sintoma (codigo S2) (nombre ?n2))
   =>
   (assert (diagnostico (codigo D8) (nombre "Calibre aguja/hilo inadecuado") (regla R8)))
   (printout t "[R8] S12 (" ?n1 ") y S2 (" ?n2 ") => D8: Calibre aguja/hilo inadecuado" crlf))

(defrule R9-dientes-de-arrastre-sucios
   (sintoma (codigo S10) (nombre ?n1))
   (sintoma (codigo S8) (nombre ?n2))
   =>
   (assert (diagnostico (codigo D9) (nombre "Dientes de arrastre sucios") (regla R9)))
   (printout t "[R9] S10 (" ?n1 ") y S8 (" ?n2 ") => D9: Dientes de arrastre sucios" crlf))

(defrule R10-falta-de-lubricacion
   (sintoma (codigo S11) (nombre ?n1))
   (sintoma (codigo S7) (nombre ?n2))
   =>
   (assert (diagnostico (codigo D10) (nombre "Falta de lubricacion") (regla R10)))
   (printout t "[R10] S11 (" ?n1 ") y S7 (" ?n2 ") => D10: Falta de lubricacion" crlf))

(defrule R11-calibre-aguja-hilo-inadecuado
   (sintoma (codigo S1) (nombre ?n1))
   (sintoma (codigo S12) (nombre ?n2))
   =>
   (assert (diagnostico (codigo D8) (nombre "Calibre aguja/hilo inadecuado") (regla R11)))
   (printout t "[R11] S1 (" ?n1 ") y S12 (" ?n2 ") => D8: Calibre aguja/hilo inadecuado" crlf))

(defrule R12-tension-incorrecta
   (sintoma (codigo S3) (nombre ?n1))
   (sintoma (codigo S8) (nombre ?n2))
   =>
   (assert (diagnostico (codigo D2) (nombre "Tension incorrecta") (regla R12)))
   (printout t "[R12] S3 (" ?n1 ") y S8 (" ?n2 ") => D2: Tension incorrecta" crlf))

(defrule R13-bobina-mal-colocada
   (sintoma (codigo S9) (nombre ?n1))
   (sintoma (codigo S8) (nombre ?n2))
   =>
   (assert (diagnostico (codigo D7) (nombre "Bobina mal colocada") (regla R13)))
   (printout t "[R13] S9 (" ?n1 ") y S8 (" ?n2 ") => D7: Bobina mal colocada" crlf))

(defrule R14-presion-avance-mal-regulado
   (sintoma (codigo S10) (nombre ?n1))
   (sintoma (codigo S4) (nombre ?n2))
   =>
   (assert (diagnostico (codigo D5) (nombre "Presion/avance mal regulado") (regla R14)))
   (printout t "[R14] S10 (" ?n1 ") y S4 (" ?n2 ") => D5: Presion/avance mal regulado" crlf))

(defrule R15-mecanismo-desajustado
   (sintoma (codigo S11) (nombre ?n1))
   (sintoma (codigo S1) (nombre ?n2))
   =>
   (assert (diagnostico (codigo D6) (nombre "Mecanismo desajustado") (regla R15)))
   (printout t "[R15] S11 (" ?n1 ") y S1 (" ?n2 ") => D6: Mecanismo desajustado" crlf))

;;; ===== REGLAS DE TRATAMIENTO (Nivel 2 -> Nivel 3): R16-R25 =====

(defrule R16-cambiar-la-aguja
   (diagnostico (codigo D1))
   (not (tratamiento (codigo T1)))
   =>
   (assert (tratamiento (codigo T1) (nombre "Cambiar la aguja")
      (accion "Usar el calibre adecuado al grosor de la tela y verificar que quede bien insertada.") (regla R16)))
   (printout t "[R16] D1 => T1: Cambiar la aguja" crlf))

(defrule R17-ajustar-la-tension
   (diagnostico (codigo D2))
   (not (tratamiento (codigo T2)))
   =>
   (assert (tratamiento (codigo T2) (nombre "Ajustar la tension")
      (accion "Regular el disco de tension del hilo superior y revisar la tension de la bobina.") (regla R17)))
   (printout t "[R17] D2 => T2: Ajustar la tension" crlf))

(defrule R18-reenhebrar-el-hilo
   (diagnostico (codigo D3))
   (not (tratamiento (codigo T3)))
   =>
   (assert (tratamiento (codigo T3) (nombre "Reenhebrar el hilo")
      (accion "Subir el prensatelas y seguir la ruta completa de guias hasta la aguja.") (regla R18)))
   (printout t "[R18] D3 => T3: Reenhebrar el hilo" crlf))

(defrule R19-limpiar-el-aceite
   (diagnostico (codigo D4))
   (not (tratamiento (codigo T4)))
   =>
   (assert (tratamiento (codigo T4) (nombre "Limpiar el aceite")
      (accion "Retirar el exceso, limpiar la zona y reducir la cantidad de lubricante.") (regla R19)))
   (printout t "[R19] D4 => T4: Limpiar el aceite" crlf))

(defrule R20-regular-el-prensatelas
   (diagnostico (codigo D5))
   (not (tratamiento (codigo T5)))
   =>
   (assert (tratamiento (codigo T5) (nombre "Regular el prensatelas")
      (accion "Ajustar la presion y la altura de los dientes de arrastre segun la tela.") (regla R20)))
   (printout t "[R20] D5 => T5: Regular el prensatelas" crlf))

(defrule R21-llamar-a-mantenimiento
   (diagnostico (codigo D6))
   (not (tratamiento (codigo T6)))
   =>
   (assert (tratamiento (codigo T6) (nombre "Llamar a mantenimiento")
      (accion "La sincronizacion del garfio requiere personal tecnico.") (regla R21)))
   (printout t "[R21] D6 => T6: Llamar a mantenimiento" crlf))

(defrule R22-recolocar-la-bobina-y-su-caja
   (diagnostico (codigo D7))
   (not (tratamiento (codigo T7)))
   =>
   (assert (tratamiento (codigo T7) (nombre "Recolocar la bobina y su caja")
      (accion "Retirar la bobina, bobinar de forma pareja, colocarla en el sentido correcto y verificar que la caja asiente bien.") (regla R22)))
   (printout t "[R22] D7 => T7: Recolocar la bobina y su caja" crlf))

(defrule R23-cambiar-aguja-e-hilo-compatibles
   (diagnostico (codigo D8))
   (not (tratamiento (codigo T8)))
   =>
   (assert (tratamiento (codigo T8) (nombre "Cambiar aguja e hilo compatibles")
      (accion "Combinar un calibre de aguja acorde con el grosor del hilo y de la tela, y usar hilo de buena calidad.") (regla R23)))
   (printout t "[R23] D8 => T8: Cambiar aguja e hilo compatibles" crlf))

(defrule R24-limpiar-los-dientes-de-arrastre
   (diagnostico (codigo D9))
   (not (tratamiento (codigo T9)))
   =>
   (assert (tratamiento (codigo T9) (nombre "Limpiar los dientes de arrastre")
      (accion "Retirar la placa de la aguja, quitar la pelusa y revisar el desgaste de los dientes.") (regla R24)))
   (printout t "[R24] D9 => T9: Limpiar los dientes de arrastre" crlf))

(defrule R25-lubricar-segun-el-manual
   (diagnostico (codigo D10))
   (not (tratamiento (codigo T10)))
   =>
   (assert (tratamiento (codigo T10) (nombre "Lubricar segun el manual")
      (accion "Aplicar poco aceite solo en los puntos que indica el fabricante y girar el volante a mano para verificar.") (regla R25)))
   (printout t "[R25] D10 => T10: Lubricar segun el manual" crlf))

;;; ===== REGLAS DE CONTROL Y CAUTELA: R26-R30 =====

(defrule R26-seguridad
   (declare (salience -5))
   (exists (tratamiento (codigo T1|T3|T5|T7|T8|T9|T10)))
   (not (aviso (tipo seguridad)))
   =>
   (assert (aviso (tipo seguridad) (regla R26)
      (texto "Apagar la maquina y esperar a que se detenga por completo antes de intervenir.")))
   (printout t "[R26] Tratamiento que requiere intervenir la maquina => aviso de seguridad" crlf))

(defrule R27-escalamiento
   (diagnostico (codigo D10))
   (sintoma (codigo S11))
   (not (tratamiento (codigo T6)))
   =>
   (assert (tratamiento (codigo T6) (nombre "Llamar a mantenimiento")
      (accion "No forzar el volante: una maquina trabada puede tener otra falla mecanica ademas de la falta de aceite.") (regla R27)))
   (printout t "[R27] D10 y S11 => T6: Llamar a mantenimiento" crlf))

(defrule R28-multiples-causas
   (declare (salience -5))
   (diagnostico (codigo ?a))
   (diagnostico (codigo ?b&~?a))
   (not (aviso (tipo multiples-causas)))
   =>
   (assert (aviso (tipo multiples-causas) (regla R28)
      (texto "Corregir una causa a la vez y probar la costura en un retazo antes de continuar.")))
   (printout t "[R28] Dos o mas diagnosticos => aviso de multiples causas" crlf))

(defrule R29-prioridad-mecanica
   (declare (salience -5))
   (diagnostico (codigo D6))
   (diagnostico (codigo ?x&~D6))
   (not (aviso (tipo prioridad-mecanica)))
   =>
   (assert (aviso (tipo prioridad-mecanica) (regla R29)
      (texto "Atender primero el mecanismo (T6) y no regular tension ni prensatelas hasta corregir la sincronizacion.")))
   (printout t "[R29] D6 junto con otro diagnostico => atender primero el mecanismo" crlf))

(defrule R30-resultado-no-concluyente
   (declare (salience -10))
   (exists (sintoma))
   (not (diagnostico))
   (not (aviso (tipo no-concluyente)))
   =>
   (assert (aviso (tipo no-concluyente) (regla R30)
      (texto "Indicar mas sintomas o revisar el manual; el sistema no inventa una causa con informacion insuficiente.")))
   (printout t "[R30] Sintomas sin diagnostico => resultado no concluyente" crlf))
