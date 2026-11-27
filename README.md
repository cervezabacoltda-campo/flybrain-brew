# FlyBrain-Brew: Neural Fermentation Control

## Vision
Optimize beer fermentation in real-time using a Liquid Neural Network (LNN) inspired by the connectome of the fruit fly (Drosophila melanogaster) — 139,255 neurons mapped in FlyWire (Nature 2024).

## Problem
Fermentation is a complex, nonlinear biological process. Traditional PID controllers and static models fail to adapt to strain variations, temperature shifts, and nutrient changes, leading to off-flavors, low yield, and batch loss.

## Solution
FlyBrain-Brew implements a sparse, time-continuous recurrent neural network (Liquid Neural Network) that:
- Learns dynamics from fermentation trajectories (sugar, pH, CO₂, temp, density)
- Adapts in real-time to disturbances
- Controls actuators: cooling jacket, agitator, nutrient dosing
- Runs on edge (ESP32-S3) with <10ms latency

## Stack
- **Edge**: ESP32-S3 + DS18B20 (temp), pH sensor, CO₂ sensor, density oscillator
- **Inference**: Liquid Neural Network (PyTorch/TFLite Micro) — weights derived from FlyWire connectome priors
- **Cloud**: BrewMasterAI dashboard (Node.js/React) for monitoring, retrains, alerting
- **Observability**: Loki (3101) + Promtail (9081) + Grafana (3001) — logs, metrics, traces
- **CI/CD**: GitHub Actions → FTP deploy to brewmasterai.com (existing)

## Milestones (5 weeks)
| Week | Goal |
|------|------|
| 1 | Define problem statement, secure tanque piloto, formalize empresa |
| 2 | Prototype LNN layer in Python, simulate fermentation dataset |
| 3 | Port LNN to ESP32-S3, integrate sensor readings, closed-loop control test |
| 4 | End-to-end demo: fermentation batch with FlyBrain-Brew vs PID control |
| 5 | Prepare pitch deck, video, submit to B Startup / Desafío Emprendedor 2026 (Banco Chile) |

## Hardware (BOM)
- ESP32-S3 DevKitC: $12
- DS18B20 Waterproof: $2
- Atlas Scientific pH EZO: $99
- Atlas Scientific CO₂ EZO: $149
- Density oscillator (DIY): $20
- Junction box, cables, etc.: $30
- **Total ~$312**

## Software
- Python 3.11 (training, simulation)
- PlatformIO / Arduino-ESP32 (firmware)
- Node.js v22 (BrewMasterAI backend)
- Loki/Promtail/Grafana (observability stack — already deployed)

## Open Science
- Publish connectome-derived weights under CC-BY-NC
- Fermentation dataset anonymized (optional)
- Firmware & dashboard MIT license

## Team
- **Lead Embedded**: Oscar (hardware, ESP32, sensors)
- **Lead ML/IoT**: Hermes Agent (LNN design, firmware, cloud integration)
- **Lead Fermentation**: [TBD] — master brewer for validation
- **Lead Business**: Oscar (Banco Chile postulation, networking)

## Ask
Seeking $15,000 CORFO seed grant or equivalent to:
- Finalize hardware rev B (PCB, enclosure)
- Run 3-month pilot with 3 strains (lager, ale, lambic)
- Publish results in *Journal of the Institute of Brewing*
- File provisional patent on LNN-fermentation controller

## References
1. Dorkenwald et al. (2024). Neuronal wiring diagram of an adult brain. *Nature*.
2. Hasani et al. (2022). Liquid time-constant networks. *Nature Machine Intelligence*.
3. Bajo et al. (2021). Fermentation monitoring with IoT sensors. *Food Chemistry*.