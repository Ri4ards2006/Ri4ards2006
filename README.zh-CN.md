<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=0,2,30&height=180&section=header&text=RICHARD%20ZUIKOV&fontSize=64&fontColor=ffffff&theme=dark&desc=Systems%20%26%20Hardware%20Engineer%20%7C%20Embedded%20%C2%B7%20FPGA%20%C2%B7%20Linux%20Infra&descSize=16&descAlignY=75" width="100%" alt="Richard Zuikov Header" />

  <br/>

  **系统与硬件工程师** — 专注于嵌入式与数字逻辑、Linux 内核/网络工具以及自托管基础设施，持续深耕电子工程与系统架构。

  <br/>

  [![Portfolio](https://img.shields.io/badge/richardzuikov.com-00979D?style=flat-square&logo=firefoxbrowser&logoColor=white)](https://richardzuikov.com)
  [![Email](https://img.shields.io/badge/Email-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:contact@richardzuikov.com)
  [![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/richard-zuikov-526745343)
  [![Telegram](https://img.shields.io/badge/Telegram-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/Ri4ards2006)
</div>

<div align="center">
  <a href="./README.md">
    <img src="https://img.shields.io/badge/Docs-English-555555?style=for-the-badge&logo=readthedocs&logoColor=white" alt="English Documentation">
  </a>
  <a href="./README.zh-CN.md">
    <img src="https://img.shields.io/badge/文档-简体中文-2ea44f?style=for-the-badge&logo=googletranslate&logoColor=white" alt="简体中文文档">
  </a>
  <br />
  <sub><a href="./README.md">English</a> · <b>简体中文</b></sub>
</div>

---

## 核心工程方向

```mermaid
flowchart LR
    A["嵌入式与硬件<br/>RP2040 · ESP32 · STM32<br/>Embassy no_std · OpenOCD<br/>KiCad · JTAG/SWD 调试"]
    B["RF、DSP 与形式化验证<br/>Verilog RTL · Tang Nano<br/>LoRa CSS · Sub-GHz · VNA<br/>Lean 4 · SymbiYosys"]
    C["Linux 系统与基础设施<br/>Rust · Go · C/C++ · eBPF<br/>Arch Linux · K3s · Docker<br/>Prometheus · Tailscale"]
```

---

## 代表性开源项目

| 项目 | 领域 | 核心技术栈 | 项目简介 |
| :--- | :--- | :--- | :--- |
| **[LoRA-RF-Demod-Lab-](https://github.com/Ri4ards2006/LoRA-RF-Demod-Lab-)** | RF 与 FPGA DSP | `Verilog` `Rust` `Python` | 定点 LoRa CSS 解调器 Verilog RTL，与逐比特对齐的 Rust Golden Model 交叉验证。 |
| **[Ternary-trich-](https://github.com/Ri4ards2006/Ternary-trich-)** | 非二进制计算硬件 | `Verilog` `Go` `Rust` | 平衡三进制（`{-1, 0, +1}`）计算实验仓库，涵盖 T-ISA 指令集、模拟器、汇编器与 FPGA 原型。 |
| **[trich1-verified-adder](https://github.com/Ri4ards2006/trich1-verified-adder)** | 形式化验证 | `Lean 4` `Verilog` `SymbiYosys` | 结合 Lean 4 定理证明与 RTL 模型检测的形式化验证平衡三进制加法器架构。 |
| **[go-ebpf-usb-tap](https://github.com/Ri4ards2006/go-ebpf-usb-tap)** | Linux 内核 / 网络 | `Go` `eBPF` `Linux` | 运行于 Raspberry Pi Zero W 的被动式 USB-Ethernet（`libcomposite`）探针，在内核态解析 DNS 与 TLS SNI。 |
| **[flux-lang](https://github.com/Ri4ards2006/flux-lang)** | 编译器与虚拟机 | `Go (Stdlib)` | 零第三方依赖的编译器与 16 寄存器字节码虚拟机，运行在确定性 1 MB 静态 RAM 堆孤岛中。 |
| **[homelab-fleet-probe](https://github.com/Ri4ards2006/homelab-fleet-probe)** | 基础设施与可观测性 | `Rust` `Prometheus` `K3s` | 零依赖并发 Rust 集群健康探测与 Prometheus Exporter，覆盖 Homelab、RF 节点与 K3s 服务。 |
| **[zero-swd-bridge](https://github.com/Ri4ards2006/zero-swd-bridge)** | 嵌入式研发工具链 | `Rust` `OpenOCD` `JTAG/SWD` | 基于 Raspberry Pi Zero W 的无头无线 JTAG/SWD 守护进程与 SVF 烧录器，用于 Tang Nano 9K 调试。 |

---

## 技术栈

| 分类 | 语言与工具 |
| :--- | :--- |
| **系统与固件** | ![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white) ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white) ![C](https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black) ![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=c%2B%2B&logoColor=white) ![eBPF](https://img.shields.io/badge/eBPF-F57C00?style=flat-square&logo=linux&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) |
| **硬件、FPGA 与 RF** | ![Verilog](https://img.shields.io/badge/Verilog-2B5B84?style=flat-square&logoColor=white) ![KiCad](https://img.shields.io/badge/KiCad-314652?style=flat-square&logo=kicad&logoColor=white) ![ESP32](https://img.shields.io/badge/ESP32-E7352C?style=flat-square&logo=espressif&logoColor=white) ![Raspberry Pi](https://img.shields.io/badge/Raspberry_Pi-C51A4A?style=flat-square&logo=raspberrypi&logoColor=white) ![STM32](https://img.shields.io/badge/STM32-03234B?style=flat-square&logo=stmicroelectronics&logoColor=white) |
| **Linux 与基础设施** | ![Arch Linux](https://img.shields.io/badge/Arch_Linux-1793D1?style=flat-square&logo=arch-linux&logoColor=white) ![K3s](https://img.shields.io/badge/K3s-FFC61C?style=flat-square&logo=k3s&logoColor=black) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white) ![Tailscale](https://img.shields.io/badge/Tailscale-2B3137?style=flat-square&logo=tailscale&logoColor=white) |

---

## 实验室与硬件环境

| 工作站与 Homelab | 硬件与射频实验台 |
| :--- | :--- |
| **19 英寸机柜与自托管集群**<br/>Arch Linux 主力开发环境、K3s 集群、Cisco 交换机、Ugreen NAS、Gitea、Prometheus 与 Grafana。 | **电子电路与 RF 原型平台**<br/>Rigol 数字示波器、SMD/THT 焊接与返修台、Tang Nano 9K FPGA、RP2040/ESP32 开发板、Sub-GHz/LoRa 测试台。 |

---

## GitHub 活动概览

<div align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=Ri4ards2006&show_icons=true&theme=dark&bg_color=0d1117&hide_border=true&icon_color=00979D&title_color=00979D" width="49%" alt="GitHub 统计" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Ri4ards2006&layout=compact&theme=dark&bg_color=0d1117&hide_border=true&title_color=00979D" width="49%" alt="常用语言" />
  <br/><br/>
  <img src="profile-3d-contrib/profile-night-rainbow.svg" width="100%" alt="3D 贡献图" />
</div>
