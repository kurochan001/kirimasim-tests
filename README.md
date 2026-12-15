# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-16 JST — 0.62663** (25/25; complete)

[Raw / 生データ](runs/actions-49569609664-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/49569609664/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-49569609664-1` — complete
2026-12-15T15:53:35.201246+00:00 → 2026-12-15T17:08:56.005627+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-49569609664-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/49569609664/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Environment: github-hosted-ubuntu-24.04 / AMD EPYC 7763 64-Core Processor / Linux-7.0.0-1020-azure-x86_64-with-glibc2.39

<details><summary>Measurement settings</summary>

```json
{
  "machine": {
    "os": "Linux-7.0.0-1020-azure-x86_64-with-glibc2.39",
    "cores": 4,
    "cpu": "AMD EPYC 7763 64-Core Processor",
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

- `latest`: `1980a56b8da31b423e76e11a7e480293634582fe` — kirimasim 0.6.1 (commit 1980a56b8da3), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261214-bbb60a4
- `icarus_devel`: `57dd3ce710d005ed811e1351a6ae94957ff91bf9` — Icarus Verilog version 14.0 (devel) (57dd3ce)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0059368 | 3.5966 | 3.5906 | 0.01326 | 34.508 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0066251 | 7.6892 | 7.6825 | 0.034597 | 28.32 | 0.46737 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0070126 | 0.0038476 | 8.4063 | 8.4025 | 0.070105 | 7.3008 | 0.42733 |  |
| casez_struct (N=5000000) | verilator | measured | 6.717 | 0.0017764 | 0.031069 | 0.029292 | 3.1946e-05 | 3.7148 | 122.58 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0052814 | 0.0036551 | 7.6594 | 7.6558 | 0.016729 | 7.6211 | 0.46901 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.006304 | 6.4225 | 6.4162 | 0.038227 | 34.551 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0061947 | 21.933 | 21.927 | 0.098201 | 28.363 | 0.29262 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0072727 | 0.0039336 | 26.408 | 26.404 | 0.11233 | 7.3359 | 0.243 |  |
| comb_chain (N=3000000) | verilator | measured | 7.9925 | 0.0018075 | 0.4569 | 0.45509 | 0.00029889 | 3.6875 | 14.099 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0053325 | 0.0035653 | 16.73 | 16.727 | 0.089253 | 7.6562 | 0.38359 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0061351 | 6.8647 | 6.8586 | 0.0094138 | 36.555 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.005356 | 8.8162 | 8.8109 | 0.010511 | 28.328 | 0.77842 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0059018 | 0.0039001 | 13.85 | 13.846 | 0.017789 | 7.3047 | 0.49535 |  |
| dyn_queue (N=4000000) | verilator | measured | 6.8706 | 0.0018632 | 0.16505 | 0.16319 | 0.001011 | 3.7227 | 42.029 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0052674 | 0.0040112 | 13.367 | 13.363 | 0.011136 | 7.7891 | 0.51325 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0053542 | 9.7911 | 9.7857 | 0.037457 | 34.648 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.006259 | 11.603 | 11.597 | 0.084165 | 28.395 | 0.84382 |  |
| fork_join (N=4000000) | icarus | measured | 0.0067699 | 0.003767 | 12.655 | 12.651 | 0.0076791 | 7.293 | 0.77349 |  |
| fork_join (N=4000000) | verilator | measured | 8.2923 | 0.001798 | 2.6444 | 2.6426 | 0.052009 | 3.7227 | 3.703 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0052813 | 0.0033899 | 9.9542 | 9.9508 | 0.058574 | 7.6094 | 0.98341 |  |
| func_call (N=1500000) | latest | measured | — | 0.00613 | 6.9657 | 6.9596 | 0.054545 | 34.594 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0058942 | 11.112 | 11.106 | 0.037933 | 28.32 | 0.62667 |  |
| func_call (N=1500000) | icarus | measured | 0.0062553 | 0.0037889 | 21.038 | 21.035 | 0.12524 | 7.2891 | 0.33086 |  |
| func_call (N=1500000) | verilator | measured | 6.638 | 0.001726 | 0.011355 | 0.0096289 | 2.0391e-05 | 3.7031 | 722.78 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0052398 | 0.0034717 | 16.066 | 16.062 | 0.02158 | 7.6094 | 0.43329 |  |
| gate_udp (N=400000) | latest | measured | — | 0.006733 | 6.3468 | 6.3401 | 0.054813 | 36.59 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.007025 | 13.016 | 13.009 | 0.076223 | 28.285 | 0.48736 |  |
| gate_udp (N=400000) | icarus | measured | 0.0086913 | 0.0051965 | 6.3486 | 6.3434 | 0.059625 | 7.3906 | 0.99948 |  |
| gate_udp (N=400000) | verilator | measured | 7.7299 | 0.0017575 | 0.090299 | 0.088542 | 0.00017662 | 3.7305 | 71.605 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.007179 | 0.005016 | 6.245 | 6.24 | 0.089728 | 7.7773 | 1.016 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0082514 | 5.7296 | 5.7213 | 0.022678 | 36.516 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0072045 | 11.439 | 11.432 | 0.054382 | 28.312 | 0.50046 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0066194 | 0.0044504 | 8.7326 | 8.7282 | 0.022409 | 7.375 | 0.6555 |  |
| mem_rw (N=4000000) | verilator | measured | 7.8546 | 0.0017906 | 1.3511 | 1.3493 | 0.0030576 | 3.7305 | 4.2402 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0051689 | 0.0044213 | 6.5058 | 6.5014 | 0.022466 | 7.6602 | 0.88002 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0057058 | 0.11041 | 0.10471 | 0.0019988 | 110.54 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0059003 | 0.22398 | 0.21808 | 0.0039764 | 124.4 | 0.48012 |  |
| nba_burst (N=500000) | icarus | measured | 0.0076093 | 0.0034424 | 0.24303 | 0.23959 | 0.0026971 | 33.738 | 0.43703 |  |
| nba_burst (N=500000) | verilator | measured | 7.7881 | 0.0016946 | 0.0022752 | 0.00058061 | 5.2778e-05 | 0.57812 | 180.34 | short incremental time; sensitive to timing noise |
| nba_burst (N=500000) | icarus_devel | measured | 0.005106 | 0.0032904 | 0.23533 | 0.23204 | 0.00034905 | 34.086 | 0.45125 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.005996 | 19.67 | 19.664 | 0.1962 | 34.496 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0067872 | 54.799 | 54.792 | 0.063742 | 28.332 | 0.35889 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0067966 | 0.004275 | 49.661 | 49.656 | 0.092123 | 7.4023 | 0.396 |  |
| nba_shift (N=1000000) | verilator | measured | 8.1696 | 0.0017242 | 0.42466 | 0.42293 | 0.0040501 | 3.7266 | 46.495 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0058214 | 0.0041855 | 46.993 | 46.989 | 0.14309 | 7.7578 | 0.41849 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.0083812 | 9.251 | 9.2427 | 0.15599 | 38.441 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0078219 | 19.445 | 19.438 | 0.13426 | 30.141 | 0.47551 |  |
| proc_wait (N=1000000) | icarus | measured | 0.01035 | 0.0055345 | 10.307 | 10.301 | 0.032548 | 7.7422 | 0.89724 |  |
| proc_wait (N=1000000) | verilator | measured | 10.093 | 0.0017795 | 4.1517 | 4.1499 | 0.0078673 | 3.8281 | 2.2272 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0073203 | 0.005316 | 9.3187 | 9.3134 | 0.010117 | 8.1562 | 0.99241 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0060071 | 4.9432 | 4.9372 | 0.027987 | 36.492 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0063257 | 9.1138 | 9.1075 | 0.0073086 | 28.184 | 0.5421 |  |
| string_fmt (N=500000) | icarus | measured | 0.0065496 | 0.0038512 | 20.273 | 20.269 | 0.086366 | 7.3398 | 0.24358 |  |
| string_fmt (N=500000) | verilator | measured | 6.7708 | 0.0018252 | 0.28707 | 0.28525 | 0.0040314 | 3.8281 | 17.309 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0052484 | 0.0038804 | 16.789 | 16.785 | 0.081279 | 7.6641 | 0.29414 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0059205 | 3.4251 | 3.4192 | 0.0060142 | 34.43 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0056216 | 9.4681 | 9.4624 | 0.071558 | 28.27 | 0.36134 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0070676 | 0.0037842 | 16.027 | 16.023 | 0.025946 | 7.2656 | 0.21339 |  |
| wide_arith (N=1500000) | verilator | measured | 6.917 | 0.0017844 | 0.14472 | 0.14294 | 0.00014102 | 3.7109 | 23.921 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0051904 | 0.003566 | 4.1963 | 4.1928 | 0.02457 | 7.5391 | 0.81549 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.006186 | 1.2782 | 1.272 | 0.02001 | 34.617 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0064505 | 2.7546 | 2.7481 | 0.021486 | 28.473 | 0.46287 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0067608 | 0.0038093 | 4.1861 | 4.1823 | 0.0060746 | 7.3047 | 0.30414 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0053068 | 0.0037935 | 3.0232 | 3.0194 | 0.012761 | 7.5859 | 0.42129 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0059812 | 0.64078 | 0.6348 | 0.0037398 | 34.68 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0056142 | 1.2523 | 1.2467 | 0.022452 | 28.398 | 0.50917 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0072284 | 0.0038783 | 0.76248 | 0.7586 | 0.0034678 | 7.3477 | 0.8368 |  |
| fifo_stream (N=200000) | verilator | measured | 7.9186 | 0.0018043 | 0.097919 | 0.096115 | 0.0020279 | 3.7266 | 6.6046 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0057391 | 0.0036093 | 0.67128 | 0.66767 | 0.0009312 | 7.668 | 0.95078 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0062964 | 0.65125 | 0.64495 | 0.0048186 | 34.547 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0065474 | 1.153 | 1.1465 | 0.017196 | 28.371 | 0.56254 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0071397 | 0.0039976 | 0.48995 | 0.48595 | 0.0015118 | 7.375 | 1.3272 |  |
| uart_loopback (N=20000) | verilator | measured | 7.8253 | 0.0017244 | 0.11158 | 0.10986 | 0.00022088 | 3.7266 | 5.8707 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0055453 | 0.0037661 | 0.41612 | 0.41235 | 0.0011176 | 7.6992 | 1.5641 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0068446 | 1.4232 | 1.4164 | 0.0082646 | 34.68 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0071018 | 3.4835 | 3.4764 | 0.072437 | 28.379 | 0.40744 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0080215 | 0.0043548 | 1.0513 | 1.0469 | 0.0004737 | 7.4375 | 1.3529 |  |
| bus_fabric (N=150000) | verilator | measured | 7.9184 | 0.0017454 | 0.12468 | 0.12293 | 0.00076826 | 3.7266 | 11.522 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0062316 | 0.0041375 | 0.93687 | 0.93273 | 0.0023869 | 7.7578 | 1.5186 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.014058 | 8.082 | 8.0679 | 0.10877 | 40.68 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.012251 | 20.437 | 20.425 | 0.07934 | 36.305 | 0.39501 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.014068 | 0.013283 | 31.145 | 31.131 | 0.05379 | 8.2422 | 0.25916 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 7.824 | 0.0017411 | 0.063699 | 0.061957 | 0.00011219 | 3.6953 | 130.22 |  |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.013392 | 0.012799 | 11.165 | 11.153 | 0.027729 | 8.5078 | 0.72341 |  |
| event_fanout (N=50000) | latest | measured | — | 0.0168 | 3.9242 | 3.9074 | 0.0088802 | 40.367 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.015866 | 5.109 | 5.0931 | 0.0043833 | 42.395 | 0.7672 |  |
| event_fanout (N=50000) | icarus | measured | 0.014503 | 0.011092 | 4.338 | 4.327 | 0.010614 | 8.9961 | 0.90304 |  |
| event_fanout (N=50000) | verilator | measured | 8.4289 | 0.0017636 | 0.092573 | 0.090809 | 0.0015378 | 3.7109 | 43.029 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.014343 | 0.010594 | 3.8884 | 3.8778 | 0.0093008 | 9.3906 | 1.0076 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0051845 | 6.4555 | 6.4503 | 0.019344 | 34.477 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0051231 | 13.714 | 13.709 | 0.0051202 | 28.262 | 0.47051 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0064483 | 0.0038282 | 28.497 | 28.493 | 0.063263 | 7.2734 | 0.22638 |  |
| word_boundary (N=4000000) | verilator | measured | 6.6425 | 0.0018385 | 0.075971 | 0.074133 | 4.3159e-05 | 3.7109 | 87.01 |  |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0052073 | 0.0038189 | 11.885 | 11.882 | 0.02109 | 7.5898 | 0.54289 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0062309 | 0.18365 | 0.17742 | 0.001665 | 34.523 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0054041 | 1.5418 | 1.5364 | 0.0049277 | 28.34 | 0.11548 |  |
| wide_divide (N=80000) | icarus | measured | 0.006434 | 0.0034772 | 1.2723 | 1.2688 | 0.0026666 | 7.25 | 0.13983 |  |
| wide_divide (N=80000) | verilator | measured | 6.7637 | 0.0017079 | 0.012463 | 0.010756 | 8.0497e-05 | 3.707 | 16.495 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0050918 | 0.0032545 | 0.738 | 0.73474 | 0.0023746 | 7.5977 | 0.24147 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.006073 | 2.4596 | 2.4535 | 0.0030296 | 34.531 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0057257 | 7.7776 | 7.7719 | 0.039573 | 28.355 | 0.31569 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0070731 | 0.003745 | 10.714 | 10.71 | 0.26937 | 7.25 | 0.22909 |  |
| packed_slice (N=1500000) | verilator | measured | 6.792 | 0.0017486 | 0.10559 | 0.10385 | 0.0014153 | 3.7031 | 23.626 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.005235 | 0.0037157 | 4.5824 | 4.5787 | 0.013269 | 7.5664 | 0.53585 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.056448 | 3.4928 | 3.4363 | 0.0054283 | 42.59 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.077986 | 8.0715 | 7.9935 | 0.027065 | 42.387 | 0.42989 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.005462 | 0.033786 | 15.855 | 15.822 | 0.0082771 | 7.7852 | 0.21719 |  |
| memory_scatter (N=5000000) | verilator | measured | 6.6748 | 0.0018545 | 0.018398 | 0.016543 | 5.5494e-05 | 3.8086 | 207.71 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0051511 | 0.022437 | 9.7835 | 9.7611 | 0.043568 | 8.0781 | 0.35204 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0058511 | 0.19612 | 0.19027 | 0.0013736 | 34.359 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0058384 | 0.35796 | 0.35212 | 0.0041934 | 28.363 | 0.54034 |  |
| clock_domains (N=20000) | icarus | measured | 0.0066457 | 0.003726 | 0.15639 | 0.15266 | 0.00085276 | 7.3516 | 1.2463 |  |
| clock_domains (N=20000) | verilator | measured | 8.0152 | 0.001719 | 0.10292 | 0.10121 | 0.00032574 | 3.6953 | 1.88 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0050842 | 0.0036793 | 0.14569 | 0.14201 | 0.00060389 | 7.6289 | 1.3398 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0057074 | 0.17725 | 0.17154 | 0.0067263 | 34.465 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0061064 | 0.25328 | 0.24717 | 0.0053442 | 28.379 | 0.694 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0071552 | 0.0038578 | 0.32872 | 0.32486 | 0.0017653 | 7.2852 | 0.52804 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0056804 | 0.0035794 | 0.30205 | 0.29847 | 0.0020032 | 7.6016 | 0.57474 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0062483 | 0.24612 | 0.23987 | 0.0051644 | 34.547 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0061978 | 0.54221 | 0.53601 | 0.013811 | 28.285 | 0.44751 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0072008 | 0.0039811 | 0.62299 | 0.61901 | 0.00031784 | 7.3711 | 0.38751 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0055295 | 0.0038858 | 0.59883 | 0.59495 | 0.00013668 | 7.6328 | 0.40318 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.49575; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.46287; 1/1; fourstate_mix
- **icarus-common**: 0.45036; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.30414; 1/1; fourstate_mix
- **verilator-common**: 29.622; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.45575; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.52385; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.46489; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.39628; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 26.137; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.62663; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
## Latest weekly attempt

[JSON](latest-weekly.json)

**Run:** `actions-49270734670-1` — complete
2026-12-14T12:21:08.510409+00:00 → 2026-12-14T12:53:51.014223+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-49270734670-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/49270734670/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `9b78d145fefc04c349cb044c76d9fb3bf1a1e528` — kirimasim 0.6.1 (commit 9b78d145fefc), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261214-bbb60a4
- `icarus_devel`: `6cfd0f611d4e9fe33410484e80ccf9a2cf82b318` — Icarus Verilog version 14.0 (devel) (6cfd0f6)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| large_hierarchy (N=20000) | latest | measured | — | 0.099547 | 17.44 | 17.34 | 0.030617 | 108.27 | — |  |
| large_hierarchy (N=20000) | baseline | measured | — | 0.10121 | 31.407 | 31.306 | 0.033271 | 108.4 | 0.55389 |  |
| large_hierarchy (N=20000) | icarus | measured | 0.11994 | 0.067309 | 75.995 | 75.928 | 0.038892 | 23.035 | 0.22837 |  |
| large_hierarchy (N=20000) | verilator | measured | 9.5951 | 0.0013046 | 0.053963 | 0.052658 | 8.8527e-05 | 3.9258 | 329.29 |  |
| large_hierarchy (N=20000) | icarus_devel | measured | 0.12449 | 0.065601 | 10.577 | 10.511 | 0.060811 | 23.539 | 1.6497 |  |
| large_memory (N=500000) | latest | measured | — | 0.049813 | 12.232 | 12.182 | 0.0092755 | 46.355 | — |  |
| large_memory (N=500000) | baseline | measured | — | 0.095458 | 25.414 | 25.319 | 0.0050052 | 44.535 | 0.48117 |  |
| large_memory (N=500000) | icarus | measured | 0.0037704 | 0.15474 | 43.562 | 43.408 | 0.027652 | 11.336 | 0.28065 |  |
| large_memory (N=500000) | verilator | measured | 5.3879 | 0.0016422 | 0.079858 | 0.078215 | 0.00021831 | 4.8516 | 155.75 |  |
| large_memory (N=500000) | icarus_devel | measured | 0.0034963 | 0.109 | 35.512 | 35.403 | 0.024657 | 11.676 | 0.34411 |  |
| stream_pipeline (N=250000) | latest | measured | — | 0.0052612 | 9.0165 | 9.0113 | 0.021301 | 36.371 | — |  |
| stream_pipeline (N=250000) | baseline | measured | — | 0.0070185 | 24.802 | 24.795 | 0.27876 | 28.383 | 0.36343 |  |
| stream_pipeline (N=250000) | icarus | measured | 0.0042278 | 0.0037347 | 57.795 | 57.791 | 0.16166 | 7.582 | 0.15593 |  |
| stream_pipeline (N=250000) | verilator | measured | 5.4415 | 0.0011439 | 0.089747 | 0.088603 | 0.00017726 | 3.8633 | 101.7 |  |
| stream_pipeline (N=250000) | icarus_devel | measured | 0.0045979 | 0.0038673 | 43.167 | 43.163 | 0.011758 | 7.8945 | 0.20877 |  |

Fixed comparison sets (all members required):

- **weekly-regression**: 0.45925; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-icarus**: 0.2154; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-verilator**: 173.43; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-icarus14-common**: 0.4912; 3/3; large_hierarchy, large_memory, stream_pipeline

## Separate environment / definition series

### `a5ac9f27ac2e1d4a`

1 runs; 2026-12-14T12:21:08.510409+00:00 → 2026-12-14T12:21:08.510409+00:00

Definition: `weekly-v2-icarus14`; case count: **3**

![weekly-regression](charts/a5ac9f27ac2e1d4a0ad2a50f53437d928c68cbc213d14f760b99a3fdf3af4ad6/weekly-regression.svg)

![weekly-icarus](charts/a5ac9f27ac2e1d4a0ad2a50f53437d928c68cbc213d14f760b99a3fdf3af4ad6/weekly-icarus.svg)

![weekly-verilator](charts/a5ac9f27ac2e1d4a0ad2a50f53437d928c68cbc213d14f760b99a3fdf3af4ad6/weekly-verilator.svg)

![weekly-icarus14-common](charts/a5ac9f27ac2e1d4a0ad2a50f53437d928c68cbc213d14f760b99a3fdf3af4ad6/weekly-icarus14-common.svg)

Runs, including failures:

- [actions-49270734670-1](runs/actions-49270734670-1.json): complete — `9b78d145fefc`
### `c677f9f20e611e88`

1 runs; 2026-12-13T10:13:08.482676+00:00 → 2026-12-13T10:13:08.482676+00:00

Definition: `daily-v4-icarus14`; case count: **25**

![regression-common](charts/c677f9f20e611e88194d4d444013e7a6d9840b2d05dcd2dbd9a7464635261305/regression-common.svg)

![regression-fourstate](charts/c677f9f20e611e88194d4d444013e7a6d9840b2d05dcd2dbd9a7464635261305/regression-fourstate.svg)

![icarus-common](charts/c677f9f20e611e88194d4d444013e7a6d9840b2d05dcd2dbd9a7464635261305/icarus-common.svg)

![icarus-fourstate](charts/c677f9f20e611e88194d4d444013e7a6d9840b2d05dcd2dbd9a7464635261305/icarus-fourstate.svg)

![verilator-common](charts/c677f9f20e611e88194d4d444013e7a6d9840b2d05dcd2dbd9a7464635261305/verilator-common.svg)

![expanded-regression-common](charts/c677f9f20e611e88194d4d444013e7a6d9840b2d05dcd2dbd9a7464635261305/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/c677f9f20e611e88194d4d444013e7a6d9840b2d05dcd2dbd9a7464635261305/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/c677f9f20e611e88194d4d444013e7a6d9840b2d05dcd2dbd9a7464635261305/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/c677f9f20e611e88194d4d444013e7a6d9840b2d05dcd2dbd9a7464635261305/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/c677f9f20e611e88194d4d444013e7a6d9840b2d05dcd2dbd9a7464635261305/expanded-verilator-common.svg)

![daily-overall-icarus14](charts/c677f9f20e611e88194d4d444013e7a6d9840b2d05dcd2dbd9a7464635261305/daily-overall-icarus14.svg)

Runs, including failures:

- [actions-49087837401-1](runs/actions-49087837401-1.json): complete — `3bcf0fa07c58`
### `05227818244499f5`

2 runs; 2026-12-10T10:13:22.904264+00:00 → 2026-12-14T09:50:27.282367+00:00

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

- [actions-49249392913-1](runs/actions-49249392913-1.json): incomplete — `5ddda73331a9`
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

2 runs; 2026-12-06T02:58:55.157986+00:00 → 2026-12-15T15:53:35.201246+00:00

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

- [actions-49569609664-1](runs/actions-49569609664-1.json): complete — `1980a56b8da3`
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

5 runs; 2026-12-02T17:20:20.036833+00:00 → 2026-12-12T14:42:49.025921+00:00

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

- [actions-48963700038-1](runs/actions-48963700038-1.json): complete — `504c633b1ef9`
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

**Run:** `actions-49380213609-1` — complete
2026-12-14T21:11:14.817162+00:00 → 2026-12-14T21:23:24.422513+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](holdout/runs/actions-49380213609-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/49380213609/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Environment: github-hosted-ubuntu-24.04 / AMD EPYC 7763 64-Core Processor / Linux-7.0.0-1020-azure-x86_64-with-glibc2.39

<details><summary>Measurement settings</summary>

```json
{
  "machine": {
    "os": "Linux-7.0.0-1020-azure-x86_64-with-glibc2.39",
    "cores": 4,
    "cpu": "AMD EPYC 7763 64-Core Processor",
    "memory_gib": 16,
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

- `latest`: `ec9af1c7a46da63b1963a1e77bd26a1bdacb678b` — kirimasim 0.6.1 (commit ec9af1c7a46d), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261214-bbb60a4
- `icarus_devel`: `4cd599d2c9ea5f2115562431dbebbc8481ec0f71` — Icarus Verilog version 14.0 (devel) (4cd599d)

Definition and measurement identity: `{'config_sha256': '3b1543f8256fb66a689c77e1e8350434b8ff9d645e4d507e1f433d8ade07d16f', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_holdout.py': '422e7ec147459f8dca2f42b91af07e6c2cf05435345a7eb11757a93305c500c2'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| class_pool (N=800000) | latest | measured | — | 0.0064333 | 4.9282 | 4.9217 | 0.029427 | 36.418 | — |  |
| class_pool (N=800000) | baseline | measured | — | 0.0057481 | 5.7698 | 5.764 | 0.039196 | 30.383 | 0.85387 |  |
| class_pool (N=800000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog 13.0 calls the base-class method instead of the virtual override for a base-class handle (8.20); 14.0 devel calls the override; declared before execution |
| class_pool (N=800000) | verilator | measured | 7.2421 | 0.0018831 | 0.10007 | 0.098185 | 0.00073408 | 52.754 | 50.127 |  |
| class_pool (N=800000) | icarus_devel | measured | 0.0058977 | 0.0040775 | 5.1246 | 5.1205 | 0.035781 | 7.6523 | 0.96119 |  |
| dynarray_resize (N=120000) | latest | measured | — | 0.0070375 | 1.4128 | 1.4058 | 0.0042753 | 36.309 | — |  |
| dynarray_resize (N=120000) | baseline | measured | — | 0.0058659 | 2.1059 | 2.1001 | 0.017126 | 28.535 | 0.6694 |  |
| dynarray_resize (N=120000) | icarus | measured | 0.0069291 | 0.0039437 | 4.1901 | 4.1862 | 0.00093943 | 7.3633 | 0.33582 |  |
| dynarray_resize (N=120000) | verilator | measured | 7.2747 | 0.0017862 | 0.046338 | 0.044552 | 0.00016998 | 3.6992 | 31.554 | short incremental time; sensitive to timing noise |
| dynarray_resize (N=120000) | icarus_devel | measured | 0.0054074 | 0.0038658 | 3.4759 | 3.472 | 0.011641 | 7.707 | 0.40489 |  |
| intf_modport (N=1000000) | latest | measured | — | 0.0060689 | 3.1314 | 3.1253 | 0.017626 | 34.363 | — |  |
| intf_modport (N=1000000) | baseline | measured | — | 0.0064561 | 5.739 | 5.7325 | 0.061556 | 28.383 | 0.54519 |  |
| intf_modport (N=1000000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog 13.0 does not parse modport port declarations; 14.0 devel does; declared before execution |
| intf_modport (N=1000000) | verilator | measured | 8.4098 | 0.0018371 | 0.67112 | 0.66928 | 0.0045757 | 3.6953 | 4.6697 |  |
| intf_modport (N=1000000) | icarus_devel | measured | 0.0056937 | 0.0039479 | 2.8284 | 2.8245 | 0.019352 | 7.6367 | 1.1065 |  |
| real_filter (N=2000000) | latest | measured | — | 0.0066734 | 1.829 | 1.8223 | 0.0081773 | 34.285 | — |  |
| real_filter (N=2000000) | baseline | measured | — | 0.0067532 | 3.0107 | 3.004 | 0.0042017 | 28.48 | 0.60663 |  |
| real_filter (N=2000000) | icarus | measured | 0.0071009 | 0.0037282 | 6.0734 | 6.0696 | 0.027747 | 7.3477 | 0.30023 |  |
| real_filter (N=2000000) | verilator | measured | 6.9943 | 0.0018039 | 0.023873 | 0.02207 | 0.00014242 | 3.6758 | 82.571 | short incremental time; sensitive to timing noise |
| real_filter (N=2000000) | icarus_devel | measured | 0.0052907 | 0.0033614 | 4.3498 | 4.3464 | 0.10651 | 7.6523 | 0.41926 |  |
| force_release (N=1500000) | latest | measured | — | 0.0057979 | 2.357 | 2.3512 | 0.0094187 | 34.484 | — |  |
| force_release (N=1500000) | baseline | measured | — | 0.0053732 | 3.8746 | 3.8692 | 0.040533 | 28.531 | 0.60767 |  |
| force_release (N=1500000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog evaluates the right-hand side of assign and force once (its &quot;sorry: procedural continuous assignments are not yet fully supported&quot;), while 10.6 reevaluates it when an operand changes; declared before execution |
| force_release (N=1500000) | verilator | measured | 8.3398 | 0.0018195 | 0.24497 | 0.24315 | 0.0023701 | 3.7266 | 9.6695 |  |
| force_release (N=1500000) | icarus_devel | unsupported | — | — | — | — | — | — | — | Icarus Verilog evaluates the right-hand side of assign and force once (its &quot;sorry: procedural continuous assignments are not yet fully supported&quot;), while 10.6 reevaluates it when an operand changes; declared before execution |
| delayed_nets (N=400000) | latest | measured | — | 0.0063688 | 2.4156 | 2.4093 | 0.022896 | 34.316 | — |  |
| delayed_nets (N=400000) | baseline | measured | — | 0.0059915 | 3.6263 | 3.6204 | 0.026449 | 28.543 | 0.66548 |  |
| delayed_nets (N=400000) | icarus | measured | 0.0085803 | 0.0038036 | 3.0207 | 3.0169 | 0.013564 | 7.332 | 0.7986 |  |
| delayed_nets (N=400000) | verilator | measured | 8.409 | 0.0017908 | 0.79269 | 0.7909 | 0.0018073 | 3.6953 | 3.0463 |  |
| delayed_nets (N=400000) | icarus_devel | measured | 0.005684 | 0.0036741 | 2.5346 | 2.5309 | 0.0054302 | 7.7344 | 0.95195 |  |
| specify_paths (N=400000) | latest | measured | — | 0.0064287 | 5.4713 | 5.4649 | 0.070586 | 34.312 | — |  |
| specify_paths (N=400000) | baseline | measured | — | 0.0057019 | 5.5041 | 5.4984 | 0.074323 | 28.316 | 0.9939 |  |
| specify_paths (N=400000) | icarus | measured | 0.0070364 | 0.0040353 | 3.8745 | 3.8704 | 0.0091351 | 7.3477 | 1.412 |  |
| specify_paths (N=400000) | verilator | unsupported | — | — | — | — | — | — | — | Verilator does not apply module path delays (30.4); its output equals that of zero-delay paths; declared before execution |
| specify_paths (N=400000) | icarus_devel | measured | 0.0059178 | 0.0040295 | 3.4678 | 3.4638 | 0.0062089 | 7.7539 | 1.5777 |  |
| file_output (N=1000000) | latest | measured | — | 0.0066081 | 2.7271 | 2.7205 | 0.023841 | 34.445 | — |  |
| file_output (N=1000000) | baseline | measured | — | 0.0055612 | 3.3494 | 3.3438 | 0.010023 | 28.477 | 0.81358 |  |
| file_output (N=1000000) | icarus | measured | 0.0080384 | 0.0040683 | 5.7308 | 5.7267 | 0.02499 | 7.3555 | 0.47505 |  |
| file_output (N=1000000) | verilator | measured | 7.0777 | 0.0019614 | 0.9689 | 0.96693 | 0.0024258 | 3.8438 | 2.8135 |  |
| file_output (N=1000000) | icarus_devel | measured | 0.0056253 | 0.003808 | 5.3408 | 5.337 | 0.044915 | 7.6406 | 0.50973 |  |
| bus_fabric_vcd (N=100000) | latest | measured | — | 0.0069944 | 1.4271 | 1.4201 | 0.003963 | 34.434 | — |  |
| bus_fabric_vcd (N=100000) | baseline | measured | — | 0.0074008 | 2.8665 | 2.8591 | 0.063936 | 28.543 | 0.4967 |  |
| bus_fabric_vcd (N=100000) | icarus | measured | 0.0071937 | 0.0049023 | 2.368 | 2.3631 | 0.0049635 | 7.6328 | 0.60095 |  |
| bus_fabric_vcd (N=100000) | verilator | measured | 10.198 | 0.0020989 | 0.19749 | 0.19539 | 0.0029031 | 3.9336 | 7.268 |  |
| bus_fabric_vcd (N=100000) | icarus_devel | measured | 0.0066285 | 0.0050604 | 2.384 | 2.379 | 0.0069126 | 7.9414 | 0.59694 |  |
| bus_fabric_fst (N=100000) | latest | measured | — | 0.0078421 | 1.6957 | 1.6879 | 0.0070444 | 124.5 | — |  |
| bus_fabric_fst (N=100000) | baseline | measured | — | 0.0077923 | 3.1231 | 3.1153 | 0.039414 | 122.5 | 0.54179 |  |
| bus_fabric_fst (N=100000) | icarus | measured | 0.0071301 | 0.0054662 | 2.7732 | 2.7678 | 0.015241 | 140.8 | 0.60982 |  |
| bus_fabric_fst (N=100000) | verilator | measured | 11.574 | 0.0023269 | 0.37593 | 0.3736 | 0.0033564 | 58.918 | 4.5178 |  |
| bus_fabric_fst (N=100000) | icarus_devel | measured | 0.0065807 | 0.0052949 | 2.7093 | 2.704 | 0.0085131 | 141.19 | 0.6242 |  |

Fixed comparison sets (all members required):

- **holdout-icarus14**: 0.71923; 9/9; class_pool, dynarray_resize, intf_modport, real_filter, delayed_nets, specify_paths, file_output, bus_fabric_vcd, bus_fabric_fst
- **holdout-regression**: 0.6639; 10/10; class_pool, dynarray_resize, intf_modport, real_filter, force_release, delayed_nets, specify_paths, file_output, bus_fabric_vcd, bus_fabric_fst
- **holdout-verilator**: 10.579; 9/9; class_pool, dynarray_resize, intf_modport, real_filter, force_release, delayed_nets, file_output, bus_fabric_vcd, bus_fabric_fst

Waveform file size at full N (median bytes; contents are not compared):

| Condition | Tool | Bytes |
|---|---|---:|
| bus_fabric_vcd (N=100000) | latest | 74,839,976 |
| bus_fabric_vcd (N=100000) | baseline | 74,839,978 |
| bus_fabric_vcd (N=100000) | icarus | 130,983,583 |
| bus_fabric_vcd (N=100000) | verilator | 62,699,582 |
| bus_fabric_vcd (N=100000) | icarus_devel | 130,983,583 |
| bus_fabric_fst (N=100000) | latest | 3,084,970 |
| bus_fabric_fst (N=100000) | baseline | 3,084,970 |
| bus_fabric_fst (N=100000) | icarus | 3,300,103 |
| bus_fabric_fst (N=100000) | verilator | 4,698,181 |
| bus_fabric_fst (N=100000) | icarus_devel | 3,300,103 |

Holdout runs, including failures:

- [actions-49380213609-1](holdout/runs/actions-49380213609-1.json): complete — `ec9af1c7a46d`
- [actions-47839819205-1](holdout/runs/actions-47839819205-1.json): complete — `f679373a5c88`
- [actions-46440122698-1](holdout/runs/actions-46440122698-1.json): complete — `11a2d32deccb`
- [actions-45186535033-1](holdout/runs/actions-45186535033-1.json): complete — `3fcc3ee078b3`
- [actions-44895777688-1](holdout/runs/actions-44895777688-1.json): complete — `557aae7ef84f`

<!-- holdout-end -->
</details>
