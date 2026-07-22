# Protocolos de Seguridad, Cuadre de Caja y Prevención de Fraudes
**Entidad:** Sistema de Microfinanzas y Préstamos
**Versión:** 2.0
**Ámbito:** Control Interno, Auditoría, Bóveda y Administración de Usuarios

---

## 1. Control de Arqueo de Caja y Bóveda

### Apertura y Cierre Diarios
* **Monto Inicial de Caja:** El cajero debe registrar la apertura de caja especificando el monto asignado desde la Bóveda Principal.
* **Cuadre Continuo:** Cada ingreso por cobro de cuota (efectivo o digital) y cada egreso por desembolso de préstamo incrementa o disminuye el saldo en tiempo real.
* **Cierre de Caja:** Al finalizar la jornada, el sistema exige ingresar el conteo físico de billetes y monedas. Si existe una diferencia superior a **S/ 5.00**, se requiere justificación escrita y aprobación del Supervisor.

### Transferencias Caja ➔ Bóveda
* Cuando el saldo en efectivo de la caja supera el límite de seguridad de **S/ 3,000.00**, se debe realizar un "Traspaso a Bóveda" para mitigar riesgos de seguridad física.

---

## 2. Prevención de Fraudes y Auditoría de Operaciones

1. **Autenticación y Hash de Contraseñas:**
   * Las contraseñas de todos los usuarios se almacenan encriptadas con el algoritmo **jBCrypt** con costo de trabajo 10.
   * Ningún administrador ni personal técnico puede visualizar contraseñas en texto plano.

2. **Auditoría de Roles y Permisos:**
   * El sistema registra el `usuario_id` en cada transacción (creación de préstamo, aprobación, cobro, condonación y anulación).
   * La anulación de pagos o la modificación de saldos es exclusiva del rol **ADMINISTRADOR** y queda marcada indeleblemente en el log de auditoría.

3. **Prevención de Suplantación en Pagos Digitales:**
   * La app Android extrae el código único de transacción emitido por la entidad bancaria o billetera (Yape/Plin).
   * Las operaciones duplicadas o montos inconsistentes son retenidas en estado "EN REVISIÓN" antes de ser liquidadas.
