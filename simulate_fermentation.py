"""
FlyBrain-Brew — Simulación de fermentación para datos de entrenamiento.
===========================================================
Genera datos sintéticos de fermentación cervecera realistas basados en:
- Cinética de fermentación de BeerSmith/BJCP
- Temperatura, pH, densidad (SG), CO2 por hora durante 14 días
- 3 estilos: Ale (7-10 días), Lager (14-21 días), Stout/Pilsen

Cada batch tiene 336 puntos (14 días × 24 h).
"""
import numpy as np


def simulate_fermentation(
    style="ale",
    initial_sg=1.050,
    target_fg=1.010,
    ambient_temp=20.0,
    yeast_health=0.85,
    pitch_rate=1.0,
    nutrient_addition=0.0,
    noise_level=0.0005,
    seed=None,
):
    """Simula una fermentación con cinética tipo fermentador."""
    rng = np.random.default_rng(seed)

    if style == "ale":
        duration_days = 10
        k_max = 0.22
    elif style == "lager":
        duration_days = 20
        k_max = 0.14
    elif style == "stout":
        duration_days = 14
        k_max = 0.18
    else:
        raise ValueError("style must be ale/lager/stout")

    n_hours = duration_days * 24
    t = np.arange(n_hours) / 24.0  # días

    # Cinética Monod-like de atenuación (SG descendente)
    max_attenuation = initial_sg - target_fg
    lag_days = 1.0
    # Curva logística para SG
    sg = initial_sg - max_attenuation * (
        1.0 / (1.0 + np.exp(-k_max * (t - lag_days) * 24))
    )

    # Ajustar la cola para no bajar de target_fg
    sg = np.clip(sg, None, initial_sg - 0.02)

    # Temperatura del mosto (oscilación diaria + drift por exotermia)
    daily_amp = 1.5
    base_temp = ambient_temp
    exotherm_peak = 2.5 * yeast_health  # pico de calor de fermentación
    exotherm_time = 24 * (lag_days + 3)
    exotherm = exotherm_peak * np.exp(-np.abs(t - exotherm_time / 24) / 1.5)
    temp = base_temp + daily_amp * np.sin(2 * np.pi * t) + exotherm + rng.normal(0, 0.2, n_hours)

    # pH: cae de 5.2 → 4.1 (acidificación por CO2 y ácidos orgánicos)
    ph_initial = 5.2
    ph_final = 4.1 + (0.5 - yeast_health) * 0.3
    ph = ph_initial - (ph_initial - ph_final) * (
        1.0 / (1.0 + np.exp(-0.9 * (t - lag_days) * 24))
    )

    # CO2 acumulado (mg/L/h) — pico en la fase activa
    co2_base = 5.0
    co2_peak = 45.0 * yeast_health * pitch_rate + nutrient_addition * 10
    co2 = co2_base + (co2_peak - co2_base) * np.exp(
        -0.5 * ((t - exotherm_time / 24) / 1.2) ** 2
    )

    # Densidad relativa (SG ya es densidad)
    density = sg

    # Añadir ruido realista
    sg_noisy = sg + rng.normal(0, noise_level, n_hours)
    temp_noisy = temp + rng.normal(0, 0.15, n_hours)
    ph_noisy = ph + rng.normal(0, 0.02, n_hours)
    co2_noisy = co2 + rng.normal(0, 2.0, n_hours)

    # Evento: enfriamiento controlado (si el usuario activa)
    # Aquí simplemente se deja el control manual

    return dict(
        time_days=t,
        sg=sg_noisy,
        temp=temp_noisy,
        ph=ph_noisy,
        co2=co2_noisy,
        style=style,
        initial_sg=initial_sg,
        target_fg=target_fg,
        ambient_temp=ambient_temp,
        yeast_health=yeast_health,
        pitch_rate=pitch_rate,
        duration_days=duration_days,
    )


def create_dataset(n_batches=300, style="ale", seed=None):
    """Crea un dataset de n batches con hiperparámetros variados."""
    rng = np.random.default_rng(seed)
    data = []
    for i in range(n_batches):
        batch = simulate_fermentation(
            style=style,
            initial_sg=1.044 + rng.uniform(0, 0.012),
            target_fg=1.008 + rng.uniform(0, 0.015),
            ambient_temp=18 + rng.uniform(0, 5),
            yeast_health=0.7 + rng.uniform(0, 0.4),
            pitch_rate=0.8 + rng.uniform(0, 0.6),
            nutrient_addition=0 if rng.random() > 0.3 else rng.uniform(1, 5),
            seed=rng.integers(0, 100000),
        )
        data.append(batch)
    return data


if __name__ == "__main__":
    # Generar dataset de entrenamiento
    data = create_dataset(n_batches=300, style="ale", seed=42)
    print(f"Dataset generado: {len(data)} batches")
    for i, b in enumerate(data[:3]):
        print(f"\nBatch {i+1}:")
        print(f"  SG inicial: {b['initial_sg']:.4f} → final: {b['sg'][-1]:.4f}")
        print(f"  Tiempo: {len(b['sg'])} horas ({len(b['sg'])/24:.1f} días)")
        print(f"  Temp media: {b['temp'].mean():.1f}°C, pH media: {b['ph'].mean():.2f}")
