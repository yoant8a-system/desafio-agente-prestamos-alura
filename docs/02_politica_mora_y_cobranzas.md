# Política de Gestión de Mora, Penalidades y Cobranzas
**Entidad:** Sistema de Microfinanzas y Préstamos
**Versión:** 2.0
**Ámbito:** Control de Riesgos, Cobranza de Campo, Caja y Notificaciones

---

## 1. Definición y Clasificación de Morosidad

La morosidad se activa automáticamente en el sistema el día siguiente del vencimiento no pagado de la cuota programada.

### Clasificación de Riesgo del Cliente
* **Normal (Al día / 0 días de atraso):** Calificación A1. Acceso a incremento de línea de crédito.
* **Cliente en Observación (1 a 7 días de atraso):** Notificación automática vía WhatsApp/SMS y recordatorio por app móvil.
* **Mora Severa (8 a 30 días de atraso):** Asignación prioritaria a gestor de cobranza de campo. Suspensión de nuevos créditos.
* **Crédito Dudoso / Cobranza Judicial (>30 días de atraso):** Bloqueo en sistema, reporte a centrales de riesgo y pase a cobranza legal.

---

## 2. Tasas y Penalidades por Incumplimiento

1. **Mora Diaria Fija:**
   * Para créditos diarios: **S/ 2.00 por día calendario de atraso**.
   * Para créditos semanales/mensuales: **S/ 5.00 a S/ 10.00 por día de atraso**.
2. **Interés Compensatorio por Morosidad:**
   * Tasa adicional del 1.5% mensual sobre el saldo de la cuota vencida.
3. **Gastos de Gestión de Cobranza:**
   * A partir del 3er día de atraso, se genera un cargo administrativo de **S/ 5.00** por visita presencial del gestor de campo.

---

## 3. Condonación de Moras e Intereses

### Proceso de Condonación
* **¿Quién puede condonar moras?**
  * El **Asesor** NO puede condonar moras unilateralmente.
  * El **Supervisor** puede condonar hasta un **50% de la mora acumulada** en situaciones justificadas (salud, emergencias probadas).
  * El **Administrador** es el único que puede condonar el **100% de la mora y penalidades**.
* **Procedimiento en el Sistema:**
  1. Ingresar al módulo *Caja / Registrar Pago*.
  2. Seleccionar el cliente y hacer clic en el botón `Condonar Mora`.
  3. Indicar el motivo de condonación y adjuntar la clave/autorización de Supervisor.
  4. El sistema audita la acción registrando el ID del usuario que autorizó y la fecha exacta en la tabla de auditoría de condonaciones.

---

## 4. Cobranza en Campo y Notificaciones Móviles

* Los cobradores de campo registran las visitas a través de la App Móvil o emiten recibos temporales.
* Todo pago cobrado en campo debe ser liquidado en la Caja de la sucursal antes de las 6:00 PM del mismo día.
* Si el cliente paga por canal digital (Yape/Plin), el comprobante es procesado por el Listener de Notificaciones y no genera gasto de visita.
