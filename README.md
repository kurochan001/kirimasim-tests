# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-08 JST — 0.56257** (25/25; complete)

[Raw / 生データ](runs/actions-48004852407-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/48004852407/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-48004852407-1` — complete
2026-12-08T08:08:51.497170+00:00 → 2026-12-08T09:08:03.355016+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-48004852407-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/48004852407/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Environment: github-hosted-ubuntu-24.04 / INTEL(R) XEON(R) PLATINUM 8573C / Linux-7.0.0-1020-azure-x86_64-with-glibc2.39

<details><summary>Measurement settings</summary>

```json
{
  "machine": {
    "os": "Linux-7.0.0-1020-azure-x86_64-with-glibc2.39",
    "cores": 4,
    "cpu": "INTEL(R) XEON(R) PLATINUM 8573C",
    "memory_gib": 16,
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

- `latest`: `6351c8286d4c64128b1cce2d1d76bc3ef46e0daa` — kirimasim 0.6.1 (commit 6351c8286d4c), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261208-bbb60a4
- `icarus_devel`: `ec8436c17bf39436bbcf3fd271b0b05820ef2dc6` — Icarus Verilog version 14.0 (devel) (ec8436c)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0061216 | 2.72 | 2.7138 | 0.0028726 | 34.527 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0060986 | 5.9023 | 5.8962 | 0.0065709 | 28.48 | 0.46027 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0047712 | 0.0029435 | 6.2119 | 6.2089 | 0.020632 | 7.3281 | 0.43709 |  |
| casez_struct (N=5000000) | verilator | measured | 5.1594 | 0.0012802 | 0.032157 | 0.030877 | 0.00015774 | 3.8008 | 87.892 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0040349 | 0.0027365 | 5.8083 | 5.8055 | 0.0085538 | 7.5703 | 0.46746 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0062716 | 4.4496 | 4.4433 | 0.0019563 | 34.398 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0056936 | 15.605 | 15.599 | 0.047465 | 28.418 | 0.28484 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0054559 | 0.0028904 | 22.05 | 22.047 | 0.03378 | 7.4336 | 0.20154 |  |
| comb_chain (N=3000000) | verilator | measured | 5.9216 | 0.001341 | 0.42176 | 0.42041 | 0.0024252 | 3.8477 | 10.569 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.004133 | 0.002655 | 13.073 | 13.071 | 0.01889 | 7.6328 | 0.33994 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0063959 | 4.9854 | 4.979 | 0.0058711 | 36.578 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0059041 | 6.6208 | 6.6149 | 0.005274 | 28.316 | 0.75269 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0047541 | 0.0030043 | 11.933 | 11.93 | 0.012755 | 7.4023 | 0.41734 |  |
| dyn_queue (N=4000000) | verilator | measured | 5.2898 | 0.0013105 | 0.12499 | 0.12368 | 0.00026877 | 3.8477 | 40.256 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0040283 | 0.0028027 | 11.051 | 11.048 | 0.0072705 | 7.6797 | 0.45065 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0062726 | 6.5701 | 6.5638 | 0.012455 | 34.477 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0053962 | 8.114 | 8.1086 | 0.034302 | 28.328 | 0.80949 |  |
| fork_join (N=4000000) | icarus | measured | 0.0049692 | 0.0028106 | 10.071 | 10.068 | 0.01497 | 7.3867 | 0.65195 |  |
| fork_join (N=4000000) | verilator | measured | 6.1098 | 0.0013603 | 2.2268 | 2.2255 | 0.0053835 | 3.8516 | 2.9494 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0038961 | 0.0026611 | 7.5147 | 7.5121 | 0.0074853 | 7.5977 | 0.87377 |  |
| func_call (N=1500000) | latest | measured | — | 0.0054283 | 4.9996 | 4.9941 | 0.0078315 | 34.328 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0059173 | 7.8821 | 7.8762 | 0.027965 | 28.418 | 0.63408 |  |
| func_call (N=1500000) | icarus | measured | 0.0048945 | 0.0029496 | 17.069 | 17.066 | 0.014813 | 7.3516 | 0.29264 |  |
| func_call (N=1500000) | verilator | measured | 5.1114 | 0.0013409 | 0.0081809 | 0.00684 | 7.068e-05 | 0.70312 | 730.13 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0040667 | 0.0027041 | 11.82 | 11.818 | 0.034187 | 7.5625 | 0.4226 |  |
| gate_udp (N=400000) | latest | measured | — | 0.008811 | 5.2969 | 5.288 | 0.0057127 | 36.602 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0062372 | 8.8792 | 8.873 | 0.0076089 | 28.285 | 0.59597 |  |
| gate_udp (N=400000) | icarus | measured | 0.0064731 | 0.0039545 | 5.369 | 5.3651 | 0.0054406 | 7.4258 | 0.98564 |  |
| gate_udp (N=400000) | verilator | measured | 5.9888 | 0.0012991 | 0.077403 | 0.076104 | 0.00064138 | 3.8203 | 69.484 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0054092 | 0.0037342 | 4.9578 | 4.954 | 0.0084208 | 7.6953 | 1.0674 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0074583 | 3.8972 | 3.8898 | 0.026109 | 36.512 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0083673 | 8.4225 | 8.4142 | 0.020001 | 28.402 | 0.46229 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0051918 | 0.0034239 | 6.8667 | 6.8633 | 0.0083828 | 7.4375 | 0.56675 |  |
| mem_rw (N=4000000) | verilator | measured | 5.9442 | 0.0013 | 1.2571 | 1.2558 | 0.0017035 | 3.8555 | 3.0975 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0041575 | 0.0034436 | 4.8639 | 4.8605 | 0.0088814 | 7.6367 | 0.80029 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0054382 | 0.087341 | 0.081903 | 0.0030607 | 110.4 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0047808 | 0.17512 | 0.17034 | 0.0021152 | 124.5 | 0.48081 |  |
| nba_burst (N=500000) | icarus | measured | 0.0068201 | 0.0022192 | 0.19845 | 0.19623 | 0.0017599 | 33.898 | 0.41737 |  |
| nba_burst (N=500000) | verilator | measured | 5.8834 | 0.0010207 | 0.0012748 | 0.00025415 | 2.9194e-05 | 0.77734 | 322.26 | short incremental time; sensitive to timing noise |
| nba_burst (N=500000) | icarus_devel | measured | 0.0037604 | 0.0022476 | 0.19522 | 0.19297 | 0.00049117 | 34.078 | 0.42444 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0074749 | 13.287 | 13.279 | 0.014949 | 36.547 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0065534 | 39.392 | 39.386 | 0.20085 | 28.488 | 0.33716 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0046127 | 0.0032143 | 42.151 | 42.148 | 0.056605 | 7.4492 | 0.31506 |  |
| nba_shift (N=1000000) | verilator | measured | 6.0647 | 0.0013362 | 0.35874 | 0.35741 | 0.00031658 | 3.8008 | 37.155 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0044758 | 0.0032187 | 39.745 | 39.742 | 0.097364 | 7.668 | 0.33414 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.011241 | 6.2992 | 6.2879 | 0.022781 | 38.594 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0078172 | 11.736 | 11.728 | 0.033 | 30.367 | 0.53615 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0073148 | 0.0041886 | 9.5333 | 9.5291 | 0.0046193 | 7.8359 | 0.65987 |  |
| proc_wait (N=1000000) | verilator | measured | 8.0095 | 0.001404 | 3.4927 | 3.4913 | 0.0043971 | 3.9766 | 1.801 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0056099 | 0.0040464 | 8.3711 | 8.367 | 0.028894 | 8.1328 | 0.75151 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0059221 | 3.728 | 3.7221 | 0.0047305 | 36.59 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0058297 | 6.8339 | 6.8281 | 0.0065834 | 28.301 | 0.54511 |  |
| string_fmt (N=500000) | icarus | measured | 0.0057918 | 0.0028791 | 16.467 | 16.464 | 0.11287 | 7.3672 | 0.22607 |  |
| string_fmt (N=500000) | verilator | measured | 5.198 | 0.001336 | 0.23234 | 0.231 | 0.00049305 | 3.9609 | 16.113 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0038979 | 0.0028768 | 13.685 | 13.683 | 0.0084875 | 7.668 | 0.27203 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0067929 | 2.7293 | 2.7225 | 0.0064417 | 34.531 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0055733 | 7.7293 | 7.7237 | 0.0039705 | 28.324 | 0.35248 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0050959 | 0.0025883 | 16.086 | 16.083 | 0.014242 | 7.3281 | 0.16927 |  |
| wide_arith (N=1500000) | verilator | measured | 5.1873 | 0.0013082 | 0.13536 | 0.13405 | 3.7403e-05 | 3.8008 | 20.309 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0039584 | 0.0027305 | 3.0804 | 3.0776 | 0.0057099 | 7.5703 | 0.8846 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0054476 | 0.95868 | 0.95323 | 0.0021538 | 34.516 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0055352 | 2.0766 | 2.071 | 0.010689 | 28.543 | 0.46027 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0080839 | 0.0028731 | 3.5336 | 3.5308 | 0.024786 | 7.3516 | 0.26998 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.004292 | 0.0028396 | 2.4914 | 2.4885 | 0.0063223 | 7.625 | 0.38305 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0070951 | 0.44437 | 0.43728 | 0.0056935 | 34.574 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0059332 | 0.89676 | 0.89083 | 0.0030701 | 28.449 | 0.49086 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0063652 | 0.0026357 | 0.61193 | 0.60929 | 0.0010208 | 7.3945 | 0.71768 |  |
| fifo_stream (N=200000) | verilator | measured | 5.964 | 0.0010582 | 0.082647 | 0.081588 | 0.00025029 | 3.8203 | 5.3595 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0043812 | 0.002505 | 0.53818 | 0.53567 | 0.00037001 | 7.6484 | 0.81631 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0063313 | 0.42677 | 0.42044 | 0.0011685 | 34.523 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0059652 | 0.81269 | 0.80673 | 0.0021412 | 28.48 | 0.52117 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0047015 | 0.002839 | 0.40144 | 0.3986 | 0.00038629 | 7.4414 | 1.0548 |  |
| uart_loopback (N=20000) | verilator | measured | 5.915 | 0.00111 | 0.094472 | 0.093362 | 0.00025568 | 3.8477 | 4.5033 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0042859 | 0.0026113 | 0.3252 | 0.32259 | 0.00054828 | 7.6484 | 1.3033 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0085733 | 0.97773 | 0.96915 | 0.0058356 | 34.473 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0065961 | 2.457 | 2.4504 | 0.0091392 | 28.48 | 0.3955 |  |
| bus_fabric (N=150000) | icarus | measured | 0.010631 | 0.0032161 | 0.82552 | 0.82231 | 0.006261 | 7.4961 | 1.1786 |  |
| bus_fabric (N=150000) | verilator | measured | 5.9519 | 0.0011612 | 0.10612 | 0.10496 | 0.00046466 | 3.8516 | 9.2335 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0046064 | 0.0031051 | 0.71894 | 0.71583 | 0.0008748 | 7.6992 | 1.3539 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.01567 | 5.4209 | 5.4052 | 0.0048975 | 42.539 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.01157 | 13.082 | 13.071 | 0.0081287 | 36.359 | 0.41354 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.010054 | 0.010396 | 29.331 | 29.32 | 0.056287 | 8.2812 | 0.18435 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 5.9447 | 0.0013646 | 0.029917 | 0.028552 | 0.00011105 | 3.8164 | 189.31 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.0097511 | 0.0097569 | 9.3772 | 9.3675 | 0.0079057 | 8.5547 | 0.57702 |  |
| event_fanout (N=50000) | latest | measured | — | 0.021811 | 2.6421 | 2.6203 | 0.0037402 | 42.594 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.014491 | 3.2518 | 3.2373 | 0.0045975 | 42.484 | 0.8094 |  |
| event_fanout (N=50000) | icarus | measured | 0.012022 | 0.008155 | 3.7145 | 3.7063 | 0.0021191 | 9.1172 | 0.70699 |  |
| event_fanout (N=50000) | verilator | measured | 6.2956 | 0.0013345 | 0.068767 | 0.067432 | 5.1756e-05 | 3.8359 | 38.859 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.010622 | 0.0081373 | 3.3111 | 3.303 | 0.0024567 | 9.3477 | 0.79332 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0055607 | 4.9363 | 4.9308 | 0.02543 | 34.406 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0058903 | 11.204 | 11.198 | 0.0084369 | 28.492 | 0.44033 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0048235 | 0.0029218 | 25.722 | 25.719 | 0.0047381 | 7.3438 | 0.19172 |  |
| word_boundary (N=4000000) | verilator | measured | 5.1146 | 0.001304 | 0.040928 | 0.039624 | 6.3702e-05 | 3.8047 | 124.44 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0039567 | 0.0026416 | 9.5202 | 9.5176 | 0.0068519 | 7.5469 | 0.51807 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0064252 | 0.1443 | 0.13787 | 0.0022078 | 34.508 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0059405 | 1.2982 | 1.2922 | 0.0018561 | 28.438 | 0.10669 |  |
| wide_divide (N=80000) | icarus | measured | 0.0045696 | 0.0025264 | 1.142 | 1.1395 | 0.0029757 | 7.3398 | 0.12099 |  |
| wide_divide (N=80000) | verilator | measured | 5.163 | 0.0012364 | 0.010259 | 0.0090223 | 0.00018456 | 0.71094 | 15.281 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0040127 | 0.0023271 | 0.59953 | 0.5972 | 0.00029418 | 7.6133 | 0.23086 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0066949 | 1.8945 | 1.8878 | 0.0065174 | 34.43 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0060324 | 6.8457 | 6.8396 | 0.034198 | 28.363 | 0.276 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0050579 | 0.0028457 | 9.3328 | 9.3299 | 0.017831 | 7.332 | 0.20233 |  |
| packed_slice (N=1500000) | verilator | measured | 5.1807 | 0.0013334 | 0.088297 | 0.086964 | 6.8307e-05 | 3.8359 | 21.707 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0037974 | 0.0025979 | 3.764 | 3.7614 | 0.0084037 | 7.5156 | 0.50188 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.048298 | 2.7385 | 2.6902 | 0.022583 | 44.531 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.056046 | 6.139 | 6.083 | 0.0085113 | 42.48 | 0.44225 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0041181 | 0.029264 | 13.681 | 13.652 | 0.022904 | 7.8867 | 0.19705 |  |
| memory_scatter (N=5000000) | verilator | measured | 5.1029 | 0.0013547 | 0.013744 | 0.012389 | 2.6728e-05 | 3.957 | 217.14 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0039376 | 0.019167 | 8.0988 | 8.0797 | 0.008708 | 8.1328 | 0.33296 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0050667 | 0.13505 | 0.12999 | 0.0013048 | 34.34 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0056903 | 0.24957 | 0.24388 | 0.00082261 | 28.543 | 0.53298 |  |
| clock_domains (N=20000) | icarus | measured | 0.0049501 | 0.0025459 | 0.12454 | 0.12199 | 0.00021666 | 7.4141 | 1.0655 |  |
| clock_domains (N=20000) | verilator | measured | 6.0116 | 0.0010743 | 0.088454 | 0.08738 | 0.00034567 | 3.8516 | 1.4876 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0039664 | 0.0024225 | 0.11398 | 0.11156 | 0.00038646 | 7.6133 | 1.1651 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0062738 | 0.13013 | 0.12385 | 0.00096501 | 34.562 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.005364 | 0.18982 | 0.18446 | 0.00123 | 28.605 | 0.67145 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0050932 | 0.0023161 | 0.26659 | 0.26427 | 0.0001765 | 7.3125 | 0.46866 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.004093 | 0.0023204 | 0.2507 | 0.24838 | 0.00066389 | 7.5586 | 0.49865 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0057007 | 0.18363 | 0.17793 | 0.0016226 | 34.57 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0051672 | 0.39928 | 0.39411 | 0.0014396 | 28.492 | 0.45147 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0052401 | 0.0026881 | 0.55487 | 0.55218 | 0.0013779 | 7.3359 | 0.32223 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0040356 | 0.0027828 | 0.53487 | 0.53209 | 0.00070368 | 7.6523 | 0.3344 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.49807; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.46027; 1/1; fourstate_mix
- **icarus-common**: 0.39161; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.26998; 1/1; fourstate_mix
- **verilator-common**: 26.543; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.45055; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.51866; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.397; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.34418; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 24.157; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.56257; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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

2 runs; 2026-12-02T17:20:20.036833+00:00 → 2026-12-07T03:01:03.380331+00:00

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
