<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=0,2,30&height=180&section=header&text=RICHARD%20ZUIKOV&fontSize=64&fontColor=ffffff&theme=dark&desc=Systems%20%26%20Hardware%20Engineer%20%7C%20Embedded%20%C2%B7%20FPGA%20%C2%B7%20Linux%20Infra&descSize=16&descAlignY=75" width="100%" alt="Richard Zuikov Header" />

  <br/>

  **Systems & Hardware Engineer** building across embedded silicon, Linux kernel/networking tools, and self-hosted infrastructure — going deeper into electrical engineering and systems architecture.

  <br/>

  [![Portfolio](https://img.shields.io/badge/richardzuikov.com-00979D?style=flat-square&logo=firefoxbrowser&logoColor=white)](https://richardzuikov.com)
  [![Email](https://img.shields.io/badge/Email-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:contact@richardzuikov.com)
  [![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/richard-zuikov-526745343)
  [![Telegram](https://img.shields.io/badge/Telegram-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/Ri4ards2006)
</div>

<div align="center">
  <a href="./README.md">
    <img src="https://img.shields.io/badge/Docs-English-2ea44f?style=for-the-badge&logo=readthedocs&logoColor=white" alt="English Documentation">
  </a>
  <a href="./README.zh-CN.md">
    <img src="https://img.shields.io/badge/文档-简体中文-d93025?style=for-the-badge&logo=googletranslate&logoColor=white" alt="简体中文文档">
  </a>
  <br />
  <sub><b>English</b> · <a href="./README.zh-CN.md">简体中文</a></sub>
</div>

---

## Engineering Focus

```text
+--------------------------+--------------------------+--------------------------+
| EMBEDDED & SILICON       | RF, DSP & VERIFICATION   | LINUX SYSTEMS & INFRA    |
+--------------------------+--------------------------+--------------------------+
| RP2040 · ESP32 · STM32   | Verilog RTL · Tang Nano  | Rust · Go · C/C++ · eBPF |
| Embassy no_std · OpenOCD | LoRa CSS · Sub-GHz · VNA | Arch Linux · K3s · Docker|
| KiCad · JTAG/SWD Bringup | Lean 4 · SymbiYosys      | Prometheus · Tailscale   |
+--------------------------+--------------------------+--------------------------+
```

---

## Flagship Public Projects

| Project | Domain | Core Stack | What It Does |
| :--- | :--- | :--- | :--- |
| **[LoRA-RF-Demod-Lab-](https://github.com/Ri4ards2006/LoRA-RF-Demod-Lab-)** | RF & FPGA DSP | `Verilog` `Rust` `Python` | Fixed-point LoRa CSS demodulator RTL cross-checked against a bit-exact Rust golden model. |
| **[Ternary-trich-](https://github.com/Ri4ards2006/Ternary-trich-)** | Non-Binary Hardware | `Verilog` `Go` `Rust` | Balanced ternary (`{-1, 0, +1}`) computing lab covering T-ISA design, emulator, assembler, and FPGA prototypes. |
| **[trich1-verified-adder](https://github.com/Ri4ards2006/trich1-verified-adder)** | Formal Verification | `Lean 4` `Verilog` `SymbiYosys` | Formally verified balanced ternary adder architecture combining Lean 4 proofs with RTL model checking. |
| **[go-ebpf-usb-tap](https://github.com/Ri4ards2006/go-ebpf-usb-tap)** | Linux Kernel / Net | `Go` `eBPF` `Linux` | Passive USB-Ethernet (`libcomposite`) probe inspecting DNS and TLS SNI in-kernel on a Raspberry Pi Zero W. |
| **[flux-lang](https://github.com/Ri4ards2006/flux-lang)** | Compilers & VM | `Go (Stdlib)` | Zero-dependency compiler and 16-register bytecode VM executing inside a deterministic 1 MB static RAM heap. |
| **[homelab-fleet-probe](https://github.com/Ri4ards2006/homelab-fleet-probe)** | Infra & Observability | `Rust` `Prometheus` `K3s` | Zero-dependency concurrent Rust health probe and Prometheus exporter for homelab, RF nodes, and K3s services. |
| **[zero-swd-bridge](https://github.com/Ri4ards2006/zero-swd-bridge)** | Embedded Tooling | `Rust` `OpenOCD` `JTAG/SWD` | Headless wireless JTAG/SWD supervisor and SVF flasher for Tang Nano 9K FPGA bring-up over Pi Zero W. |

---

## Tech Stack

| Category | Tools & Languages |
| :--- | :--- |
| **Systems & Firmware** | ![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white) ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white) ![C](https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black) ![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=c%2B%2B&logoColor=white) ![eBPF](https://img.shields.io/badge/eBPF-F57C00?style=flat-square&logo=linux&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) |
| **Hardware, FPGA & RF** | ![Verilog](https://img.shields.io/badge/Verilog-2B5B84?style=flat-square&logoColor=white) ![KiCad](https://img.shields.io/badge/KiCad-314652?style=flat-square&logo=kicad&logoColor=white) ![ESP32](https://img.shields.io/badge/ESP32-E7352C?style=flat-square&logo=espressif&logoColor=white) ![Raspberry Pi](https://img.shields.io/badge/Raspberry_Pi-C51A4A?style=flat-square&logo=raspberrypi&logoColor=white) ![STM32](https://img.shields.io/badge/STM32-03234B?style=flat-square&logo=stmicroelectronics&logoColor=white) |
| **Linux & Infrastructure** | ![Arch Linux](https://img.shields.io/badge/Arch_Linux-1793D1?style=flat-square&logo=arch-linux&logoColor=white) ![K3s](https://img.shields.io/badge/K3s-FFC61C?style=flat-square&logo=k3s&logoColor=black) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white) ![Tailscale](https://img.shields.io/badge/Tailscale-2B3137?style=flat-square&logo=tailscale&logoColor=white) |

---

## The Lab

| Workstation & Homelab | Hardware & RF Bench |
| :--- | :--- |
| **19" Rack & Self-Hosted Cluster**<br/>Arch Linux daily driver, K3s cluster, Cisco switching, Ugreen NAS, Gitea, Prometheus & Grafana. | **Electronics & RF Prototyping**<br/>Rigol DSO, SMD/THT rework & soldering station, Tang Nano 9K FPGA, RP2040/ESP32 targets, Sub-GHz/LoRa testbed. |

---

## GitHub Activity

<div align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=Ri4ards2006&show_icons=true&theme=dark&bg_color=0d1117&hide_border=true&icon_color=00979D&title_color=00979D" width="49%" alt="GitHub Stats" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Ri4ards2006&layout=compact&theme=dark&bg_color=0d1117&hide_border=true&title_color=00979D" width="49%" alt="Top Languages" />
  <br/><br/>
  <img src="profile-3d-contrib/profile-night-rainbow.svg" width="100%" alt="3D Profile Contributions" />
</div>
