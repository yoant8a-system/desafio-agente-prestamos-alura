# Manual Operativo: Reglamento y Políticas de Micropréstamos
**Entidad:** Sistema de Microfinanzas y Préstamos
**Versión:** 2.0
**Ámbito:** Operaciones de Crédito, Asesores de Campo, Cobranzas y Administración

---

## 1. Tipos de Créditos y Cronogramas de Pago

El sistema gestiona microcréditos adaptados a pequeños comerciantes, emprendedores y trabajadores independientes. Los cronogramas se dividen según la frecuencia de cobro:

### A. Préstamo Diario
* **Frecuencia:** De lunes a sábado (excluye domingos).
* **Plazo habitual:** 1 mes, pero pueden ser más.
* **Perfil de cliente:** Comerciantes de mercado, bodegas, puestos de venta rápida.
* **Tasa de Interés Nominal:** 10% según calificación de riesgo puede bajar como mínimo hasta 5% y subir hasta 20% con autorización del administracion y bajo sustento correspondiente.
* **Cuotas:** 26 cuotas al mes. 

### B. Préstamo Semanal
* **Frecuencia:** Cada 7 días.
* **Plazo habitual:** 1 a 2 meses.
* **Perfil de cliente:** Pequeños talleres, servicios, venta por catálogo, personas que cobran semanalmente o viajan.
* **Tasa de Interés Nominal:** 10% a 20% mensual.
* **Cuotas:** 4 cuotas al mes. 

### C. Quincenal
* **Frecuencia:** Cada 15 días.
* **Plazo habitual:** 1 a 2 meses.
* **Perfil de cliente:** Pequeños talleres, servicios, venta por catálogo, personas que cobran quincenalmente.
* **Tasa de Interés Nominal:** 10% a 20% mensual.
* **Cuotas:** 2 cuotas al mes. 

### D. Préstamo Mensual
* **Frecuencia:** Cada 30 días.
* **Plazo habitual:** 1 a 6 meses.
* **Perfil de cliente:** Negocios consolidados con flujo de caja mensual, personas que tienen trabajos seguros.
* **Tasa de Interés Nominal (TEM):** 10% a 20% mensual.
* **Cuotas:** 1 cuota al mes. 

### D. Préstamo Especial
* **Frecuencia:** Determinable es decir se hace un acuerdo de numero de días entre cliente y empresa.
* **Plazo habitual:** podría ser una semana, 2 semanas, o determinar una fecha en especifico.
* **Perfil de cliente:** Personas con un trabajo o negocio especial los cuales recibiran su pago en determinada fecha por eso requieren este tipo de préstamo.
* **Tasa de Interés Nominal (TEM):** 10% a 20% en total.
* **Cuotas:** 1 cuota. 

---

## 2. Proceso de Evaluación y Aprobación de Préstamos

### Niveles de Autonomía de Aprobación

1. **Asesor de Crédito (Rol ASESOR):**
   * Puede desembolsar hasta **S/ 1,500.00** en clientes recurrentes con calificación A1.
   * Requiere permiso explícito `puede_aprobar = true` configurado en el sistema si el monto supera S/ 1,000.
   * Evaluación obligatoria de capacidad de pago e inspección domiciliaria/negocio.
2. **Supervisor / Jefe de Créditos (Rol SUPERVISOR):**
   * Aprobación de montos entre **S/ 1,501.00** y **S/ 5,000.00**.
   * Evaluación obligatoria de capacidad de pago e inspección domiciliaria/negocio.
3. **Administrador de Sistema (Rol ADMINISTRADOR):**
   * Montos superiores a **S/ 5,000.00** o clientes con refinanciación.
   * Evaluación obligatoria de capacidad de pago e inspección domiciliaria/negocio.

### Requisitos del Cliente
* Documento Nacional de Identidad (DNI) o Carnet de Extranjería (CE) vigente.
* Comprobante de domicilio (recibo de luz/agua no mayor a 2 meses).
* Acreditar negocio u ocupación (fotos del local, boletas de compra de mercadería).
* Evaluación en centrales de riesgo (Sentinel / Infocorp / SBS) no registrar mora severa (>60 días en el sistema financiero).
* **Límite de Préstamos Activos por Cliente:** Un cliente solo puede mantener **1 préstamo activo principal a la vez**. Excepcionalmente, se permite un **2do préstamo paralelo (crédito paralelo)** únicamente si el cliente ha pagado puntualmente más del 50% de las cuotas de su primer crédito y cuenta con la aprobación explícita del **Supervisor de Créditos**.

---

## 3. Reglas de Cálculo de Cuotas e Intereses

1. **Método de Cálculo:**
   * **Interés Simple / Cuota Fija:** $Cuota = \frac{Capital + (Capital \times Tasa)}{Número De Cuotas}$
2. **Desembolso:**
   * El desembolso se realiza en efectivo desde Bóveda/Caja Chica o mediante transferencia bancaria.
   * Se genera un voucher firmado por el cliente conteniendo el Cronograma de Pagos oficial.
3. **Condonación o Amortización Anticipada:**
   * Si el cliente desea cancelar el 100% de la deuda antes del vencimiento, se aplica un descuento del 50% de los intereses futuros no devengados, previa aprobación del Supervisor.
