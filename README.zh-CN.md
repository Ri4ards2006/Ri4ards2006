[English](README.md) | 简体中文

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=0,2,30&height=200&section=header&text=RICHARD%20ZUIKOV&fontSize=70&fontColor=ffffff&theme=dark&desc=Embedded%20Systems%20%7C%20Ternary%20Computing%20%7C%20RF%20%26%20Systems%20Architecture&descSize=17&descAlignY=75" width="100%" />

  <br/>

  ### ⚡ 系统与嵌入式工程师 · 硬件原型设计 · Homelab 基础设施
  > *深耕裸机芯片、非二进制数字逻辑（Base-3 平衡三进制）、射频信号链路，以及高可靠 Rust / Go / eBPF 系统基础设施。*

  <br/>

  [![Website](https://img.shields.io/badge/richardzuikov.com-00979D?style=flat-square&logo=firefoxbrowser&logoColor=white)](https://richardzuikov.com)
  [![Telegram](https://img.shields.io/badge/Telegram-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/Ri4ards2006)
  [![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/richard-zuikov-526745343)
  [![Linktree](https://img.shields.io/badge/Linktree-1DE9B6?style=flat-square&logo=linktree&logoColor=black)](https://linktr.ee/RichardZuikov)
  [![Email](https://img.shields.io/badge/Email-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:contact@richardzuikov.com)
</div>

---

## 🛠️ 核心工程方向

```text
┌───────────────────────────┬───────────────────────────┬───────────────────────────┐
│  嵌入式与硬件设计          │  三进制计算、FPGA 与射频   │  系统架构与基础设施        │
│  RP2040 · ESP32 · STM32   │  Base-3 (TRICH-1) · 2B1T  │  Rust · Go · C/C++ · Goose│
│  Embassy no_std · OpenOCD │  Tang Nano 9K · Verilog   │  eBPF · Linux · Arch      │
│  KiCad · 4-Layer PCB      │  LoRa · Sub-GHz · VNA/DSP │  k3s · Docker · Tailscale │
└───────────────────────────┴───────────────────────────┴───────────────────────────┘
```

---

## 🚀 代表项目与实验仓库

### 🔺 平衡三进制（Base-3）计算与 FPGA 硬件
* **[Ternary-trich-](https://github.com/Ri4ards2006/Ternary-trich-)** — 开源平衡三进制（`{-1, 0, +1}`）计算实验仓库，涵盖 T-ISA 指令集规范、Rust `trich-asm` 汇编器、Go 模拟器及 FPGA 原型验证。`Verilog` `Rust` `Go`
* **[trich1-verified-adder](https://github.com/Ri4ards2006/trich1-verified-adder)** — 面向 TRICH-1 加速器的形式化验证平衡三进制加法器架构。`Formal Verification` `Verilog` `Base-3`
* **[trich-spi-orchestrator](https://github.com/Ri4ards2006/trich-spi-orchestrator)** — 基于 `no_std` Rust 实现的 2B1T 双轨权重打包器（4 trits/byte）及 DMA 对齐 SPI 流式传输工具，用于 Raspberry Pi Zero W → Tang Nano 9K 数据馈送。`Rust` `SPI` `FPGA`
* **[flux-ternary-bootloader](https://github.com/Ri4ards2006/flux-ternary-bootloader)** — 确定性 Go TCP 引导加载程序，内置 FLX3 / CRC-32 / 2B1T 编解码、串行化 GPIO SRAM 位模拟写入及 `flx-flash` CLI。`Go` `GPIO` `Bootloader`
* **[pico-w-ternary-injector](https://github.com/Ri4ards2006/pico-w-ternary-injector)** — 基于 `no_std` Embassy Rust 的 Pico W WiFi-to-DMA/PIO 桥接固件，可将双轨三进制数据流实时回放至 Tang Nano 9K。`Rust` `RP2040` `PIO`

### 📡 射频（RF）、无线遥测与数字信号处理
* **[LoRA-RF-Demod-Lab-](https://github.com/Ri4ards2006/LoRA-RF-Demod-Lab-)** — 无线 DSP 与 FPGA 解调实验室（覆盖 LoRa、nRF24、四分之一波长 NCO 及三阶 CIC / FIR 滤波流水线）。`Verilog` `DSP` `RF`
* **[flipper-subghz-demux](https://github.com/Ri4ards2006/flipper-subghz-demux)** — 零依赖 Go Sub-GHz UART-to-MQTT 基带解复用器，面向 Flipper Zero + Pi Zero W，支持 CRC-16 校验、去重及 Prometheus 指标暴露。`Go` `MQTT` `Sub-GHz`
* **[RF-Vector-Sweeper](https://github.com/Ri4ards2006/RF-Vector-Sweeper)** — 定向射频扫频仪与 Go S11 矢量网络分析仪（支持 VSWR、复阻抗 $Z$、Touchstone `.s1p` 导出、NanoVNA 适配与 SSE 实时流）。`Go` `VNA` `RF`
* **[lora-mqtt-bridge](https://github.com/Ri4ards2006/lora-mqtt-bridge)** — 高并发 Go Meshtastic LoRa-Mesh MQTT-to-InfluxDB v2 遥测桥接服务。`Go` `LoRa` `InfluxDB`
* **[ETech-Signal-Plot-Lab](https://github.com/Ri4ards2006/ETech-Signal-Plot-Lab)** — 基于 Python / NumPy 的交互式 DSP 与电子工程实验平台，支持滤波器、电路模型与波形仿真。`Python` `DSP`

### 📟 嵌入式、边缘探针与裸机系统
* **[go-ebpf-usb-tap](https://github.com/Ri4ards2006/go-ebpf-usb-tap)** — 运行在 Pi Zero W 上的被动式 USB-Ethernet（`libcomposite`）网络探针，借助内核态 **eBPF**（`cilium/ebpf`）实现 DNS 与 TLS SNI 解析。`Go` `eBPF` `Linux`
* **[zero-swd-bridge](https://github.com/Ri4ards2006/zero-swd-bridge)** — 零依赖 **Rust** OpenOCD JTAG/SWD 守护进程，内置原生 `0x1A` TCL SVF 烧录器与 Prometheus 存活探针。`Rust` `OpenOCD` `JTAG`
* **[pico-w-enviro-monitor](https://github.com/Ri4ards2006/pico-w-enviro-monitor)** — 基于 `no_std` Embassy Rust 的 Pico W + BME280 无线环境监测节点（接入 JSON / Telegraf / Grafana）。`Rust` `RP2040` `IoT`
* **[Pico-Dashboard-](https://github.com/Ri4ards2006/Pico-Dashboard-)** — 零依赖 Rust 多节点 Pico W 遥测聚合中心，集成 Prometheus 指标导出与内嵌暗黑主题实时仪表盘。`Rust` `HTTP` `Telemetry`
* **[ESP-Relay-Host](https://github.com/Ri4ards2006/ESP-Relay-Host)** · **[esp32-inmp441-mic](https://github.com/Ri4ards2006/esp32-inmp441-mic)** · **[Weather_Station2.0](https://github.com/Ri4ards2006/Weather_Station2.0)** · **[Rainyguard](https://github.com/Ri4ards2006/Rainyguard)** — ESP32 硬件与 PCB 工程系列（涵盖 ATX 看门狗、双 MEMS I2S 音频采集、模块化气象站与防暴雨联动）。`C++` `ESP32` `KiCad`
* **[assembly-and-c-embedded](https://github.com/Ri4ards2006/assembly-and-c-embedded)** · **[Traffic-Light](https://github.com/Ri4ards2006/Traffic-Light)** · **[Analog-Digital-Clock](https://github.com/Ri4ards2006/Analog-Digital-Clock)** — 底层 AVR / STM32 嵌入式项目，包含零堆分配 **Goose** 与 **Safe Rust** 重写实现及性能基准测试。`C` `Assembly` `Goose` `Rust`

### 🖥️ 系统工具与交互式 TUI 实验
* **[homelab-fleet-probe](https://github.com/Ri4ards2006/homelab-fleet-probe)** — 零依赖 Rust 并发 Homelab / RF / Gitea 健康巡检探针，提供 Prometheus Exporter、Grafana 仪表盘及 K3s `ServiceMonitor`。`Rust` `Prometheus` `k3s`
* **[trit-puzzle](https://github.com/Ri4ards2006/trit-puzzle)** · **[signal-hunter](https://github.com/Ri4ards2006/signal-hunter)** — 基于 TRICH-1 9-Trit ALU 与 `RF-Vector-Sweeper` S11 RLC 物理模型构建的交互式 Rust TUI / CLI 工程解谜游戏。`Rust` `ratatui` `RF`
* **[GO-CORE-LAB](https://github.com/Ri4ards2006/GO-CORE-LAB)** — 模块化 Go 工具框架，聚焦二进制分析、网络编排与软硬件集成。`Go` `Systems`
* **[Interactive_Server_Rack_Configurator](https://github.com/Ri4ards2006/Interactive_Server_Rack_Configurator)** — Web 端 19 英寸机柜规划工具，支持散热与功耗预算建模。`TypeScript` `Web`
* **[full-stack-cluster](https://github.com/Ri4ards2006/full-stack-cluster)** — 裸金属与容器化 Homelab / k3s 基础设施、服务网格及 GitOps 部署方案。`k3s` `Docker` `Linux`
* **[Ticket_System_App](https://github.com/Ri4ards2006/Ticket_System_App)** — 轻量级工单系统，将 Python / Flask + PostgreSQL 与零依赖 Rust REST / Prometheus 引擎相结合。`Rust` `Python` `PostgreSQL`

---

## 🗺️ 工程路线图（实时）
- [x] **TRICH-1 Base-3 技术栈**：完成 Lean 4 + SymbiYosys + $3^{19}$ BIST 全验证加法器（`trich1-verified-adder`）、2B1T SPI 流式传输器（`trich-spi-orchestrator`）、FLX3 TCP 引导加载程序（`flux-ternary-bootloader`），以及 Goose 9-trit ALU 移植（`Ternary-trich-@feat/goose-port`，已完成 27/27 全加器真值表穷举验证）。
- [x] **射频与 DSP 工具链**：完成 **SF7** 下 Rust Q1.7/Q1.15 LoRa CSS Golden Model 与 Verilog RTL 的逐比特对齐验证（`LoRA-RF-Demod-Lab-@feat/rust-port`；SF8–SF12 当前仅包含 Golden Model），以及 Go/Goose 版 `RF-Vector-Sweeper` 和 `flipper-subghz-demux`。
- [x] **Homelab 集群可观测性**：落地 `homelab-fleet-probe` + K3s `ServiceMonitor` + Grafana 仪表盘 JSON（`feat/k3s-observability`）。
- [ ] **硬件板级调试（Bring-Up）**：推进 `Weather_Station2.0` 上板烧录（`feat/rust-port` 已完成 `no_std` 宿主机核心验证，待接硬件刷入 ESP32）与 `Traffic-Light` 实机部署（`feat/rust-port` 已完成 Typestate FSM + `ratatui` TUI，`avr-hal` 待补充 `avr-gcc` 工具链）；将 LoRa RTL 实现从 SF7 扩展至更多扩频因子。

---

## 🧰 技术栈

<table border="0">
  <tr>
    <td width="33%" valign="top">
      <b>系统与底层开发</b><br/>
      <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white" />
      <img src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white" /><br/>
      <img src="https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black" />
      <img src="https://img.shields.io/badge/C++-00599C?style=flat-square&logo=c%2B%2B&logoColor=white" /><br/>
      <img src="https://img.shields.io/badge/eBPF-F57C00?style=flat-square&logo=linux&logoColor=white" />
      <img src="https://img.shields.io/badge/Goose-6A1B9A?style=flat-square&logoColor=white" />
    </td>
    <td width="33%" valign="top">
      <b>硬件、FPGA 与射频</b><br/>
      <img src="https://img.shields.io/badge/Verilog-2B5B84?style=flat-square&logoColor=white" />
      <img src="https://img.shields.io/badge/KiCad-314652?style=flat-square&logo=kicad&logoColor=white" /><br/>
      <img src="https://img.shields.io/badge/ESP32-E7352C?style=flat-square&logo=espressif&logoColor=white" />
      <img src="https://img.shields.io/badge/Raspberry_Pi-C51A4A?style=flat-square&logo=raspberrypi&logoColor=white" /><br/>
      <img src="https://img.shields.io/badge/STM32-03234B?style=flat-square&logo=stmicroelectronics&logoColor=white" />
      <img src="https://img.shields.io/badge/Arduino-00979D?style=flat-square&logo=arduino&logoColor=white" />
    </td>
    <td width="33%" valign="top">
      <b>基础设施、可观测性与 Web</b><br/>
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

## 🔬 实验环境与基础设施

<table border="0">
  <tr>
    <td width="50%" valign="top" align="center">
      <b>🖥️ 19 英寸服务器机柜与 Homelab</b>
      <br/><sub>自托管基础设施 · Cisco 交换机 · Ugreen NAS · k3s · Gitea 与 Prometheus</sub>
    </td>
    <td width="50%" valign="top" align="center">
      <b>🔧 硬件与电子实验室</b>
      <br/><sub>电子调试台 · Rigol 数字示波器（DSO）· SMD / THT 焊接 · 射频与信号分析</sub>
    </td>
  </tr>
</table>

---

## 📊 GitHub 数据概览

<div align="center">
  <img src="profile-3d-contrib/profile-night-rainbow.svg" width="100%" alt="3D 贡献图" />
  <br/><br/>
  <img src="https://github-readme-stats.vercel.app/api?username=Ri4ards2006&show_icons=true&theme=dark&bg_color=0d1117&border_color=00979D&icon_color=00979D&title_color=00979D" width="49%" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Ri4ards2006&layout=compact&theme=dark&bg_color=0d1117&border_color=00979D&title_color=00979D" width="49%" />
</div>

---

<div align="center">
  <sub>专注构建高可靠系统。欢迎通过 <a href="https://richardzuikov.com">richardzuikov.com</a> 或 <a href="https://t.me/Ri4ards2006">Telegram</a> 交流。</sub>
  <br/><br/>
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=0,2,30&height=80&section=footer" width="100%" />
</div>
