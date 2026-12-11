# CLAIMS — Ri4ards2006 Profile README Audit

| Claim | Beleg-Pfad | Status |
| :--- | :--- | :--- |
| `trich1-verified-adder`: Lean 4 + SymbiYosys + $3^{19}$ BIST verified adder | `trich1-verified-adder/lean/`, `formal/`, `results/bist_*.csv` | OK |
| `Ternary-trich-` Goose 9-trit ALU: exhaustively verified (27/27 full-adder) | `Ternary-trich-@feat/goose-port:goose/trich_alu.goose` | ABGESCHWÄCHT *(war missverständlich mit "Formally verified" gruppiert)* |
| `LoRA-RF-Demod-Lab-`: Bit-exact Rust Golden Model vs. Verilog RTL | `LoRA-RF-Demod-Lab-@feat/rust-port:hw/fpga/sim/tb_golden_parity.v` | ABGESCHWÄCHT *(explizit auf **SF7** eingegrenzt; SF8–SF12 = golden model only)* |
| `Weather_Station2.0`: Rust port | `Weather_Station2.0@feat/rust-port:firmware-rs/src/lib.rs` | ABGESCHWÄCHT *(als `no_std` host-verified core deklariert; kein ESP32-Flash durchgeführt)* |
| `Traffic-Light`: Typestate FSM + `ratatui` TUI | `Traffic-Light@feat/rust-port:rust-typestate/src/lib.rs` | ABGESCHWÄCHT *(`avr-hal` explizit als pending `avr-gcc` markiert)* |
| `homelab-fleet-probe` + K3s `ServiceMonitor` + Grafana JSON | `homelab-fleet-probe@feat/k3s-observability:deploy/` | OK |
| `trit-puzzle` & `signal-hunter`: Rust TUI/CLI games | `trit-puzzle/src/`, `signal-hunter/src/` | OK |
| Alle verlinkten Public-Repos existieren unter `github.com/Ri4ards2006/*` | `gh repo list Ri4ards2006 --limit 100` | OK |
