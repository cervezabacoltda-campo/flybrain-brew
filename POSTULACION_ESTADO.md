# FlyBrain-Brew — Estado de postulación Banco Chile (B Startup / Desafío Emprendedor 2026)

Fecha verificación: 2026-10-10
Estado: PROTOTIPO LNN completado (simulación 300 batches funcionó). Postulación incompleta — requiere pitch deck + video.

## ✅ Completado
- [x] README.md (visión, problema, solución, stack, milestones 5 semanas, BOM $312, ask $15K CORFO)
- [x] simulate_fermentation.py (dataset 300 batches, 3 estilos: ale/lager/stout)
- [x] Stack: ESP32-S3 + sensores (pH/CO2/temp/densidad) + LNN + BrewMasterAI + Loki/Grafana
- [x] Observabilidad operativa (Loki 3101, Promtail 9081, Grafana 3001)
- [x] Postulación B Startup / Desafío Emprendedor 2026 — Banco Chile

## ❌ Pendiente para completar postulación
- [ ] Pitch deck (PDF / PPTX) — se requiere para la presentación
- [ ] Video demo (3-5 min) — fermentación real vs PID
- [ ] Formulario de postulación oficial (probablemente en portal B Startup)
- [ ] Carta de intención / plan de negocio (5 semanas → 3 meses piloto)
- [ ] Certificado / registro empresa formal (si aplica)
- [ ] Prueba de concepto física: ESP32-S3 + sensores en tanque piloto

## ⚠️ Bloqueos actuales (2026-10-10)
- No hay repo git inicializado (valorar `git init` + push a GitHub para visibilidad)
- El cliente OAuth de Google Drive está funcionando (token refrescado, Drive/Sheets activos)
- Oscar está en feria vendiendo cerveza; su disponibilidad para completar la postulación es limitada
- No hay evidencia de que la postulación al portal de Banco Chile haya sido enviada

## Acciones sugeridas (orden de prioridad)
1. COMPLETAR pitch deck con datos de la simulación (300 batches, SG, pH, temp, CO2)
2. GRABAR video demo con datos reales si hay tanque piloto
3. ENVIAR formulario de postulación B Startup / Banco Chile
4. INICIALIZAR git + subir a repo público para visibilidad al jurado

## Datos de simulación (verificados hoy)
- Dataset: 300 batches, ale (10 días), seed=42, ruido realista
- SG inicial ~1.053 → final ~1.010-1.015
- pH: 5.2 → ~4.1 (acidificación por fermentación)
- Temperatura: 20-23°C con pico exotérmico (2.5°C por salud de levadura)
- CO2: pico ~45 mg/L/h durante fase activa
