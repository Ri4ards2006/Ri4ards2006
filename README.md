<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=0,2,30&height=200&section=header&text=RICHARD%20ZUIKOV&fontSize=70&fontColor=ffffff&theme=dark&desc=Embedded%20Systems%20%7C%20Ternary%20Computing%20%7C%20RF%20%26%20Systems%20Architecture&descSize=17&descAlignY=75" width="100%" />

  <br/>

  ### ⚡ Systems & Embedded Engineer · Hardware Prototyping · Homelab Infrastructure
  > *Bridging bare-metal silicon, non-binary digital logic (Base-3), RF signal chains, and resilient Rust/Go/eBPF infrastructure.*

  <br/>

  [![Website](https://img.shields.io/badge/richardzuikov.com-00979D?style=flat-square&logo=firefoxbrowser&logoColor=white)](https://richardzuikov.com)
  [![Telegram](https://img.shields.io/badge/Telegram-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/Ri4ards2006)
  [![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/richard-zuikov-526745343)
  [![Linktree](https://img.shields.io/badge/Linktree-1DE9B6?style=flat-square&logo=linktree&logoColor=black)](https://linktr.ee/RichardZuikov)
  [![Email](https://img.shields.io/badge/Email-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:contact@richardzuikov.com)
</div>

---

## 🛠️ Core Engineering Disciplines

```text
┌───────────────────────────┬───────────────────────────┬───────────────────────────┐
│  EMBEDDED & HARDWARE      │  TERNARY, FPGA & RF       │  SYSTEMS & INFRASTRUCTURE │
│  RP2040 · ESP32 · STM32   │  Base-3 (TRICH-1) · 2B1T  │  Rust · Go · C/C++ · Goose│
│  Embassy no_std · OpenOCD │  Tang Nano 9K · Verilog   │  eBPF · Linux · Arch      │
│  KiCad · 4-Layer PCB      │  LoRa · Sub-GHz · VNA/DSP │  k3s · Docker · Tailscale │
└───────────────────────────┴───────────────────────────┴───────────────────────────┘
```

---

## 🚀 Flagship Projects & Research Labs

### 🔺 Balanced Ternary (Base-3) Computing & FPGA Hardware
* **[Ternary-trich-](https://github.com/Ri4ards2006/Ternary-trich-)** — Open-source laboratory for Balanced Ternary (`{-1, 0, +1}`) computing: T-ISA spec, Rust `trich-asm`, Go emulator, and FPGA prototyping. `Verilog` `Rust` `Go`
* **[trich1-verified-adder](https://github.com/Ri4ards2006/trich1-verified-adder)** — Formally verified balanced ternary adder architecture for the TRICH-1 accelerator. `Formal Verification` `Verilog` `Base-3`
* **[trich-spi-orchestrator](https://github.com/Ri4ards2006/trich-spi-orchestrator)** — `no_std` Rust 2B1T dual-rail weight packer (4 trits/byte) & DMA-aligned SPI streamer for Raspberry Pi Zero W → Tang Nano 9K. `Rust` `SPI` `FPGA`
* **[flux-ternary-bootloader](https://github.com/Ri4ards2006/flux-ternary-bootloader)** — Deterministic Go TCP bootloader with FLX3/CRC-32/2B1T codec, serialized GPIO SRAM bit-banging & `flx-flash` CLI. `Go` `GPIO` `Bootloader`
* **[pico-w-ternary-injector](https://github.com/Ri4ards2006/pico-w-ternary-injector)** — `no_std` Embassy Rust Pico W WiFi-to-DMA/PIO bridge replaying dual-rail ternary streams into Tang Nano 9K. `Rust` `RP2040` `PIO`

### 📡 RF, Wireless Telemetry & Signal Processing
* **[LoRA-RF-Demod-Lab-](https://github.com/Ri4ards2006/LoRA-RF-Demod-Lab-)** — Wireless DSP & FPGA demodulation lab (LoRa, nRF24, quarter-wave NCO, 3rd-order CIC/FIR pipelines). `Verilog` `DSP` `RF`
* **[flipper-subghz-demux](https://github.com/Ri4ards2006/flipper-subghz-demux)** — Zero-dependency Go Sub-GHz UART-to-MQTT baseband demuxer for Flipper Zero + Pi Zero W with CRC-16, dedup & Prometheus metrics. `Go` `MQTT` `Sub-GHz`
* **[RF-Vector-Sweeper](https://github.com/Ri4ards2006/RF-Vector-Sweeper)** — Directional RF sweeper & Go S11 Vector Network Analyzer (VSWR, complex $Z$, Touchstone `.s1p`, NanoVNA adapter, SSE stream). `Go` `VNA` `RF`
* **[lora-mqtt-bridge](https://github.com/Ri4ards2006/lora-mqtt-bridge)** — Concurrent Go Meshtastic LoRa-Mesh MQTT-to-InfluxDB v2 telemetry bridge. `Go` `LoRa` `InfluxDB`
* **[ETech-Signal-Plot-Lab](https://github.com/Ri4ards2006/ETech-Signal-Plot-Lab)** — Interactive Python/NumPy DSP & electrical engineering playground for filters, circuits, and waveforms. `Python` `DSP`

### 📟 Embedded, Edge Probes & Bare-Metal Systems
* **[go-ebpf-usb-tap](https://github.com/Ri4ards2006/go-ebpf-usb-tap)** — Passive USB-Ethernet (`libcomposite`) network probe using in-kernel **eBPF** (`cilium/ebpf`) for DNS & TLS SNI inspection on Pi Zero W. `Go` `eBPF` `Linux`
* **[zero-swd-bridge](https://github.com/Ri4ards2006/zero-swd-bridge)** — Zero-dependency **Rust** OpenOCD JTAG/SWD supervisor, native `0x1A` TCL SVF flasher & Prometheus liveness probe. `Rust` `OpenOCD` `JTAG`
* **[pico-w-enviro-monitor](https://github.com/Ri4ards2006/pico-w-enviro-monitor)** — `no_std` Embassy Rust Pico W + BME280 wireless environmental sensor node (JSON/Telegraf/Grafana). `Rust` `RP2040` `IoT`
* **[Pico-Dashboard-](https://github.com/Ri4ards2006/Pico-Dashboard-)** — Zero-dependency Rust multi-node Pico W telemetry hub, Prometheus exporter & embedded live dark-mode dashboard. `Rust` `HTTP` `Telemetry`
* **[ESP-Relay-Host](https://github.com/Ri4ards2006/ESP-Relay-Host)** · **[esp32-inmp441-mic](https://github.com/Ri4ards2006/esp32-inmp441-mic)** · **[Weather_Station2.0](https://github.com/Ri4ards2006/Weather_Station2.0)** · **[Rainyguard](https://github.com/Ri4ards2006/Rainyguard)** — ESP32 hardware & PCB projects (ATX watchdog, dual-MEMS I2S audio, modular weather & storm defense). `C++` `ESP32` `KiCad`
* **[assembly-and-c-embedded](https://github.com/Ri4ards2006/assembly-and-c-embedded)** · **[Traffic-Light](https://github.com/Ri4ards2006/Traffic-Light)** · **[Analog-Digital-Clock](https://github.com/Ri4ards2006/Analog-Digital-Clock)** — Low-level AVR/STM32 projects with modern zero-heap **Goose** & **Safe Rust** rewrites and benchmarks. `C` `Assembly` `Goose` `Rust`

### 🖥️ Systems, Tooling & Interactive TUI Labs
* **[homelab-fleet-probe](https://github.com/Ri4ards2006/homelab-fleet-probe)** — Zero-dependency Rust concurrent Homelab/RF/Gitea health probe, Prometheus exporter, Grafana dashboard & K3s `ServiceMonitor`. `Rust` `Prometheus` `k3s`
* **[trit-puzzle](https://github.com/Ri4ards2006/trit-puzzle)** · **[signal-hunter](https://github.com/Ri4ards2006/signal-hunter)** — Interactive Rust TUI/CLI engineering games built on TRICH-1 9-Trit ALU & `RF-Vector-Sweeper` S11 RLC physics. `Rust` `ratatui` `RF`
* **[GO-CORE-LAB](https://github.com/Ri4ards2006/GO-CORE-LAB)** — Modular Go framework for binary analysis, network orchestration, and hardware-software integration. `Go` `Systems`
* **[Interactive_Server_Rack_Configurator](https://github.com/Ri4ards2006/Interactive_Server_Rack_Configurator)** — Web-based 19-inch server rack planner with thermal and power budget modeling. `TypeScript` `Web`
* **[full-stack-cluster](https://github.com/Ri4ards2006/full-stack-cluster)** — Bare-metal & containerized Homelab/k3s infrastructure, service meshes, and GitOps setups. `k3s` `Docker` `Linux`
* **[Ticket_System_App](https://github.com/Ri4ards2006/Ticket_System_App)** — Lightweight ticketing platform combining Python/Flask + PostgreSQL with a zero-dependency Rust REST & Prometheus engine. `Rust` `Python` `PostgreSQL`

---

## 🗺️ Engineering Roadmap (Live)
- [x] **TRICH-1 Base-3 Stack**: Lean 4 + SymbiYosys + $3^{19}$ BIST verified adder (`trich1-verified-adder`), 2B1T SPI streamer (`trich-spi-orchestrator`), FLX3 TCP bootloader (`flux-ternary-bootloader`), and Goose 9-trit ALU port (`Ternary-trich-@feat/goose-port`, exhaustively verified 27/27 full-adder truth table).
- [x] **RF & DSP Toolchain**: Bit-exact Rust Q1.7/Q1.15 LoRa CSS Golden Model vs. Verilog RTL for **SF7** (`LoRA-RF-Demod-Lab-@feat/rust-port`; SF8–SF12 golden model only), Go/Goose `RF-Vector-Sweeper`, `flipper-subghz-demux`.
- [x] **Homelab Fleet Observability**: `homelab-fleet-probe` + K3s `ServiceMonitor` + Grafana dashboard JSON (`feat/k3s-observability`).
- [ ] **Hardware Bring-Up**: Flash `Weather_Station2.0` (`no_std` host-verified core on `feat/rust-port`, ESP32 flash pending hardware) & `Traffic-Light` (Typestate FSM + `ratatui` TUI on `feat/rust-port`, `avr-hal` pending `avr-gcc`); extend LoRA RTL beyond SF7.

---

## 🧰 Technical Arsenal

<table border="0">
  <tr>
    <td width="33%" valign="top">
      <b>Systems & Low-Level</b><br/>
      <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white" />
      <img src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white" /><br/>
      <img src="https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black" />
      <img src="https://img.shields.io/badge/C++-00599C?style=flat-square&logo=c%2B%2B&logoColor=white" /><br/>
      <img src="https://img.shields.io/badge/eBPF-F57C00?style=flat-square&logo=linux&logoColor=white" />
      <img src="https://img.shields.io/badge/Goose-6A1B9A?style=flat-square&logoColor=white" />
    </td>
    <td width="33%" valign="top">
      <b>Hardware, FPGA & RF</b><br/>
      <img src="https://img.shields.io/badge/Verilog-2B5B84?style=flat-square&logoColor=white" />
      <img src="https://img.shields.io/badge/KiCad-314652?style=flat-square&logo=kicad&logoColor=white" /><br/>
      <img src="https://img.shields.io/badge/ESP32-E7352C?style=flat-square&logo=espressif&logoColor=white" />
      <img src="https://img.shields.io/badge/Raspberry_Pi-C51A4A?style=flat-square&logo=raspberrypi&logoColor=white" /><br/>
      <img src="https://img.shields.io/badge/STM32-03234B?style=flat-square&logo=stmicroelectronics&logoColor=white" />
      <img src="https://img.shields.io/badge/Arduino-00979D?style=flat-square&logo=arduino&logoColor=white" />
    </td>
    <td width="33%" valign="top">
      <b>Infra, Observability & Web</b><br/>
      <img src="https://img.shields.io/badge/Arch_Linux-1793D1?style=flat-square&logo=arch-linux&logoColor=white" />
      <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" /><br/>
      <img src="https://img.shields.io/badge/k3s-FFC61C?style=flat-square&logo=k3s&logoColor=black" />
      <img src="https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white" /><br/>
      <img src="https://img.shields.io/badge/Tailscale-2B3137?style=flat-square&logo=tailscale&logoColor=white" />
      <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" />
    </td>
  </tr>
</table>

---

## 🔬 Lab & Infrastructure

<table border="0">
  <tr>
    <td width="50%" valign="top" align="center">
      <img src="images/home_lab.jpg" width="100%" alt="19&quot; Server Rack &amp; Homelab" />
      <br/><b>19" Server Rack & Homelab</b>
      <br/><sub>Self-Hosted Infrastructure · Cisco Switching · Ugreen NAS · k3s · Gitea & Prometheus</sub>
    </td>
    <td width="50%" valign="top" align="center">
      <img src="images/soldering_setup.jpg" width="100%" alt="Hardware &amp; Electronics Lab" />
      <br/><b>Hardware & Electronics Lab</b>
      <br/><sub>Electronics Workbench · Rigol DSO · SMD/THT Soldering · RF & Signal Analysis</sub>
    </td>
  </tr>
</table>

---

## 📊 GitHub Analytics

<div align="center">
  <img src="profile-3d-contrib/profile-night-rainbow.svg" width="100%" alt="3D Profile Contributions" />
  <br/><br/>
  <img src="https://github-readme-stats.vercel.app/api?username=Ri4ards2006&show_icons=true&theme=dark&bg_color=0d1117&border_color=00979D&icon_color=00979D&title_color=00979D" width="49%" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Ri4ards2006&layout=compact&theme=dark&bg_color=0d1117&border_color=00979D&title_color=00979D" width="49%" />
</div>

---

<div align="center">
  <sub>Let's build reliable systems. Reach out via <a href="https://richardzuikov.com">richardzuikov.com</a> or <a href="https://t.me/Ri4ards2006">Telegram</a>.</sub>
  <br/><br/>
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=0,2,30&height=80&section=footer" width="100%" />
</div>
