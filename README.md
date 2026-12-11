# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-11 JST — 0.57117** (25/25; complete)

[Raw / 生データ](runs/actions-48761924735-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/48761924735/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-48761924735-1` — complete
2026-12-11T11:48:42.036373+00:00 → 2026-12-11T12:40:59.796714+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-48761924735-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/48761924735/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Environment: github-hosted-ubuntu-24.04 / Intel(R) Xeon(R) 6975P-C / Linux-7.0.0-1018-aws-x86_64-with-glibc2.39

<details><summary>Measurement settings</summary>

```json
{
  "machine": {
    "os": "Linux-7.0.0-1018-aws-x86_64-with-glibc2.39",
    "cores": 4,
    "cpu": "Intel(R) Xeon(R) 6975P-C",
    "memory_gib": 15,
    "distribution": "Ubuntu 24.04.5 LTS",
    "architecture": "x86_64"
  },
  "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
  "profile": "daily",
  "environment": "github-hosted-ubuntu-24.04",
  "image_os": "ubuntu24",
  "image_version": "20261129.29.1",
  "settings": {
    "runs": 5,
    "warmups": 1,
    "timeout_seconds": 600,
    "short_seconds": 0.05,
    "regression_warning_ratio": 1.15,
    "simulation_threads": 1,
    "waveforms": false,
    "assertions": false,
    "verilator_build_jobs": 1
  },
  "mode": "formal",
  "runs": 5,
  "tool_builds": {
    "latest": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    },
    "baseline": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    },
    "icarus": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    },
    "verilator": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    },
    "icarus_devel": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    }
  },
  "verilator_options": "--binary --timing --threads 1 --build-jobs 1; default C++ optimization; assertions/tracing off",
  "icarus_options": "-g2012; vvp -n; single process",
  "kirimasim_options": "default four-state; interpreter; no waveform/assertion request"
}
```

</details>

- `latest`: `da750929b696fadc2efc2c881c9a90a81b7f64bb` — kirimasim 0.6.1 (commit da750929b696), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261211-bbb60a4
- `icarus_devel`: `44c6434c9b9fc1f75b28ad23551dc60ea6b86745` — Icarus Verilog version 14.0 (devel) (44c6434)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0058083 | 2.5168 | 2.5109 | 0.0031239 | 34.359 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0052597 | 5.092 | 5.0867 | 0.013104 | 28.484 | 0.49363 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0036509 | 0.0027526 | 5.5591 | 5.5563 | 0.01424 | 7.3281 | 0.45191 |  |
| casez_struct (N=5000000) | verilator | measured | 4.7694 | 0.0013185 | 0.029934 | 0.028616 | 8.9959e-05 | 3.8047 | 87.747 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0036771 | 0.0025447 | 5.1691 | 5.1666 | 0.015231 | 7.6836 | 0.486 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0057287 | 4.0005 | 3.9948 | 0.0077971 | 34.387 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0053522 | 13.567 | 13.561 | 0.0094317 | 28.535 | 0.29458 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0047736 | 0.0027594 | 19.587 | 19.585 | 0.017971 | 7.4375 | 0.20398 |  |
| comb_chain (N=3000000) | verilator | measured | 5.6142 | 0.001333 | 0.32418 | 0.32285 | 0.00043307 | 3.8438 | 12.374 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0038665 | 0.0025061 | 11.283 | 11.28 | 0.017248 | 7.75 | 0.35414 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0061358 | 4.3396 | 4.3335 | 0.0060632 | 36.414 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0051883 | 5.541 | 5.5359 | 0.011998 | 28.297 | 0.7828 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0056561 | 0.0027696 | 10.355 | 10.352 | 0.011915 | 7.3984 | 0.41861 |  |
| dyn_queue (N=4000000) | verilator | measured | 4.8784 | 0.0013366 | 0.10385 | 0.10251 | 0.0013253 | 3.8477 | 42.274 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0035739 | 0.0026348 | 9.6518 | 9.6492 | 0.064623 | 7.7461 | 0.4491 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0055058 | 5.7874 | 5.7819 | 0.0019035 | 34.387 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0050559 | 7.046 | 7.041 | 0.01508 | 28.316 | 0.82118 |  |
| fork_join (N=4000000) | icarus | measured | 0.0042359 | 0.0026197 | 9.0102 | 9.0075 | 0.013243 | 7.3477 | 0.6419 |  |
| fork_join (N=4000000) | verilator | measured | 5.7012 | 0.0013529 | 1.7811 | 1.7797 | 0.004564 | 3.8242 | 3.2488 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0037528 | 0.0023597 | 6.7694 | 6.7671 | 0.0094321 | 7.6953 | 0.85442 |  |
| func_call (N=1500000) | latest | measured | — | 0.0051168 | 4.357 | 4.3518 | 0.014121 | 34.289 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0049284 | 6.7489 | 6.744 | 0.036594 | 28.383 | 0.6453 |  |
| func_call (N=1500000) | icarus | measured | 0.0042979 | 0.0027001 | 15.233 | 15.23 | 0.030968 | 7.3516 | 0.28574 |  |
| func_call (N=1500000) | verilator | measured | 4.7914 | 0.0013076 | 0.0081732 | 0.0068655 | 0.00019836 | 0.31641 | 633.87 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0036588 | 0.0024442 | 10.589 | 10.586 | 0.05348 | 7.6992 | 0.41108 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0082256 | 4.9219 | 4.9137 | 0.001748 | 36.375 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0059397 | 7.6759 | 7.67 | 0.022732 | 28.352 | 0.64064 |  |
| gate_udp (N=400000) | icarus | measured | 0.0055699 | 0.003634 | 4.9229 | 4.9193 | 0.0079596 | 7.4609 | 0.99886 |  |
| gate_udp (N=400000) | verilator | measured | 5.5566 | 0.0013117 | 0.06307 | 0.061758 | 0.00031876 | 3.8203 | 79.563 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0048916 | 0.0035108 | 4.5762 | 4.5727 | 0.017857 | 7.7695 | 1.0746 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.007302 | 3.4789 | 3.4716 | 0.010183 | 36.246 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0066033 | 7.2671 | 7.2605 | 0.036392 | 28.309 | 0.47816 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0046987 | 0.0031447 | 6.0794 | 6.0762 | 0.0051902 | 7.4023 | 0.57135 |  |
| mem_rw (N=4000000) | verilator | measured | 5.6258 | 0.0013448 | 0.97669 | 0.97534 | 0.00011987 | 3.8516 | 3.5594 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0037228 | 0.0031344 | 4.2132 | 4.2101 | 0.017664 | 7.7461 | 0.8246 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0055457 | 0.081821 | 0.076275 | 0.00079091 | 110.3 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0045623 | 0.15293 | 0.14837 | 0.0014738 | 124.48 | 0.51411 |  |
| nba_burst (N=500000) | icarus | measured | 0.0036658 | 0.0022185 | 0.16918 | 0.16697 | 0.00056705 | 33.836 | 0.45683 |  |
| nba_burst (N=500000) | verilator | measured | 5.5089 | 0.0012545 | 0.0013544 | 9.9948e-05 | 8.2895e-05 | 0.31641 | 763.15 | short incremental time; sensitive to timing noise; incremental time is close to observed dispersion |
| nba_burst (N=500000) | icarus_devel | measured | 0.0035224 | 0.0023043 | 0.16568 | 0.16338 | 0.0002487 | 34.184 | 0.46687 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0073161 | 12.002 | 11.994 | 0.014546 | 36.414 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0054797 | 35.508 | 35.503 | 0.12724 | 28.457 | 0.33784 |  |
| nba_shift (N=1000000) | icarus | measured | 0.005508 | 0.0029965 | 34.521 | 34.518 | 0.028046 | 7.457 | 0.34748 |  |
| nba_shift (N=1000000) | verilator | measured | 5.6657 | 0.0013394 | 0.28512 | 0.28378 | 0.0010065 | 3.8555 | 42.266 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0040844 | 0.0029943 | 33.504 | 33.501 | 0.034944 | 7.8125 | 0.35803 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.0096657 | 5.5941 | 5.5845 | 0.019892 | 38.348 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0071743 | 10.425 | 10.418 | 0.045589 | 30.398 | 0.53606 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0064336 | 0.0037007 | 8.5814 | 8.5777 | 0.015062 | 7.8359 | 0.65104 |  |
| proc_wait (N=1000000) | verilator | measured | 7.4893 | 0.0013972 | 2.9218 | 2.9204 | 0.0057721 | 3.9844 | 1.9122 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0052451 | 0.0035937 | 7.9555 | 7.9519 | 0.007523 | 8.2148 | 0.70228 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0051882 | 3.3022 | 3.297 | 0.0072445 | 36.398 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0048952 | 5.8427 | 5.8378 | 0.0092017 | 28.316 | 0.56476 |  |
| string_fmt (N=500000) | icarus | measured | 0.0040939 | 0.0026952 | 15.054 | 15.051 | 0.029247 | 7.4023 | 0.21905 |  |
| string_fmt (N=500000) | verilator | measured | 4.8096 | 0.0013199 | 0.19939 | 0.19807 | 5.3907e-05 | 3.9375 | 16.645 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0036211 | 0.002614 | 11.436 | 11.433 | 0.033653 | 7.7227 | 0.28837 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0058166 | 2.4231 | 2.4173 | 0.005451 | 34.328 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0054017 | 7.183 | 7.1776 | 0.06548 | 28.336 | 0.33678 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0043485 | 0.0025833 | 14.629 | 14.627 | 0.0086836 | 7.3359 | 0.16526 |  |
| wide_arith (N=1500000) | verilator | measured | 4.8669 | 0.0013001 | 0.12008 | 0.11878 | 0.00096628 | 3.8125 | 20.351 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.003735 | 0.0024536 | 2.709 | 2.7065 | 0.006858 | 7.6328 | 0.89312 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0056718 | 0.86228 | 0.85661 | 0.0031539 | 34.371 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0053075 | 1.7536 | 1.7483 | 0.0096421 | 28.602 | 0.48998 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0041999 | 0.0027282 | 3.2158 | 3.2131 | 0.005586 | 7.3516 | 0.2666 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.003915 | 0.0027997 | 2.2484 | 2.2456 | 0.0055154 | 7.6641 | 0.38146 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0065969 | 0.38728 | 0.38068 | 0.0023124 | 34.387 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0053003 | 0.77597 | 0.77067 | 0.00081368 | 28.543 | 0.49396 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0043397 | 0.0025952 | 0.56001 | 0.55742 | 0.0010014 | 7.4453 | 0.68294 |  |
| fifo_stream (N=200000) | verilator | measured | 5.5941 | 0.0013067 | 0.063463 | 0.062156 | 0.00021716 | 3.8242 | 6.1246 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0042318 | 0.002381 | 0.48241 | 0.48003 | 0.0011667 | 7.7656 | 0.79303 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0064153 | 0.38244 | 0.37602 | 0.004851 | 34.414 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0055013 | 0.71125 | 0.70575 | 0.0010059 | 28.531 | 0.5328 |  |
| uart_loopback (N=20000) | icarus | measured | 0.004701 | 0.0028677 | 0.33465 | 0.33178 | 0.0026272 | 7.4414 | 1.1333 |  |
| uart_loopback (N=20000) | verilator | measured | 5.6728 | 0.0013237 | 0.074385 | 0.073061 | 6.7391e-05 | 3.8516 | 5.1467 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0040897 | 0.0027251 | 0.28658 | 0.28386 | 0.0006005 | 7.75 | 1.3247 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0076265 | 0.87383 | 0.86621 | 0.0037243 | 34.469 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0057608 | 2.1586 | 2.1529 | 0.0031483 | 28.418 | 0.40235 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0047998 | 0.0030201 | 0.72633 | 0.72331 | 0.00084374 | 7.4609 | 1.1976 |  |
| bus_fabric (N=150000) | verilator | measured | 5.6163 | 0.0013064 | 0.0813 | 0.079994 | 7.4434e-05 | 3.8516 | 10.828 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0044773 | 0.00272 | 0.6466 | 0.64388 | 0.0023551 | 7.8164 | 1.3453 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.01583 | 4.8262 | 4.8104 | 0.011392 | 42.305 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.010303 | 11.31 | 11.3 | 0.0054987 | 36.375 | 0.42571 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.0095169 | 0.0090983 | 25.892 | 25.883 | 0.047422 | 8.2773 | 0.18585 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 5.7916 | 0.0013499 | 0.027142 | 0.025792 | 0.00056624 | 3.8477 | 186.51 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.0092601 | 0.0086852 | 7.9202 | 7.9115 | 0.051491 | 8.5547 | 0.60803 |  |
| event_fanout (N=50000) | latest | measured | — | 0.019812 | 2.4272 | 2.4074 | 0.0064947 | 42.352 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.012475 | 2.8891 | 2.8766 | 0.017079 | 42.547 | 0.83689 |  |
| event_fanout (N=50000) | icarus | measured | 0.011854 | 0.0073163 | 3.4373 | 3.43 | 0.0023211 | 9.1133 | 0.70187 |  |
| event_fanout (N=50000) | verilator | measured | 6.1564 | 0.0013431 | 0.054583 | 0.05324 | 0.00011237 | 3.8477 | 45.219 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.010006 | 0.0069782 | 3.0162 | 3.0092 | 0.0067895 | 9.4453 | 0.80001 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0058541 | 4.3515 | 4.3457 | 0.019911 | 34.324 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0051139 | 10.252 | 10.247 | 0.071203 | 28.359 | 0.42409 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0046002 | 0.0027443 | 23.918 | 23.916 | 0.048291 | 7.3359 | 0.18171 |  |
| word_boundary (N=4000000) | verilator | measured | 4.9565 | 0.0012974 | 0.038164 | 0.036867 | 4.7025e-05 | 3.8047 | 117.87 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0038682 | 0.0025625 | 8.3419 | 8.3393 | 0.014986 | 7.6445 | 0.5211 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0065039 | 0.13271 | 0.12621 | 0.0028756 | 34.348 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0051444 | 1.1591 | 1.154 | 0.0027581 | 28.48 | 0.10937 |  |
| wide_divide (N=80000) | icarus | measured | 0.0039453 | 0.0024037 | 1.0675 | 1.0651 | 0.0014177 | 7.3125 | 0.1185 |  |
| wide_divide (N=80000) | verilator | measured | 4.9185 | 0.0012977 | 0.0095426 | 0.0082449 | 4.4106e-05 | 0.31641 | 15.308 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0037549 | 0.0021533 | 0.54061 | 0.53846 | 0.0027418 | 7.6562 | 0.23439 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0055539 | 1.6903 | 1.6847 | 0.012679 | 34.273 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0051074 | 6.1366 | 6.1315 | 0.018464 | 28.301 | 0.27477 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0049853 | 0.0027402 | 8.9379 | 8.9352 | 0.045675 | 7.3438 | 0.18855 |  |
| packed_slice (N=1500000) | verilator | measured | 4.8949 | 0.0013239 | 0.093385 | 0.092061 | 0.00028091 | 3.8359 | 18.3 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.003814 | 0.0026055 | 3.335 | 3.3324 | 0.0020272 | 7.6562 | 0.50556 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.042163 | 2.5025 | 2.4603 | 0.0052457 | 44.34 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.048536 | 5.225 | 5.1764 | 0.0019851 | 42.48 | 0.4753 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0039931 | 0.026145 | 12.424 | 12.398 | 0.0064889 | 7.8633 | 0.19844 |  |
| memory_scatter (N=5000000) | verilator | measured | 4.9441 | 0.0014562 | 0.008456 | 0.0069998 | 1.1475e-05 | 0.31641 | 351.49 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0039253 | 0.016571 | 7.0348 | 7.0182 | 0.027285 | 8.1719 | 0.35057 |  |
| clock_domains (N=20000) | latest | measured | — | 0.005596 | 0.11794 | 0.11235 | 0.00030616 | 34.277 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0053771 | 0.21482 | 0.20944 | 0.00070109 | 28.484 | 0.5364 |  |
| clock_domains (N=20000) | icarus | measured | 0.0047115 | 0.0027118 | 0.10987 | 0.10716 | 1.207e-05 | 7.4141 | 1.0484 |  |
| clock_domains (N=20000) | verilator | measured | 5.772 | 0.0013197 | 0.074049 | 0.07273 | 0.00014068 | 3.8203 | 1.5447 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0039621 | 0.0025877 | 0.099597 | 0.097009 | 0.00090121 | 7.7266 | 1.1581 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0068728 | 0.11999 | 0.11311 | 0.00022762 | 34.402 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0052434 | 0.17169 | 0.16645 | 0.00021527 | 28.547 | 0.67957 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.004766 | 0.0027387 | 0.24203 | 0.23929 | 0.00047905 | 7.3516 | 0.4727 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0038344 | 0.0024676 | 0.22814 | 0.22567 | 0.00026858 | 7.6562 | 0.50124 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0059674 | 0.16321 | 0.15725 | 0.00069399 | 34.465 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0055178 | 0.34847 | 0.34296 | 0.0057641 | 28.48 | 0.4585 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0050221 | 0.0028033 | 0.47163 | 0.46882 | 0.0012221 | 7.3477 | 0.33541 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0038242 | 0.0027583 | 0.45674 | 0.45399 | 0.0014872 | 7.668 | 0.34637 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.51235; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.48998; 1/1; fourstate_mix
- **icarus-common**: 0.39653; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.2666; 1/1; fourstate_mix
- **verilator-common**: 30.128; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.46109; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.53446; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.39763; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.34834; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 26.916; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.57117; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
## Latest weekly attempt

[JSON](latest-weekly.json)

**Run:** `actions-47750726809-1` — complete
2026-12-07T05:31:53.148263+00:00 → 2026-12-07T06:08:49.812131+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-47750726809-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/47750726809/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Environment: github-hosted-ubuntu-24.04 / AMD EPYC 9V74 80-Core Processor / Linux-7.0.0-1020-azure-x86_64-with-glibc2.39

<details><summary>Measurement settings</summary>

```json
{
  "machine": {
    "os": "Linux-7.0.0-1020-azure-x86_64-with-glibc2.39",
    "cores": 4,
    "cpu": "AMD EPYC 9V74 80-Core Processor",
    "memory_gib": 16,
    "distribution": "Ubuntu 24.04.5 LTS",
    "architecture": "x86_64"
  },
  "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
  "profile": "weekly",
  "environment": "github-hosted-ubuntu-24.04",
  "image_os": "ubuntu24",
  "image_version": "20261129.29.1",
  "settings": {
    "runs": 5,
    "warmups": 1,
    "timeout_seconds": 600,
    "short_seconds": 0.05,
    "regression_warning_ratio": 1.15,
    "simulation_threads": 1,
    "waveforms": false,
    "assertions": false,
    "verilator_build_jobs": 1
  },
  "mode": "formal",
  "runs": 5,
  "tool_builds": {
    "latest": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    },
    "baseline": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    },
    "icarus": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    },
    "verilator": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    },
    "icarus_devel": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    }
  },
  "verilator_options": "--binary --timing --threads 1 --build-jobs 1; default C++ optimization; assertions/tracing off",
  "icarus_options": "-g2012; vvp -n; single process",
  "kirimasim_options": "default four-state; interpreter; no waveform/assertion request"
}
```

</details>

- `latest`: `fe2d808db8f6f63cefe6d3110cae3403909ddc7f` — kirimasim 0.6.1 (commit fe2d808db8f6), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261207-bbb60a4
- `icarus_devel`: `70e06496c7d59d3f87f2ad040d9087922f00cff4` — Icarus Verilog version 14.0 (devel) (70e0649)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| large_hierarchy (N=20000) | latest | measured | — | 0.18917 | 17.93 | 17.741 | 0.16403 | 124.3 | — |  |
| large_hierarchy (N=20000) | baseline | measured | — | 0.12149 | 30.92 | 30.799 | 1.3499 | 108.42 | 0.57604 |  |
| large_hierarchy (N=20000) | icarus | measured | 0.13693 | 0.089147 | 74.879 | 74.79 | 0.16725 | 23.035 | 0.23721 |  |
| large_hierarchy (N=20000) | verilator | measured | 12.529 | 0.0016736 | 0.080737 | 0.079063 | 0.0016985 | 3.8828 | 224.39 |  |
| large_hierarchy (N=20000) | icarus_devel | measured | 0.1453 | 0.084563 | 12.03 | 11.946 | 0.045215 | 23.352 | 1.4851 |  |
| large_memory (N=500000) | latest | measured | — | 0.062879 | 13.971 | 13.908 | 0.035031 | 46.539 | — |  |
| large_memory (N=500000) | baseline | measured | — | 0.11332 | 32.919 | 32.806 | 0.24915 | 44.449 | 0.42395 |  |
| large_memory (N=500000) | icarus | measured | 0.0049072 | 0.17128 | 49.573 | 49.402 | 0.32985 | 11.363 | 0.28153 |  |
| large_memory (N=500000) | verilator | measured | 6.6426 | 0.0024104 | 0.10807 | 0.10566 | 9.0325e-05 | 4.8164 | 131.63 |  |
| large_memory (N=500000) | icarus_devel | measured | 0.0049054 | 0.11866 | 41.016 | 40.898 | 0.23958 | 11.633 | 0.34007 |  |
| stream_pipeline (N=250000) | latest | measured | — | 0.0084832 | 11.742 | 11.733 | 0.068528 | 36.59 | — |  |
| stream_pipeline (N=250000) | baseline | measured | — | 0.006261 | 28.964 | 28.958 | 0.10304 | 28.48 | 0.40518 |  |
| stream_pipeline (N=250000) | icarus | measured | 0.0073902 | 0.0053736 | 67.343 | 67.338 | 0.074976 | 7.5273 | 0.17424 |  |
| stream_pipeline (N=250000) | verilator | measured | 6.4094 | 0.0016916 | 0.099759 | 0.098067 | 0.00012001 | 3.8633 | 119.64 |  |
| stream_pipeline (N=250000) | icarus_devel | measured | 0.0059779 | 0.0053404 | 53.435 | 53.43 | 0.14311 | 7.8398 | 0.2196 |  |

Fixed comparison sets (all members required):

- **weekly-regression**: 0.46253; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-icarus**: 0.22661; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-verilator**: 152.32; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-icarus14-common**: 0.48045; 3/3; large_hierarchy, large_memory, stream_pipeline

## Separate environment / definition series

### `05227818244499f5`

1 runs; 2026-12-10T10:13:22.904264+00:00 → 2026-12-10T10:13:22.904264+00:00

Definition: `daily-v4-icarus14`; case count: **25**

![regression-common](charts/05227818244499f5a87e7381b053c2a9f52459c08ad7203a3053e68ef9572748/regression-common.svg)

![regression-fourstate](charts/05227818244499f5a87e7381b053c2a9f52459c08ad7203a3053e68ef9572748/regression-fourstate.svg)

![icarus-common](charts/05227818244499f5a87e7381b053c2a9f52459c08ad7203a3053e68ef9572748/icarus-common.svg)

![icarus-fourstate](charts/05227818244499f5a87e7381b053c2a9f52459c08ad7203a3053e68ef9572748/icarus-fourstate.svg)

![verilator-common](charts/05227818244499f5a87e7381b053c2a9f52459c08ad7203a3053e68ef9572748/verilator-common.svg)

![expanded-regression-common](charts/05227818244499f5a87e7381b053c2a9f52459c08ad7203a3053e68ef9572748/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/05227818244499f5a87e7381b053c2a9f52459c08ad7203a3053e68ef9572748/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/05227818244499f5a87e7381b053c2a9f52459c08ad7203a3053e68ef9572748/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/05227818244499f5a87e7381b053c2a9f52459c08ad7203a3053e68ef9572748/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/05227818244499f5a87e7381b053c2a9f52459c08ad7203a3053e68ef9572748/expanded-verilator-common.svg)

![daily-overall-icarus14](charts/05227818244499f5a87e7381b053c2a9f52459c08ad7203a3053e68ef9572748/daily-overall-icarus14.svg)

Runs, including failures:

- [actions-48508537668-1](runs/actions-48508537668-1.json): incomplete — `2fc029a533d9`
### `54b46ceab09c376c`

1 runs; 2026-12-07T05:31:53.148263+00:00 → 2026-12-07T05:31:53.148263+00:00

Definition: `weekly-v2-icarus14`; case count: **3**

![weekly-regression](charts/54b46ceab09c376c332b4a3ae1e26e25469c5b9894211987f3177641cb8065c8/weekly-regression.svg)

![weekly-icarus](charts/54b46ceab09c376c332b4a3ae1e26e25469c5b9894211987f3177641cb8065c8/weekly-icarus.svg)

![weekly-verilator](charts/54b46ceab09c376c332b4a3ae1e26e25469c5b9894211987f3177641cb8065c8/weekly-verilator.svg)

![weekly-icarus14-common](charts/54b46ceab09c376c332b4a3ae1e26e25469c5b9894211987f3177641cb8065c8/weekly-icarus14-common.svg)

Runs, including failures:

- [actions-47750726809-1](runs/actions-47750726809-1.json): complete — `fe2d808db8f6`
### `3d4202a18fc49303`

1 runs; 2026-12-06T02:58:55.157986+00:00 → 2026-12-06T02:58:55.157986+00:00

Definition: `daily-v4-icarus14`; case count: **25**

![regression-common](charts/3d4202a18fc4930371bda7100f8ba71928c51ac39979d414c530828d190e8b09/regression-common.svg)

![regression-fourstate](charts/3d4202a18fc4930371bda7100f8ba71928c51ac39979d414c530828d190e8b09/regression-fourstate.svg)

![icarus-common](charts/3d4202a18fc4930371bda7100f8ba71928c51ac39979d414c530828d190e8b09/icarus-common.svg)

![icarus-fourstate](charts/3d4202a18fc4930371bda7100f8ba71928c51ac39979d414c530828d190e8b09/icarus-fourstate.svg)

![verilator-common](charts/3d4202a18fc4930371bda7100f8ba71928c51ac39979d414c530828d190e8b09/verilator-common.svg)

![expanded-regression-common](charts/3d4202a18fc4930371bda7100f8ba71928c51ac39979d414c530828d190e8b09/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/3d4202a18fc4930371bda7100f8ba71928c51ac39979d414c530828d190e8b09/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/3d4202a18fc4930371bda7100f8ba71928c51ac39979d414c530828d190e8b09/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/3d4202a18fc4930371bda7100f8ba71928c51ac39979d414c530828d190e8b09/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/3d4202a18fc4930371bda7100f8ba71928c51ac39979d414c530828d190e8b09/expanded-verilator-common.svg)

![daily-overall-icarus14](charts/3d4202a18fc4930371bda7100f8ba71928c51ac39979d414c530828d190e8b09/daily-overall-icarus14.svg)

Runs, including failures:

- [actions-47594389838-1](runs/actions-47594389838-1.json): complete — `1a5838e35997`
### `8f4839db651e1977`

3 runs; 2026-12-04T00:09:42.214387+00:00 → 2026-12-08T08:08:51.497170+00:00

Definition: `daily-v4-icarus14`; case count: **25**

![regression-common](charts/8f4839db651e1977de4f5afe0a91ab52cb3497eabedf58b0aeeab44a78e11cc9/regression-common.svg)

![regression-fourstate](charts/8f4839db651e1977de4f5afe0a91ab52cb3497eabedf58b0aeeab44a78e11cc9/regression-fourstate.svg)

![icarus-common](charts/8f4839db651e1977de4f5afe0a91ab52cb3497eabedf58b0aeeab44a78e11cc9/icarus-common.svg)

![icarus-fourstate](charts/8f4839db651e1977de4f5afe0a91ab52cb3497eabedf58b0aeeab44a78e11cc9/icarus-fourstate.svg)

![verilator-common](charts/8f4839db651e1977de4f5afe0a91ab52cb3497eabedf58b0aeeab44a78e11cc9/verilator-common.svg)

![expanded-regression-common](charts/8f4839db651e1977de4f5afe0a91ab52cb3497eabedf58b0aeeab44a78e11cc9/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/8f4839db651e1977de4f5afe0a91ab52cb3497eabedf58b0aeeab44a78e11cc9/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/8f4839db651e1977de4f5afe0a91ab52cb3497eabedf58b0aeeab44a78e11cc9/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/8f4839db651e1977de4f5afe0a91ab52cb3497eabedf58b0aeeab44a78e11cc9/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/8f4839db651e1977de4f5afe0a91ab52cb3497eabedf58b0aeeab44a78e11cc9/expanded-verilator-common.svg)

![daily-overall-icarus14](charts/8f4839db651e1977de4f5afe0a91ab52cb3497eabedf58b0aeeab44a78e11cc9/daily-overall-icarus14.svg)

Runs, including failures:

- [actions-48004852407-1](runs/actions-48004852407-1.json): complete — `6351c8286d4c`
- [actions-47467595691-1](runs/actions-47467595691-1.json): complete — `81e6e9f21cc4`
- [actions-47197219982-1](runs/actions-47197219982-1.json): complete — `d9d771544d55`
### `d0f825234d648217`

4 runs; 2026-12-02T17:20:20.036833+00:00 → 2026-12-11T11:48:42.036373+00:00

Definition: `daily-v4-icarus14`; case count: **25**

![regression-common](charts/d0f825234d6482173f20f210f652d58781a68c426cf910fca216d11661ee60f6/regression-common.svg)

![regression-fourstate](charts/d0f825234d6482173f20f210f652d58781a68c426cf910fca216d11661ee60f6/regression-fourstate.svg)

![icarus-common](charts/d0f825234d6482173f20f210f652d58781a68c426cf910fca216d11661ee60f6/icarus-common.svg)

![icarus-fourstate](charts/d0f825234d6482173f20f210f652d58781a68c426cf910fca216d11661ee60f6/icarus-fourstate.svg)

![verilator-common](charts/d0f825234d6482173f20f210f652d58781a68c426cf910fca216d11661ee60f6/verilator-common.svg)

![expanded-regression-common](charts/d0f825234d6482173f20f210f652d58781a68c426cf910fca216d11661ee60f6/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/d0f825234d6482173f20f210f652d58781a68c426cf910fca216d11661ee60f6/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/d0f825234d6482173f20f210f652d58781a68c426cf910fca216d11661ee60f6/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/d0f825234d6482173f20f210f652d58781a68c426cf910fca216d11661ee60f6/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/d0f825234d6482173f20f210f652d58781a68c426cf910fca216d11661ee60f6/expanded-verilator-common.svg)

![daily-overall-icarus14](charts/d0f825234d6482173f20f210f652d58781a68c426cf910fca216d11661ee60f6/daily-overall-icarus14.svg)

Runs, including failures:

- [actions-48761924735-1](runs/actions-48761924735-1.json): complete — `da750929b696`
- [actions-48231194945-1](runs/actions-48231194945-1.json): complete — `2fc029a533d9`
- [actions-47731784068-1](runs/actions-47731784068-1.json): complete — `8c789ccfafd0`
- [actions-46922624580-1](runs/actions-46922624580-1.json): complete — `5ff8a0ed5f29`
### `2fb3ee139778049d`

1 runs; 2026-12-01T10:09:58.145050+00:00 → 2026-12-01T10:09:58.145050+00:00

Definition: `daily-v4-icarus14`; case count: **25**

![regression-common](charts/2fb3ee139778049db99d34fcb88ed1aee4b19c19f87331c5ae1b6b951eb45380/regression-common.svg)

![regression-fourstate](charts/2fb3ee139778049db99d34fcb88ed1aee4b19c19f87331c5ae1b6b951eb45380/regression-fourstate.svg)

![icarus-common](charts/2fb3ee139778049db99d34fcb88ed1aee4b19c19f87331c5ae1b6b951eb45380/icarus-common.svg)

![icarus-fourstate](charts/2fb3ee139778049db99d34fcb88ed1aee4b19c19f87331c5ae1b6b951eb45380/icarus-fourstate.svg)

![verilator-common](charts/2fb3ee139778049db99d34fcb88ed1aee4b19c19f87331c5ae1b6b951eb45380/verilator-common.svg)

![expanded-regression-common](charts/2fb3ee139778049db99d34fcb88ed1aee4b19c19f87331c5ae1b6b951eb45380/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/2fb3ee139778049db99d34fcb88ed1aee4b19c19f87331c5ae1b6b951eb45380/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/2fb3ee139778049db99d34fcb88ed1aee4b19c19f87331c5ae1b6b951eb45380/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/2fb3ee139778049db99d34fcb88ed1aee4b19c19f87331c5ae1b6b951eb45380/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/2fb3ee139778049db99d34fcb88ed1aee4b19c19f87331c5ae1b6b951eb45380/expanded-verilator-common.svg)

![daily-overall-icarus14](charts/2fb3ee139778049db99d34fcb88ed1aee4b19c19f87331c5ae1b6b951eb45380/daily-overall-icarus14.svg)

Runs, including failures:

- [actions-46616049617-1](runs/actions-46616049617-1.json): complete — `87a1e5d50b40`
### `04607a863e9eefeb`

1 runs; 2026-11-30T05:02:13.807575+00:00 → 2026-11-30T05:02:13.807575+00:00

Definition: `weekly-v2-icarus14`; case count: **3**

![weekly-regression](charts/04607a863e9eefeb81af9e860b4cc554592fdb1a92a804c2cec0c27b44d13a36/weekly-regression.svg)

![weekly-icarus](charts/04607a863e9eefeb81af9e860b4cc554592fdb1a92a804c2cec0c27b44d13a36/weekly-icarus.svg)

![weekly-verilator](charts/04607a863e9eefeb81af9e860b4cc554592fdb1a92a804c2cec0c27b44d13a36/weekly-verilator.svg)

![weekly-icarus14-common](charts/04607a863e9eefeb81af9e860b4cc554592fdb1a92a804c2cec0c27b44d13a36/weekly-icarus14-common.svg)

Runs, including failures:

- [actions-46353834173-1](runs/actions-46353834173-1.json): complete — `8f4ced235ec2`
### `9ae54601059f9e60`

4 runs; 2026-11-26T03:20:54.621535+00:00 → 2026-11-30T02:07:01.434075+00:00

Definition: `daily-v4-icarus14`; case count: **25**

![regression-common](charts/9ae54601059f9e602e534318e0e07cef31e00031d7fb64551ba73fa4e2a50ae7/regression-common.svg)

![regression-fourstate](charts/9ae54601059f9e602e534318e0e07cef31e00031d7fb64551ba73fa4e2a50ae7/regression-fourstate.svg)

![icarus-common](charts/9ae54601059f9e602e534318e0e07cef31e00031d7fb64551ba73fa4e2a50ae7/icarus-common.svg)

![icarus-fourstate](charts/9ae54601059f9e602e534318e0e07cef31e00031d7fb64551ba73fa4e2a50ae7/icarus-fourstate.svg)

![verilator-common](charts/9ae54601059f9e602e534318e0e07cef31e00031d7fb64551ba73fa4e2a50ae7/verilator-common.svg)

![expanded-regression-common](charts/9ae54601059f9e602e534318e0e07cef31e00031d7fb64551ba73fa4e2a50ae7/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/9ae54601059f9e602e534318e0e07cef31e00031d7fb64551ba73fa4e2a50ae7/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/9ae54601059f9e602e534318e0e07cef31e00031d7fb64551ba73fa4e2a50ae7/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/9ae54601059f9e602e534318e0e07cef31e00031d7fb64551ba73fa4e2a50ae7/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/9ae54601059f9e602e534318e0e07cef31e00031d7fb64551ba73fa4e2a50ae7/expanded-verilator-common.svg)

![daily-overall-icarus14](charts/9ae54601059f9e602e534318e0e07cef31e00031d7fb64551ba73fa4e2a50ae7/daily-overall-icarus14.svg)

Runs, including failures:

- [actions-46337771617-1](runs/actions-46337771617-1.json): complete — `4f29ce63fc36`
- [actions-46210392133-1](runs/actions-46210392133-1.json): complete — `640ba3b3610e`
- [actions-46099311864-1](runs/actions-46099311864-1.json): complete — `e71da22b2f33`
- [actions-45745212803-1](runs/actions-45745212803-1.json): complete — `8a20a6d9337c`
### `cde4aa9dacf5983c`

1 runs; 2026-11-25T03:47:30.324610+00:00 → 2026-11-25T03:47:30.324610+00:00

Definition: `daily-v4-icarus14`; case count: **25**

![regression-common](charts/cde4aa9dacf5983c5faa63470f9c6e6e35886923c5a3d7dc7afaf30d14026c4a/regression-common.svg)

![regression-fourstate](charts/cde4aa9dacf5983c5faa63470f9c6e6e35886923c5a3d7dc7afaf30d14026c4a/regression-fourstate.svg)

![icarus-common](charts/cde4aa9dacf5983c5faa63470f9c6e6e35886923c5a3d7dc7afaf30d14026c4a/icarus-common.svg)

![icarus-fourstate](charts/cde4aa9dacf5983c5faa63470f9c6e6e35886923c5a3d7dc7afaf30d14026c4a/icarus-fourstate.svg)

![verilator-common](charts/cde4aa9dacf5983c5faa63470f9c6e6e35886923c5a3d7dc7afaf30d14026c4a/verilator-common.svg)

![expanded-regression-common](charts/cde4aa9dacf5983c5faa63470f9c6e6e35886923c5a3d7dc7afaf30d14026c4a/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/cde4aa9dacf5983c5faa63470f9c6e6e35886923c5a3d7dc7afaf30d14026c4a/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/cde4aa9dacf5983c5faa63470f9c6e6e35886923c5a3d7dc7afaf30d14026c4a/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/cde4aa9dacf5983c5faa63470f9c6e6e35886923c5a3d7dc7afaf30d14026c4a/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/cde4aa9dacf5983c5faa63470f9c6e6e35886923c5a3d7dc7afaf30d14026c4a/expanded-verilator-common.svg)

![daily-overall-icarus14](charts/cde4aa9dacf5983c5faa63470f9c6e6e35886923c5a3d7dc7afaf30d14026c4a/daily-overall-icarus14.svg)

Runs, including failures:

- [actions-45540765572-1](runs/actions-45540765572-1.json): incomplete — `a50ec73c37d8`
### `ce6cd82e24d95f55`

1 runs; 2026-11-23T04:17:20.572534+00:00 → 2026-11-23T04:17:20.572534+00:00

Definition: `weekly-v2-icarus14`; case count: **3**

![weekly-regression](charts/ce6cd82e24d95f5521139cc2aed3b8a63823b066fed6a07395e1841c0a6b39bb/weekly-regression.svg)

![weekly-icarus](charts/ce6cd82e24d95f5521139cc2aed3b8a63823b066fed6a07395e1841c0a6b39bb/weekly-icarus.svg)

![weekly-verilator](charts/ce6cd82e24d95f5521139cc2aed3b8a63823b066fed6a07395e1841c0a6b39bb/weekly-verilator.svg)

![weekly-icarus14-common](charts/ce6cd82e24d95f5521139cc2aed3b8a63823b066fed6a07395e1841c0a6b39bb/weekly-icarus14-common.svg)

Runs, including failures:

- [actions-45109202660-1](runs/actions-45109202660-1.json): complete — `378a66ab3240`
### `39bb1735b0601635`

1 runs; 2026-11-23T02:20:58.341830+00:00 → 2026-11-23T02:20:58.341830+00:00

Definition: `daily-v4-icarus14`; case count: **25**

![regression-common](charts/39bb1735b06016350a26d0b3d87df5bcc46e8a27b0feffdf90020bd5df8332b9/regression-common.svg)

![regression-fourstate](charts/39bb1735b06016350a26d0b3d87df5bcc46e8a27b0feffdf90020bd5df8332b9/regression-fourstate.svg)

![icarus-common](charts/39bb1735b06016350a26d0b3d87df5bcc46e8a27b0feffdf90020bd5df8332b9/icarus-common.svg)

![icarus-fourstate](charts/39bb1735b06016350a26d0b3d87df5bcc46e8a27b0feffdf90020bd5df8332b9/icarus-fourstate.svg)

![verilator-common](charts/39bb1735b06016350a26d0b3d87df5bcc46e8a27b0feffdf90020bd5df8332b9/verilator-common.svg)

![expanded-regression-common](charts/39bb1735b06016350a26d0b3d87df5bcc46e8a27b0feffdf90020bd5df8332b9/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/39bb1735b06016350a26d0b3d87df5bcc46e8a27b0feffdf90020bd5df8332b9/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/39bb1735b06016350a26d0b3d87df5bcc46e8a27b0feffdf90020bd5df8332b9/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/39bb1735b06016350a26d0b3d87df5bcc46e8a27b0feffdf90020bd5df8332b9/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/39bb1735b06016350a26d0b3d87df5bcc46e8a27b0feffdf90020bd5df8332b9/expanded-verilator-common.svg)

![daily-overall-icarus14](charts/39bb1735b06016350a26d0b3d87df5bcc46e8a27b0feffdf90020bd5df8332b9/daily-overall-icarus14.svg)

Runs, including failures:

- [actions-45091454959-1](runs/actions-45091454959-1.json): complete — `1d2cac97a4fe`
### `341b44a021dff5eb`

4 runs; 2026-11-21T02:30:14.755165+00:00 → 2026-11-27T03:02:31.626226+00:00

Definition: `daily-v4-icarus14`; case count: **25**

![regression-common](charts/341b44a021dff5ebab52b6f89885804c6faf5d3f127ba754ddff873cc82d21a1/regression-common.svg)

![regression-fourstate](charts/341b44a021dff5ebab52b6f89885804c6faf5d3f127ba754ddff873cc82d21a1/regression-fourstate.svg)

![icarus-common](charts/341b44a021dff5ebab52b6f89885804c6faf5d3f127ba754ddff873cc82d21a1/icarus-common.svg)

![icarus-fourstate](charts/341b44a021dff5ebab52b6f89885804c6faf5d3f127ba754ddff873cc82d21a1/icarus-fourstate.svg)

![verilator-common](charts/341b44a021dff5ebab52b6f89885804c6faf5d3f127ba754ddff873cc82d21a1/verilator-common.svg)

![expanded-regression-common](charts/341b44a021dff5ebab52b6f89885804c6faf5d3f127ba754ddff873cc82d21a1/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/341b44a021dff5ebab52b6f89885804c6faf5d3f127ba754ddff873cc82d21a1/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/341b44a021dff5ebab52b6f89885804c6faf5d3f127ba754ddff873cc82d21a1/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/341b44a021dff5ebab52b6f89885804c6faf5d3f127ba754ddff873cc82d21a1/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/341b44a021dff5ebab52b6f89885804c6faf5d3f127ba754ddff873cc82d21a1/expanded-verilator-common.svg)

![daily-overall-icarus14](charts/341b44a021dff5ebab52b6f89885804c6faf5d3f127ba754ddff873cc82d21a1/daily-overall-icarus14.svg)

Runs, including failures:

- [actions-45930807119-1](runs/actions-45930807119-1.json): complete — `b1ad0cb96a40`
- [actions-45328846151-1](runs/actions-45328846151-1.json): complete — `e93839fdcbea`
- [actions-44966152659-1](runs/actions-44966152659-1.json): complete — `ad004a67d861`
- [actions-44850710627-1](runs/actions-44850710627-1.json): complete — `256839f71089`
### `cc3a300591d180c9`

3 runs; 2026-11-18T13:42:55.941756+00:00 → 2026-11-20T01:57:13.586055+00:00

Definition: `daily-v4-icarus14`; case count: **25**

![regression-common](charts/cc3a300591d180c94564d1f6b7c978ab008d23e394b5745165aa4940904482bd/regression-common.svg)

![regression-fourstate](charts/cc3a300591d180c94564d1f6b7c978ab008d23e394b5745165aa4940904482bd/regression-fourstate.svg)

![icarus-common](charts/cc3a300591d180c94564d1f6b7c978ab008d23e394b5745165aa4940904482bd/icarus-common.svg)

![icarus-fourstate](charts/cc3a300591d180c94564d1f6b7c978ab008d23e394b5745165aa4940904482bd/icarus-fourstate.svg)

![verilator-common](charts/cc3a300591d180c94564d1f6b7c978ab008d23e394b5745165aa4940904482bd/verilator-common.svg)

![expanded-regression-common](charts/cc3a300591d180c94564d1f6b7c978ab008d23e394b5745165aa4940904482bd/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/cc3a300591d180c94564d1f6b7c978ab008d23e394b5745165aa4940904482bd/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/cc3a300591d180c94564d1f6b7c978ab008d23e394b5745165aa4940904482bd/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/cc3a300591d180c94564d1f6b7c978ab008d23e394b5745165aa4940904482bd/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/cc3a300591d180c94564d1f6b7c978ab008d23e394b5745165aa4940904482bd/expanded-verilator-common.svg)

![daily-overall-icarus14](charts/cc3a300591d180c94564d1f6b7c978ab008d23e394b5745165aa4940904482bd/daily-overall-icarus14.svg)

Runs, including failures:

- [actions-44656096600-1](runs/actions-44656096600-1.json): complete — `cb97fc93bf6b`
- [actions-44440143026-1](runs/actions-44440143026-1.json): incomplete — `a6222f0656d4`
- [actions-44311501813-1](runs/actions-44311501813-1.json): complete — `441dddbd0fcd`
### `25a1c78c12d65db9`

1 runs; 2026-11-18T02:38:15.609997+00:00 → 2026-11-18T02:38:15.609997+00:00

Definition: `daily-v3-expanded`; case count: **25**

![regression-common](charts/25a1c78c12d65db98513377f5b0378ea74a2d9c42643d7ac36a95e5fa701da53/regression-common.svg)

![regression-fourstate](charts/25a1c78c12d65db98513377f5b0378ea74a2d9c42643d7ac36a95e5fa701da53/regression-fourstate.svg)

![icarus-common](charts/25a1c78c12d65db98513377f5b0378ea74a2d9c42643d7ac36a95e5fa701da53/icarus-common.svg)

![icarus-fourstate](charts/25a1c78c12d65db98513377f5b0378ea74a2d9c42643d7ac36a95e5fa701da53/icarus-fourstate.svg)

![verilator-common](charts/25a1c78c12d65db98513377f5b0378ea74a2d9c42643d7ac36a95e5fa701da53/verilator-common.svg)

![expanded-regression-common](charts/25a1c78c12d65db98513377f5b0378ea74a2d9c42643d7ac36a95e5fa701da53/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/25a1c78c12d65db98513377f5b0378ea74a2d9c42643d7ac36a95e5fa701da53/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/25a1c78c12d65db98513377f5b0378ea74a2d9c42643d7ac36a95e5fa701da53/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/25a1c78c12d65db98513377f5b0378ea74a2d9c42643d7ac36a95e5fa701da53/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/25a1c78c12d65db98513377f5b0378ea74a2d9c42643d7ac36a95e5fa701da53/expanded-verilator-common.svg)

Runs, including failures:

- [actions-44223268236-1](runs/actions-44223268236-1.json): complete — `441dddbd0fcd`
### `079515db5b1afbed`

1 runs; 2026-11-17T22:58:29.331708+00:00 → 2026-11-17T22:58:29.331708+00:00

Definition: `weekly-v1-scale`; case count: **3**

![weekly-regression](charts/079515db5b1afbed9ad8eb3b50315933d96ba21786a315eb6d8889d659fc226d/weekly-regression.svg)

![weekly-icarus](charts/079515db5b1afbed9ad8eb3b50315933d96ba21786a315eb6d8889d659fc226d/weekly-icarus.svg)

![weekly-verilator](charts/079515db5b1afbed9ad8eb3b50315933d96ba21786a315eb6d8889d659fc226d/weekly-verilator.svg)

Runs, including failures:

- [actions-44186811554-1](runs/actions-44186811554-1.json): complete — `441dddbd0fcd`
### `ff82f2d3ef6ff628`

1 runs; 2026-11-17T21:58:35.859990+00:00 → 2026-11-17T21:58:35.859990+00:00

Definition: `daily-v3-expanded`; case count: **25**

![regression-common](charts/ff82f2d3ef6ff62846952684f63f6483b672a27cef53f4412edc1f790039a58c/regression-common.svg)

![regression-fourstate](charts/ff82f2d3ef6ff62846952684f63f6483b672a27cef53f4412edc1f790039a58c/regression-fourstate.svg)

![icarus-common](charts/ff82f2d3ef6ff62846952684f63f6483b672a27cef53f4412edc1f790039a58c/icarus-common.svg)

![icarus-fourstate](charts/ff82f2d3ef6ff62846952684f63f6483b672a27cef53f4412edc1f790039a58c/icarus-fourstate.svg)

![verilator-common](charts/ff82f2d3ef6ff62846952684f63f6483b672a27cef53f4412edc1f790039a58c/verilator-common.svg)

![expanded-regression-common](charts/ff82f2d3ef6ff62846952684f63f6483b672a27cef53f4412edc1f790039a58c/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/ff82f2d3ef6ff62846952684f63f6483b672a27cef53f4412edc1f790039a58c/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/ff82f2d3ef6ff62846952684f63f6483b672a27cef53f4412edc1f790039a58c/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/ff82f2d3ef6ff62846952684f63f6483b672a27cef53f4412edc1f790039a58c/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/ff82f2d3ef6ff62846952684f63f6483b672a27cef53f4412edc1f790039a58c/expanded-verilator-common.svg)

Runs, including failures:

- [actions-44183926839-1](runs/actions-44183926839-1.json): complete — `234f65f6b205`
### `962ea28f5124b999`

1 runs; 2026-11-17T15:00:17.437065+00:00 → 2026-11-17T15:00:17.437065+00:00

Definition: `daily-v2-thirteen`; case count: **13**

![regression-common](charts/962ea28f5124b99939a8ae6dec023cb53d2fa7f3769aecf4e0801a27d99c196d/regression-common.svg)

![regression-fourstate](charts/962ea28f5124b99939a8ae6dec023cb53d2fa7f3769aecf4e0801a27d99c196d/regression-fourstate.svg)

![icarus-common](charts/962ea28f5124b99939a8ae6dec023cb53d2fa7f3769aecf4e0801a27d99c196d/icarus-common.svg)

![icarus-fourstate](charts/962ea28f5124b99939a8ae6dec023cb53d2fa7f3769aecf4e0801a27d99c196d/icarus-fourstate.svg)

![verilator-common](charts/962ea28f5124b99939a8ae6dec023cb53d2fa7f3769aecf4e0801a27d99c196d/verilator-common.svg)

Runs, including failures:

- [actions-44103555558-1](runs/actions-44103555558-1.json): complete — `13d52dde3c49`
### `ff134f2dfe29a369`

1 runs; 2026-11-17T13:04:45.723115+00:00 → 2026-11-17T13:04:45.723115+00:00

Definition: `daily-v1`; case count: **5**

![regression-common](charts/ff134f2dfe29a369d8116a07680e0a4ea53e757ba74a0abb4811823a01606d89/regression-common.svg)

![regression-fourstate](charts/ff134f2dfe29a369d8116a07680e0a4ea53e757ba74a0abb4811823a01606d89/regression-fourstate.svg)

![icarus-common](charts/ff134f2dfe29a369d8116a07680e0a4ea53e757ba74a0abb4811823a01606d89/icarus-common.svg)

![icarus-fourstate](charts/ff134f2dfe29a369d8116a07680e0a4ea53e757ba74a0abb4811823a01606d89/icarus-fourstate.svg)

![verilator-common](charts/ff134f2dfe29a369d8116a07680e0a4ea53e757ba74a0abb4811823a01606d89/verilator-common.svg)

Runs, including failures:

- [actions-44085771320-1](runs/actions-44085771320-1.json): complete — `26f359bcd504`

<!-- holdout-start -->

## Latest holdout attempt (reported only)

Designs outside the daily and weekly sets, measured once a week. They are not used to decide kirimasim optimizations and never enter the daily overall value, headline.json or the overall graph. Only conditions a peer runs are in its comparison set; a declared exclusion is shown as missing.

[JSON](latest-holdout.json)

**Run:** `actions-47839819205-1` — complete
2026-12-07T15:01:46.980194+00:00 → 2026-12-07T15:09:59.074466+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](holdout/runs/actions-47839819205-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/47839819205/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Environment: github-hosted-ubuntu-24.04 / Intel(R) Xeon(R) 6975P-C / Linux-7.0.0-1018-aws-x86_64-with-glibc2.39

<details><summary>Measurement settings</summary>

```json
{
  "machine": {
    "os": "Linux-7.0.0-1018-aws-x86_64-with-glibc2.39",
    "cores": 4,
    "cpu": "Intel(R) Xeon(R) 6975P-C",
    "memory_gib": 15,
    "distribution": "Ubuntu 24.04.5 LTS",
    "architecture": "x86_64"
  },
  "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
  "profile": "holdout",
  "environment": "github-hosted-ubuntu-24.04",
  "image_os": "ubuntu24",
  "image_version": "20261129.29.1",
  "settings": {
    "runs": 5,
    "warmups": 1,
    "timeout_seconds": 600,
    "short_seconds": 0.05,
    "regression_warning_ratio": 1.15,
    "simulation_threads": 1,
    "waveforms": false,
    "assertions": false,
    "verilator_build_jobs": 1
  },
  "mode": "formal",
  "runs": 5,
  "tool_builds": {
    "latest": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    },
    "baseline": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    },
    "icarus": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    },
    "verilator": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    },
    "icarus_devel": {
      "compiler": "g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "c_compiler": "gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0",
      "flags": {
        "CC": "gcc",
        "CXX": "g++",
        "CFLAGS": "",
        "CXXFLAGS": "",
        "preset": "release",
        "cmake": "-O3 -DNDEBUG -ffp-contract=off, no fast-math",
        "make_jobs": 2
      }
    }
  },
  "verilator_options": "--binary --timing --threads 1 --build-jobs 1; default C++ optimization; assertions/tracing off",
  "icarus_options": "-g2012; vvp -n; single process",
  "kirimasim_options": "default four-state; interpreter; no waveform/assertion request"
}
```

</details>

- `latest`: `f679373a5c88ab5a475bc676d58b9f6dee20eff7` — kirimasim 0.6.1 (commit f679373a5c88), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261207-bbb60a4
- `icarus_devel`: `ec8436c17bf39436bbcf3fd271b0b05820ef2dc6` — Icarus Verilog version 14.0 (devel) (ec8436c)

Definition and measurement identity: `{'config_sha256': '3b1543f8256fb66a689c77e1e8350434b8ff9d645e4d507e1f433d8ade07d16f', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_holdout.py': '422e7ec147459f8dca2f42b91af07e6c2cf05435345a7eb11757a93305c500c2'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| class_pool (N=800000) | latest | measured | — | 0.0066508 | 2.9901 | 2.9834 | 0.0085752 | 38.48 | — |  |
| class_pool (N=800000) | baseline | measured | — | 0.0058049 | 3.5128 | 3.507 | 0.0028902 | 30.539 | 0.85071 |  |
| class_pool (N=800000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog 13.0 calls the base-class method instead of the virtual override for a base-class handle (8.20); 14.0 devel calls the override; declared before execution |
| class_pool (N=800000) | verilator | measured | 5.1485 | 0.0014206 | 0.086068 | 0.084648 | 0.00015141 | 52.879 | 35.245 |  |
| class_pool (N=800000) | icarus_devel | measured | 0.0042652 | 0.0029079 | 3.5831 | 3.5802 | 0.0022698 | 7.7734 | 0.8333 |  |
| dynarray_resize (N=120000) | latest | measured | — | 0.0065854 | 0.90662 | 0.90003 | 0.0012706 | 36.457 | — |  |
| dynarray_resize (N=120000) | baseline | measured | — | 0.0054146 | 1.3428 | 1.3374 | 0.0021055 | 28.453 | 0.67297 |  |
| dynarray_resize (N=120000) | icarus | measured | 0.0042396 | 0.0027506 | 3.1677 | 3.1649 | 0.012182 | 7.4219 | 0.28438 |  |
| dynarray_resize (N=120000) | verilator | measured | 5.1854 | 0.0013588 | 0.032739 | 0.03138 | 7.1563e-05 | 3.8477 | 28.682 | short incremental time; sensitive to timing noise |
| dynarray_resize (N=120000) | icarus_devel | measured | 0.0039896 | 0.0025649 | 2.4832 | 2.4806 | 0.0076549 | 7.7031 | 0.36283 |  |
| intf_modport (N=1000000) | latest | measured | — | 0.0070988 | 1.915 | 1.9079 | 0.0056324 | 34.457 | — |  |
| intf_modport (N=1000000) | baseline | measured | — | 0.0056436 | 3.5596 | 3.5539 | 0.0053763 | 28.418 | 0.53684 |  |
| intf_modport (N=1000000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog 13.0 does not parse modport port declarations; 14.0 devel does; declared before execution |
| intf_modport (N=1000000) | verilator | measured | 5.8287 | 0.0013901 | 0.4865 | 0.48511 | 0.0011138 | 3.8203 | 3.9329 |  |
| intf_modport (N=1000000) | icarus_devel | measured | 0.0040214 | 0.0028341 | 1.9458 | 1.9429 | 0.0043391 | 7.6523 | 0.98197 |  |
| real_filter (N=2000000) | latest | measured | — | 0.0066275 | 1.1723 | 1.1657 | 0.00065937 | 34.457 | — |  |
| real_filter (N=2000000) | baseline | measured | — | 0.0052748 | 1.9976 | 1.9923 | 0.0070236 | 28.543 | 0.58509 |  |
| real_filter (N=2000000) | icarus | measured | 0.0043325 | 0.0025695 | 4.7904 | 4.7878 | 0.0026016 | 7.4102 | 0.24347 |  |
| real_filter (N=2000000) | verilator | measured | 4.9538 | 0.0013048 | 0.019863 | 0.018558 | 7.7537e-05 | 3.8047 | 62.814 | short incremental time; sensitive to timing noise |
| real_filter (N=2000000) | icarus_devel | measured | 0.0039919 | 0.0023336 | 3.2851 | 3.2828 | 0.011964 | 7.6211 | 0.3551 |  |
| force_release (N=1500000) | latest | measured | — | 0.0061381 | 1.7527 | 1.7466 | 0.00039719 | 34.598 | — |  |
| force_release (N=1500000) | baseline | measured | — | 0.0050734 | 2.6265 | 2.6214 | 0.0013173 | 28.449 | 0.66627 |  |
| force_release (N=1500000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog evaluates the right-hand side of assign and force once (its &quot;sorry: procedural continuous assignments are not yet fully supported&quot;), while 10.6 reevaluates it when an operand changes; declared before execution |
| force_release (N=1500000) | verilator | measured | 5.8211 | 0.0013769 | 0.19663 | 0.19525 | 0.00040324 | 3.8242 | 8.9451 |  |
| force_release (N=1500000) | icarus_devel | unsupported | — | — | — | — | — | — | — | Icarus Verilog evaluates the right-hand side of assign and force once (its &quot;sorry: procedural continuous assignments are not yet fully supported&quot;), while 10.6 reevaluates it when an operand changes; declared before execution |
| delayed_nets (N=400000) | latest | measured | — | 0.0065625 | 1.427 | 1.4205 | 0.0095063 | 34.445 | — |  |
| delayed_nets (N=400000) | baseline | measured | — | 0.0055185 | 2.1494 | 2.1439 | 0.0041748 | 28.531 | 0.66256 |  |
| delayed_nets (N=400000) | icarus | measured | 0.0039883 | 0.0027499 | 2.1758 | 2.1731 | 0.0013672 | 7.4141 | 0.65368 |  |
| delayed_nets (N=400000) | verilator | measured | 5.8206 | 0.0013208 | 0.57081 | 0.56948 | 0.0015053 | 3.832 | 2.4943 |  |
| delayed_nets (N=400000) | icarus_devel | measured | 0.0040018 | 0.0023223 | 1.7456 | 1.7433 | 0.0065243 | 7.7422 | 0.81482 |  |
| specify_paths (N=400000) | latest | measured | — | 0.0058069 | 3.0832 | 3.0774 | 0.0084459 | 34.66 | — |  |
| specify_paths (N=400000) | baseline | measured | — | 0.0055984 | 3.2574 | 3.2518 | 0.014976 | 28.535 | 0.94637 |  |
| specify_paths (N=400000) | icarus | measured | 0.0041626 | 0.0028508 | 2.7388 | 2.7359 | 0.004227 | 7.4453 | 1.1248 |  |
| specify_paths (N=400000) | verilator | unsupported | — | — | — | — | — | — | — | Verilator does not apply module path delays (30.4); its output equals that of zero-delay paths; declared before execution |
| specify_paths (N=400000) | icarus_devel | measured | 0.0037459 | 0.0028166 | 2.2968 | 2.294 | 0.0058095 | 7.7578 | 1.3415 |  |
| file_output (N=1000000) | latest | measured | — | 0.0060857 | 2.1093 | 2.1032 | 0.0084518 | 36.59 | — |  |
| file_output (N=1000000) | baseline | measured | — | 0.0052417 | 2.5171 | 2.5119 | 0.0069224 | 28.453 | 0.83729 |  |
| file_output (N=1000000) | icarus | measured | 0.0040494 | 0.0027891 | 3.8756 | 3.8729 | 0.0088734 | 7.4258 | 0.54306 |  |
| file_output (N=1000000) | verilator | measured | 4.8709 | 0.0014159 | 0.58112 | 0.57971 | 0.0025369 | 3.9414 | 3.628 |  |
| file_output (N=1000000) | icarus_devel | measured | 0.0039274 | 0.002537 | 3.6015 | 3.5989 | 0.017901 | 7.6328 | 0.58439 |  |
| bus_fabric_vcd (N=100000) | latest | measured | — | 0.0065532 | 0.9219 | 0.91534 | 0.0025836 | 34.477 | — |  |
| bus_fabric_vcd (N=100000) | baseline | measured | — | 0.0062183 | 1.7816 | 1.7754 | 0.0029119 | 28.484 | 0.51556 |  |
| bus_fabric_vcd (N=100000) | icarus | measured | 0.0045292 | 0.0034164 | 1.6638 | 1.6604 | 0.0034069 | 7.6641 | 0.55129 |  |
| bus_fabric_vcd (N=100000) | verilator | measured | 6.9305 | 0.001451 | 0.13184 | 0.13039 | 0.00018817 | 4.0586 | 7.0202 |  |
| bus_fabric_vcd (N=100000) | icarus_devel | measured | 0.0044917 | 0.0034791 | 1.554 | 1.5505 | 0.0032097 | 7.9297 | 0.59036 |  |
| bus_fabric_fst (N=100000) | latest | measured | — | 0.0078314 | 1.199 | 1.1912 | 0.010279 | 124.66 | — |  |
| bus_fabric_fst (N=100000) | baseline | measured | — | 0.0064435 | 2.0658 | 2.0593 | 0.0083525 | 122.52 | 0.57842 |  |
| bus_fabric_fst (N=100000) | icarus | measured | 0.0059606 | 0.0037715 | 1.9566 | 1.9529 | 0.0093971 | 140.86 | 0.60995 |  |
| bus_fabric_fst (N=100000) | verilator | measured | 7.9136 | 0.001663 | 0.23528 | 0.23362 | 0.0010345 | 59.148 | 5.0987 |  |
| bus_fabric_fst (N=100000) | icarus_devel | measured | 0.0047102 | 0.0034292 | 1.8771 | 1.8737 | 0.0044191 | 141.05 | 0.63572 |  |

Fixed comparison sets (all members required):

- **holdout-icarus14**: 0.66454; 9/9; class_pool, dynarray_resize, intf_modport, real_filter, delayed_nets, specify_paths, file_output, bus_fabric_vcd, bus_fabric_fst
- **holdout-regression**: 0.67192; 10/10; class_pool, dynarray_resize, intf_modport, real_filter, force_release, delayed_nets, specify_paths, file_output, bus_fabric_vcd, bus_fabric_fst
- **holdout-verilator**: 9.6469; 9/9; class_pool, dynarray_resize, intf_modport, real_filter, force_release, delayed_nets, file_output, bus_fabric_vcd, bus_fabric_fst

Waveform file size at full N (median bytes; contents are not compared):

| Condition | Tool | Bytes |
|---|---|---:|
| bus_fabric_vcd (N=100000) | latest | 74,839,976 |
| bus_fabric_vcd (N=100000) | baseline | 74,839,978 |
| bus_fabric_vcd (N=100000) | icarus | 130,983,583 |
| bus_fabric_vcd (N=100000) | verilator | 62,699,582 |
| bus_fabric_vcd (N=100000) | icarus_devel | 130,983,583 |
| bus_fabric_fst (N=100000) | latest | 3,084,970 |
| bus_fabric_fst (N=100000) | baseline | 3,084,971 |
| bus_fabric_fst (N=100000) | icarus | 3,300,103 |
| bus_fabric_fst (N=100000) | verilator | 4,698,181 |
| bus_fabric_fst (N=100000) | icarus_devel | 3,300,103 |

Holdout runs, including failures:

- [actions-47839819205-1](holdout/runs/actions-47839819205-1.json): complete — `f679373a5c88`
- [actions-46440122698-1](holdout/runs/actions-46440122698-1.json): complete — `11a2d32deccb`
- [actions-45186535033-1](holdout/runs/actions-45186535033-1.json): complete — `3fcc3ee078b3`
- [actions-44895777688-1](holdout/runs/actions-44895777688-1.json): complete — `557aae7ef84f`

<!-- holdout-end -->
</details>
