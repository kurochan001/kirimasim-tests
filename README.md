# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-24 JST — 0.62863** (25/25; complete)

[Raw / 生データ](runs/actions-51472264890-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/51472264890/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-51472264890-1` — complete
2026-12-24T01:24:30.518540+00:00 → 2026-12-24T02:39:52.623861+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-51472264890-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/51472264890/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `1a0fe8abd877b9b5a64ffc1f85d5c145187af25c` — kirimasim 0.7.2 (commit 1a0fe8abd877), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261223-bbb60a4
- `icarus_devel`: `eb2f75a2a2dc3ef110a323b0e32b08f162b05eae` — Icarus Verilog version 14.0 (devel) (eb2f75a)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0066477 | 3.5768 | 3.5701 | 0.0081966 | 35.383 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.006031 | 7.7159 | 7.7099 | 0.022387 | 28.344 | 0.46306 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0067108 | 0.0041416 | 8.425 | 8.4209 | 0.021391 | 7.2969 | 0.42396 |  |
| casez_struct (N=5000000) | verilator | measured | 7.3888 | 0.0018273 | 0.031525 | 0.029698 | 3.0809e-05 | 3.7891 | 120.22 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0060079 | 0.0041684 | 7.8513 | 7.8471 | 0.05604 | 7.5625 | 0.45496 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.006456 | 6.5904 | 6.584 | 0.13309 | 35.449 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0065633 | 22.171 | 22.164 | 0.12943 | 28.285 | 0.29705 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0073492 | 0.004076 | 26.459 | 26.455 | 0.20761 | 7.375 | 0.24888 |  |
| comb_chain (N=3000000) | verilator | measured | 8.856 | 0.0018351 | 0.45855 | 0.45672 | 0.00049881 | 3.6875 | 14.416 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0059882 | 0.0039495 | 17.432 | 17.428 | 0.054881 | 7.6758 | 0.37779 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0058285 | 6.9818 | 6.976 | 0.02827 | 37.426 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0056583 | 8.7079 | 8.7022 | 0.011306 | 28.207 | 0.80163 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.007557 | 0.0040445 | 13.906 | 13.902 | 0.022438 | 7.3438 | 0.50182 |  |
| dyn_queue (N=4000000) | verilator | measured | 7.5478 | 0.0018467 | 0.16537 | 0.16352 | 0.00013279 | 3.7227 | 42.66 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0056812 | 0.0041111 | 13.102 | 13.098 | 0.048027 | 7.832 | 0.53261 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0058592 | 10.015 | 10.009 | 0.054263 | 35.492 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0060919 | 11.548 | 11.542 | 0.057927 | 28.363 | 0.86721 |  |
| fork_join (N=4000000) | icarus | measured | 0.0072457 | 0.003734 | 12.71 | 12.707 | 0.074761 | 7.293 | 0.78773 |  |
| fork_join (N=4000000) | verilator | measured | 8.6666 | 0.0018872 | 2.48 | 2.4781 | 0.019885 | 3.6953 | 4.0392 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0057317 | 0.0038434 | 9.1934 | 9.1895 | 0.026829 | 7.625 | 1.0892 |  |
| func_call (N=1500000) | latest | measured | — | 0.0058464 | 7.0005 | 6.9947 | 0.088676 | 35.605 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0061428 | 11.081 | 11.075 | 0.022341 | 28.367 | 0.63158 |  |
| func_call (N=1500000) | icarus | measured | 0.0072803 | 0.0039789 | 20.928 | 20.924 | 0.029813 | 7.2891 | 0.33428 |  |
| func_call (N=1500000) | verilator | measured | 7.3874 | 0.0018264 | 0.011724 | 0.009898 | 8.6033e-05 | 3.7109 | 706.68 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0057396 | 0.0040506 | 15.405 | 15.401 | 0.024979 | 7.6211 | 0.45418 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0081021 | 6.4061 | 6.398 | 0.017092 | 37.473 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0064949 | 12.963 | 12.956 | 0.12052 | 28.395 | 0.49383 |  |
| gate_udp (N=400000) | icarus | measured | 0.0083954 | 0.0056252 | 6.3533 | 6.3477 | 0.0097514 | 7.457 | 1.0079 |  |
| gate_udp (N=400000) | verilator | measured | 8.688 | 0.0018302 | 0.090246 | 0.088416 | 0.00021617 | 3.6914 | 72.363 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.008073 | 0.0055334 | 6.1904 | 6.1849 | 0.039079 | 7.7578 | 1.0345 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0090159 | 5.7779 | 5.7689 | 0.042816 | 37.59 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.008503 | 11.68 | 11.672 | 0.17406 | 28.285 | 0.49426 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0066631 | 0.0044553 | 8.7101 | 8.7057 | 0.043377 | 7.3438 | 0.66266 |  |
| mem_rw (N=4000000) | verilator | measured | 8.7568 | 0.001826 | 1.3578 | 1.3559 | 0.0095265 | 3.6992 | 4.2545 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0061017 | 0.0044499 | 6.7169 | 6.7125 | 0.0071343 | 7.6836 | 0.85943 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0061045 | 0.11377 | 0.10766 | 0.0031868 | 111.44 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0056092 | 0.21963 | 0.21402 | 0.0018101 | 124.37 | 0.50304 |  |
| nba_burst (N=500000) | icarus | measured | 0.0083978 | 0.0033518 | 0.24304 | 0.23969 | 0.0053178 | 33.734 | 0.44917 |  |
| nba_burst (N=500000) | verilator | measured | 8.1101 | 0.0016971 | 0.002208 | 0.00051084 | 4.2298e-05 | 0.57422 | 210.75 | short incremental time; sensitive to timing noise |
| nba_burst (N=500000) | icarus_devel | measured | 0.0052278 | 0.0035354 | 0.23486 | 0.23132 | 0.0021768 | 34.125 | 0.46542 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0070823 | 19.434 | 19.427 | 0.076566 | 35.48 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0073953 | 54.664 | 54.656 | 0.24675 | 28.219 | 0.35543 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0066782 | 0.0043223 | 49.231 | 49.227 | 0.28394 | 7.4336 | 0.39464 |  |
| nba_shift (N=1000000) | verilator | measured | 8.149 | 0.0018687 | 0.42658 | 0.42471 | 0.002002 | 3.6992 | 45.741 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0060923 | 0.0043963 | 47.043 | 47.039 | 0.11125 | 7.7461 | 0.41299 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.0090719 | 9.4596 | 9.4506 | 0.096389 | 39.426 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0081949 | 19.664 | 19.656 | 0.049578 | 30.156 | 0.4808 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0080192 | 0.0055216 | 10.205 | 10.199 | 0.041509 | 7.7734 | 0.9266 |  |
| proc_wait (N=1000000) | verilator | measured | 11.065 | 0.0018722 | 4.1063 | 4.1044 | 0.012257 | 3.8516 | 2.3025 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0079005 | 0.0052982 | 9.2052 | 9.1999 | 0.021133 | 8.1055 | 1.0272 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0055771 | 5.0167 | 5.0111 | 0.0034765 | 37.48 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0062979 | 9.1608 | 9.1545 | 0.041541 | 28.176 | 0.54739 |  |
| string_fmt (N=500000) | icarus | measured | 0.0071326 | 0.0038859 | 20.246 | 20.242 | 0.08722 | 7.3086 | 0.24755 |  |
| string_fmt (N=500000) | verilator | measured | 7.4403 | 0.0017925 | 0.29022 | 0.28843 | 0.0034082 | 3.8047 | 17.374 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0055158 | 0.0041036 | 16.973 | 16.969 | 0.09351 | 7.6562 | 0.29531 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0062131 | 3.5179 | 3.5117 | 0.019811 | 35.402 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0062548 | 9.438 | 9.4318 | 0.042036 | 28.195 | 0.37232 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0076451 | 0.0037183 | 16.054 | 16.05 | 0.022425 | 7.2656 | 0.2188 |  |
| wide_arith (N=1500000) | verilator | measured | 7.1872 | 0.0017784 | 0.14493 | 0.14315 | 0.00045658 | 3.7109 | 24.531 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0053745 | 0.0034381 | 4.152 | 4.1486 | 0.013544 | 7.5898 | 0.84647 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0069718 | 1.3032 | 1.2962 | 0.0084601 | 35.508 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0062871 | 2.7323 | 2.7261 | 0.011572 | 28.426 | 0.47549 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0066173 | 0.0038475 | 4.2188 | 4.2149 | 0.011253 | 7.3164 | 0.30753 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0057252 | 0.0039378 | 3.0894 | 3.0854 | 0.020276 | 7.6602 | 0.42011 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0072396 | 0.66065 | 0.65341 | 0.0024777 | 35.613 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0068547 | 1.2401 | 1.2333 | 0.0073323 | 28.387 | 0.52982 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0073736 | 0.003917 | 0.76467 | 0.76076 | 0.006066 | 7.3477 | 0.8589 |  |
| fifo_stream (N=200000) | verilator | measured | 8.2134 | 0.0017963 | 0.096143 | 0.094346 | 9.6124e-05 | 3.7266 | 6.9257 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0060457 | 0.0036521 | 0.66971 | 0.66606 | 0.0042307 | 7.7109 | 0.98102 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0071366 | 0.66785 | 0.66071 | 0.0012807 | 35.559 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0066687 | 1.1527 | 1.146 | 0.004302 | 28.375 | 0.57652 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0062711 | 0.0039728 | 0.48944 | 0.48546 | 0.0016096 | 7.3438 | 1.361 |  |
| uart_loopback (N=20000) | verilator | measured | 8.1714 | 0.001803 | 0.111 | 0.10919 | 0.00088899 | 3.6875 | 6.0508 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0058137 | 0.0040818 | 0.4151 | 0.41101 | 0.0032546 | 7.7031 | 1.6075 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0072097 | 1.4481 | 1.4409 | 0.007603 | 35.488 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0073971 | 3.3989 | 3.3915 | 0.01821 | 28.395 | 0.42484 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0084403 | 0.0043998 | 1.05 | 1.0456 | 0.002479 | 7.4375 | 1.3781 |  |
| bus_fabric (N=150000) | verilator | measured | 8.3359 | 0.0017433 | 0.1254 | 0.12366 | 0.00081923 | 3.6914 | 11.652 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.006508 | 0.0040327 | 0.95502 | 0.95099 | 0.0034607 | 7.7617 | 1.5151 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.014929 | 8.2333 | 8.2184 | 0.048559 | 41.348 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.012241 | 20.634 | 20.622 | 0.25178 | 36.211 | 0.39852 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.018234 | 0.013656 | 31.263 | 31.249 | 0.024237 | 8.2773 | 0.26299 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 8.1415 | 0.0017412 | 0.06355 | 0.061809 | 0.0001059 | 3.6953 | 132.96 |  |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.013671 | 0.013103 | 11.266 | 11.253 | 0.0095163 | 8.5859 | 0.73035 |  |
| event_fanout (N=50000) | latest | measured | — | 0.017281 | 3.4691 | 3.4518 | 0.028178 | 43.363 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.016943 | 5.1545 | 5.1376 | 0.044299 | 42.363 | 0.67188 |  |
| event_fanout (N=50000) | icarus | measured | 0.014846 | 0.011185 | 4.3319 | 4.3207 | 0.0037357 | 9.0469 | 0.7989 |  |
| event_fanout (N=50000) | verilator | measured | 8.7527 | 0.0017788 | 0.094437 | 0.092658 | 0.00099233 | 3.7422 | 37.253 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.014819 | 0.010977 | 3.8862 | 3.8752 | 0.0062131 | 9.2734 | 0.89074 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0058754 | 6.5359 | 6.5301 | 0.092889 | 35.516 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0053096 | 13.764 | 13.759 | 0.038707 | 28.23 | 0.47461 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0060754 | 0.0037371 | 28.608 | 28.605 | 0.046176 | 7.2695 | 0.22829 |  |
| word_boundary (N=4000000) | verilator | measured | 6.7374 | 0.0017885 | 0.076541 | 0.074753 | 0.00027548 | 3.7109 | 87.356 |  |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0054927 | 0.0037753 | 12.126 | 12.122 | 0.037044 | 7.6367 | 0.53868 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0063782 | 0.1956 | 0.18922 | 0.0023006 | 35.32 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0059443 | 1.571 | 1.5651 | 0.0026042 | 28.379 | 0.1209 |  |
| wide_divide (N=80000) | icarus | measured | 0.0065916 | 0.0035023 | 1.2761 | 1.2726 | 0.0011672 | 7.2852 | 0.14868 |  |
| wide_divide (N=80000) | verilator | measured | 6.935 | 0.001711 | 0.012681 | 0.01097 | 0.00013552 | 3.7148 | 17.25 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0055926 | 0.0035717 | 0.85696 | 0.85339 | 0.0013729 | 7.5898 | 0.22173 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0058397 | 2.5886 | 2.5828 | 0.013152 | 35.484 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0061101 | 7.7394 | 7.7333 | 0.0055181 | 28.195 | 0.33399 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0066829 | 0.0038051 | 12.436 | 12.432 | 0.15278 | 7.2812 | 0.20776 |  |
| packed_slice (N=1500000) | verilator | measured | 6.8341 | 0.0017318 | 0.10504 | 0.10331 | 0.00062535 | 3.6758 | 25.001 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0052514 | 0.0037362 | 4.6859 | 4.6822 | 0.062819 | 7.5938 | 0.55163 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.055909 | 3.5161 | 3.4602 | 0.0031279 | 43.52 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.071924 | 8.0814 | 8.0095 | 0.021999 | 42.391 | 0.43201 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0055604 | 0.033837 | 15.89 | 15.857 | 0.018531 | 7.7578 | 0.21822 |  |
| memory_scatter (N=5000000) | verilator | measured | 6.8937 | 0.0018309 | 0.018408 | 0.016577 | 0.00017926 | 3.832 | 208.74 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.005468 | 0.02274 | 10.037 | 10.014 | 0.042968 | 8.1016 | 0.34553 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0057661 | 0.20266 | 0.1969 | 0.0040586 | 35.492 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0058555 | 0.36206 | 0.3562 | 0.0075317 | 28.355 | 0.55277 |  |
| clock_domains (N=20000) | icarus | measured | 0.0066206 | 0.0037196 | 0.15494 | 0.15122 | 0.000887 | 7.3516 | 1.302 |  |
| clock_domains (N=20000) | verilator | measured | 8.0103 | 0.0017045 | 0.10314 | 0.10143 | 0.00076236 | 3.7266 | 1.9411 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.005799 | 0.0036219 | 0.14913 | 0.14551 | 0.00085309 | 7.6523 | 1.3532 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0068404 | 0.17501 | 0.16817 | 0.0017657 | 35.426 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0055521 | 0.25617 | 0.25062 | 0.0075376 | 28.406 | 0.67102 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0066284 | 0.0037982 | 0.32578 | 0.32199 | 0.00075502 | 7.2852 | 0.52229 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0053138 | 0.0034331 | 0.30142 | 0.29799 | 0.0008326 | 7.6094 | 0.56435 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0069306 | 0.24858 | 0.24165 | 0.004307 | 35.41 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0067577 | 0.54869 | 0.54193 | 0.018498 | 28.316 | 0.44591 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0069524 | 0.0039723 | 0.62661 | 0.62264 | 0.0012668 | 7.332 | 0.38811 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0055735 | 0.0039272 | 0.60184 | 0.59791 | 0.0025457 | 7.6758 | 0.40416 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.50235; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.47549; 1/1; fourstate_mix
- **icarus-common**: 0.45694; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.30753; 1/1; fourstate_mix
- **verilator-common**: 30.366; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.46158; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.52205; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.46821; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.39651; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 26.624; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.62863; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
## Latest weekly attempt

[JSON](latest-weekly.json)

**Run:** `actions-50715961667-1` — complete
2026-12-21T03:44:21.061374+00:00 → 2026-12-21T04:24:58.240824+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-50715961667-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/50715961667/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `0d61791f963a77419074b41f954a74b8c8cb8840` — kirimasim 0.7.0 (commit 0d61791f963a), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261217-bbb60a4
- `icarus_devel`: `eb2f75a2a2dc3ef110a323b0e32b08f162b05eae` — Icarus Verilog version 14.0 (devel) (eb2f75a)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| large_hierarchy (N=20000) | latest | measured | — | 0.14171 | 18.679 | 18.538 | 0.64811 | 105.06 | — |  |
| large_hierarchy (N=20000) | baseline | measured | — | 0.13047 | 45.128 | 44.998 | 7.3894 | 108.32 | 0.41197 |  |
| large_hierarchy (N=20000) | icarus | measured | 0.14393 | 0.091341 | 79.925 | 79.833 | 3.0778 | 23.039 | 0.2322 |  |
| large_hierarchy (N=20000) | verilator | measured | 12.679 | 0.0020446 | 0.085471 | 0.083427 | 0.0034409 | 3.9219 | 222.2 |  |
| large_hierarchy (N=20000) | icarus_devel | measured | 0.16072 | 0.10078 | 14.229 | 14.128 | 0.82399 | 23.031 | 1.3121 |  |
| large_memory (N=500000) | latest | measured | — | 0.064869 | 14.123 | 14.058 | 0.32694 | 45.238 | — |  |
| large_memory (N=500000) | baseline | measured | — | 0.11618 | 32.476 | 32.36 | 0.8595 | 44.316 | 0.43444 |  |
| large_memory (N=500000) | icarus | measured | 0.0061868 | 0.17167 | 49.713 | 49.541 | 0.44824 | 11.375 | 0.28377 |  |
| large_memory (N=500000) | verilator | measured | 8.29 | 0.0026986 | 0.10872 | 0.10602 | 0.0015976 | 4.8516 | 132.6 |  |
| large_memory (N=500000) | icarus_devel | measured | 0.005253 | 0.13321 | 48.471 | 48.338 | 2.0006 | 11.688 | 0.29083 |  |
| stream_pipeline (N=250000) | latest | measured | — | 0.0078194 | 11.938 | 11.93 | 0.20235 | 37.219 | — |  |
| stream_pipeline (N=250000) | baseline | measured | — | 0.0078871 | 29.438 | 29.43 | 0.86915 | 28.328 | 0.40538 |  |
| stream_pipeline (N=250000) | icarus | measured | 0.0063506 | 0.0054275 | 72.691 | 72.685 | 5.1222 | 7.5859 | 0.16414 |  |
| stream_pipeline (N=250000) | verilator | measured | 6.9121 | 0.0016511 | 0.099946 | 0.098294 | 0.00045844 | 3.8281 | 121.37 |  |
| stream_pipeline (N=250000) | icarus_devel | measured | 0.0062435 | 0.0052983 | 47.682 | 47.677 | 0.27282 | 7.8359 | 0.25023 |  |

Fixed comparison sets (all members required):

- **weekly-regression**: 0.41708; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-icarus**: 0.22115; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-verilator**: 152.92; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-icarus14-common**: 0.45707; 3/3; large_hierarchy, large_memory, stream_pipeline

## Separate environment / definition series

### `57bedc1a80739d70`

1 runs; 2026-12-23T03:21:11.743853+00:00 → 2026-12-23T03:21:11.743853+00:00

Definition: `daily-v4-icarus14`; case count: **25**

![regression-common](charts/57bedc1a80739d70154fc357e2211d8f2b83507727695d2a2bd8cc0c423beae7/regression-common.svg)

![regression-fourstate](charts/57bedc1a80739d70154fc357e2211d8f2b83507727695d2a2bd8cc0c423beae7/regression-fourstate.svg)

![icarus-common](charts/57bedc1a80739d70154fc357e2211d8f2b83507727695d2a2bd8cc0c423beae7/icarus-common.svg)

![icarus-fourstate](charts/57bedc1a80739d70154fc357e2211d8f2b83507727695d2a2bd8cc0c423beae7/icarus-fourstate.svg)

![verilator-common](charts/57bedc1a80739d70154fc357e2211d8f2b83507727695d2a2bd8cc0c423beae7/verilator-common.svg)

![expanded-regression-common](charts/57bedc1a80739d70154fc357e2211d8f2b83507727695d2a2bd8cc0c423beae7/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/57bedc1a80739d70154fc357e2211d8f2b83507727695d2a2bd8cc0c423beae7/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/57bedc1a80739d70154fc357e2211d8f2b83507727695d2a2bd8cc0c423beae7/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/57bedc1a80739d70154fc357e2211d8f2b83507727695d2a2bd8cc0c423beae7/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/57bedc1a80739d70154fc357e2211d8f2b83507727695d2a2bd8cc0c423beae7/expanded-verilator-common.svg)

![daily-overall-icarus14](charts/57bedc1a80739d70154fc357e2211d8f2b83507727695d2a2bd8cc0c423beae7/daily-overall-icarus14.svg)

Runs, including failures:

- [actions-51208604372-1](runs/actions-51208604372-1.json): complete — `a1786103c6a7`
### `3c470aaad5f322db`

1 runs; 2026-12-21T01:13:33.265766+00:00 → 2026-12-21T01:13:33.265766+00:00

Definition: `daily-v4-icarus14`; case count: **25**

![regression-common](charts/3c470aaad5f322db1521c3266859aa1a0c8d1ffd646173022ca1ea30dc529dde/regression-common.svg)

![regression-fourstate](charts/3c470aaad5f322db1521c3266859aa1a0c8d1ffd646173022ca1ea30dc529dde/regression-fourstate.svg)

![icarus-common](charts/3c470aaad5f322db1521c3266859aa1a0c8d1ffd646173022ca1ea30dc529dde/icarus-common.svg)

![icarus-fourstate](charts/3c470aaad5f322db1521c3266859aa1a0c8d1ffd646173022ca1ea30dc529dde/icarus-fourstate.svg)

![verilator-common](charts/3c470aaad5f322db1521c3266859aa1a0c8d1ffd646173022ca1ea30dc529dde/verilator-common.svg)

![expanded-regression-common](charts/3c470aaad5f322db1521c3266859aa1a0c8d1ffd646173022ca1ea30dc529dde/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/3c470aaad5f322db1521c3266859aa1a0c8d1ffd646173022ca1ea30dc529dde/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/3c470aaad5f322db1521c3266859aa1a0c8d1ffd646173022ca1ea30dc529dde/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/3c470aaad5f322db1521c3266859aa1a0c8d1ffd646173022ca1ea30dc529dde/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/3c470aaad5f322db1521c3266859aa1a0c8d1ffd646173022ca1ea30dc529dde/expanded-verilator-common.svg)

![daily-overall-icarus14](charts/3c470aaad5f322db1521c3266859aa1a0c8d1ffd646173022ca1ea30dc529dde/daily-overall-icarus14.svg)

Runs, including failures:

- [actions-50695428181-1](runs/actions-50695428181-1.json): complete — `e8ee0347b4b3`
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

3 runs; 2026-12-10T10:13:22.904264+00:00 → 2026-12-17T02:24:27.932214+00:00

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

- [actions-49950403192-1](runs/actions-49950403192-1.json): incomplete — `00e538d1f030`
- [actions-49249392913-1](runs/actions-49249392913-1.json): incomplete — `5ddda73331a9`
- [actions-48508537668-1](runs/actions-48508537668-1.json): incomplete — `2fc029a533d9`
### `54b46ceab09c376c`

2 runs; 2026-12-07T05:31:53.148263+00:00 → 2026-12-21T03:44:21.061374+00:00

Definition: `weekly-v2-icarus14`; case count: **3**

![weekly-regression](charts/54b46ceab09c376c332b4a3ae1e26e25469c5b9894211987f3177641cb8065c8/weekly-regression.svg)

![weekly-icarus](charts/54b46ceab09c376c332b4a3ae1e26e25469c5b9894211987f3177641cb8065c8/weekly-icarus.svg)

![weekly-verilator](charts/54b46ceab09c376c332b4a3ae1e26e25469c5b9894211987f3177641cb8065c8/weekly-verilator.svg)

![weekly-icarus14-common](charts/54b46ceab09c376c332b4a3ae1e26e25469c5b9894211987f3177641cb8065c8/weekly-icarus14-common.svg)

Runs, including failures:

- [actions-50715961667-1](runs/actions-50715961667-1.json): complete — `0d61791f963a`
- [actions-47750726809-1](runs/actions-47750726809-1.json): complete — `fe2d808db8f6`
### `3d4202a18fc49303`

5 runs; 2026-12-06T02:58:55.157986+00:00 → 2026-12-24T01:24:30.518540+00:00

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

- [actions-51472264890-1](runs/actions-51472264890-1.json): complete — `1a0fe8abd877`
- [actions-50551174471-1](runs/actions-50551174471-1.json): complete — `18b858aad742`
- [actions-50184990713-1](runs/actions-50184990713-1.json): complete — `795504b5c558`
- [actions-49569609664-1](runs/actions-49569609664-1.json): complete — `1980a56b8da3`
- [actions-47594389838-1](runs/actions-47594389838-1.json): complete — `1a5838e35997`
### `8f4839db651e1977`

4 runs; 2026-12-04T00:09:42.214387+00:00 → 2026-12-19T00:41:20.772322+00:00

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

- [actions-50412417997-1](runs/actions-50412417997-1.json): infrastructure_failed — `0390527726db`
- [actions-48004852407-1](runs/actions-48004852407-1.json): complete — `6351c8286d4c`
- [actions-47467595691-1](runs/actions-47467595691-1.json): complete — `81e6e9f21cc4`
- [actions-47197219982-1](runs/actions-47197219982-1.json): complete — `d9d771544d55`
### `d0f825234d648217`

7 runs; 2026-12-02T17:20:20.036833+00:00 → 2026-12-22T03:00:38.102220+00:00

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

- [actions-50951236389-1](runs/actions-50951236389-1.json): complete — `482ff4cefcdf`
- [actions-49761119193-1](runs/actions-49761119193-1.json): complete — `dd31846ae547`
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

**Run:** `actions-50788279125-1` — complete
2026-12-21T11:48:46.049500+00:00 → 2026-12-21T11:58:03.987799+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](holdout/runs/actions-50788279125-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/50788279125/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `e6c7bac9cdbdba3ba821e79f9b19d71294213f09` — kirimasim 0.7.0 (commit e6c7bac9cdbd), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261217-bbb60a4
- `icarus_devel`: `eb2f75a2a2dc3ef110a323b0e32b08f162b05eae` — Icarus Verilog version 14.0 (devel) (eb2f75a)

Definition and measurement identity: `{'config_sha256': '3b1543f8256fb66a689c77e1e8350434b8ff9d645e4d507e1f433d8ade07d16f', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_holdout.py': '422e7ec147459f8dca2f42b91af07e6c2cf05435345a7eb11757a93305c500c2'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| class_pool (N=800000) | latest | measured | — | 0.0056459 | 3.6447 | 3.6391 | 0.0091932 | 37.469 | — |  |
| class_pool (N=800000) | baseline | measured | — | 0.0056686 | 4.1383 | 4.1326 | 0.0049432 | 30.281 | 0.88058 |  |
| class_pool (N=800000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog 13.0 calls the base-class method instead of the virtual override for a base-class handle (8.20); 14.0 devel calls the override; declared before execution |
| class_pool (N=800000) | verilator | measured | 5.5957 | 0.0016656 | 0.080998 | 0.079332 | 0.0013726 | 52.848 | 45.871 |  |
| class_pool (N=800000) | icarus_devel | measured | 0.0053672 | 0.0036795 | 3.9037 | 3.9 | 0.014709 | 7.8047 | 0.93309 |  |
| dynarray_resize (N=120000) | latest | measured | — | 0.0057144 | 1.0547 | 1.049 | 0.0061806 | 37.512 | — |  |
| dynarray_resize (N=120000) | baseline | measured | — | 0.0049448 | 1.5453 | 1.5404 | 0.0087891 | 28.328 | 0.68102 |  |
| dynarray_resize (N=120000) | icarus | measured | 0.0060812 | 0.0033271 | 3.3927 | 3.3894 | 0.01368 | 7.4219 | 0.3095 |  |
| dynarray_resize (N=120000) | verilator | measured | 5.5339 | 0.0016198 | 0.035135 | 0.033515 | 0.00012594 | 3.8516 | 31.3 | short incremental time; sensitive to timing noise |
| dynarray_resize (N=120000) | icarus_devel | measured | 0.0048866 | 0.0032004 | 2.7606 | 2.7574 | 0.0030991 | 7.8125 | 0.38043 |  |
| intf_modport (N=1000000) | latest | measured | — | 0.0053646 | 2.4036 | 2.3983 | 0.013153 | 35.445 | — |  |
| intf_modport (N=1000000) | baseline | measured | — | 0.0054698 | 4.0473 | 4.0418 | 0.033351 | 28.309 | 0.59336 |  |
| intf_modport (N=1000000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog 13.0 does not parse modport port declarations; 14.0 devel does; declared before execution |
| intf_modport (N=1000000) | verilator | measured | 6.3434 | 0.0016389 | 0.49845 | 0.49681 | 0.00049951 | 3.8438 | 4.8273 |  |
| intf_modport (N=1000000) | icarus_devel | measured | 0.038275 | 0.0034893 | 2.1634 | 2.1599 | 0.0071881 | 7.7539 | 1.1103 |  |
| real_filter (N=2000000) | latest | measured | — | 0.0057709 | 1.3996 | 1.3938 | 0.0064324 | 35.441 | — |  |
| real_filter (N=2000000) | baseline | measured | — | 0.0048973 | 2.3261 | 2.3212 | 0.034475 | 28.336 | 0.60045 |  |
| real_filter (N=2000000) | icarus | measured | 0.0055628 | 0.003019 | 5.0811 | 5.0781 | 0.03962 | 7.4102 | 0.27447 |  |
| real_filter (N=2000000) | verilator | measured | 5.2267 | 0.0016227 | 0.020468 | 0.018845 | 5.8429e-05 | 3.832 | 73.96 | short incremental time; sensitive to timing noise |
| real_filter (N=2000000) | icarus_devel | measured | 0.058996 | 0.0028636 | 3.6241 | 3.6212 | 0.017235 | 7.7266 | 0.38489 |  |
| force_release (N=1500000) | latest | measured | — | 0.0051536 | 1.8483 | 1.8431 | 0.012763 | 35.387 | — |  |
| force_release (N=1500000) | baseline | measured | — | 0.0054509 | 2.8784 | 2.8729 | 0.01992 | 28.422 | 0.64154 |  |
| force_release (N=1500000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog evaluates the right-hand side of assign and force once (its &quot;sorry: procedural continuous assignments are not yet fully supported&quot;), while 10.6 reevaluates it when an operand changes; declared before execution |
| force_release (N=1500000) | verilator | measured | 6.5675 | 0.0016423 | 0.18328 | 0.18164 | 0.00016414 | 3.8555 | 10.147 |  |
| force_release (N=1500000) | icarus_devel | unsupported | — | — | — | — | — | — | — | Icarus Verilog evaluates the right-hand side of assign and force once (its &quot;sorry: procedural continuous assignments are not yet fully supported&quot;), while 10.6 reevaluates it when an operand changes; declared before execution |
| delayed_nets (N=400000) | latest | measured | — | 0.0058914 | 1.7568 | 1.7509 | 0.0069564 | 35.504 | — |  |
| delayed_nets (N=400000) | baseline | measured | — | 0.0054509 | 2.6453 | 2.6398 | 0.0086853 | 28.395 | 0.66326 |  |
| delayed_nets (N=400000) | icarus | measured | 0.0058748 | 0.0034184 | 2.3045 | 2.3011 | 0.006844 | 7.4297 | 0.7609 |  |
| delayed_nets (N=400000) | verilator | measured | 6.4385 | 0.0016342 | 0.58356 | 0.58193 | 0.0019188 | 3.8242 | 3.0088 |  |
| delayed_nets (N=400000) | icarus_devel | measured | 0.0050791 | 0.0029854 | 1.8384 | 1.8354 | 0.006975 | 7.7578 | 0.95397 |  |
| specify_paths (N=400000) | latest | measured | — | 0.0052009 | 4.1045 | 4.0993 | 0.01255 | 35.637 | — |  |
| specify_paths (N=400000) | baseline | measured | — | 0.0048672 | 3.9816 | 3.9768 | 0.018158 | 28.324 | 1.0308 |  |
| specify_paths (N=400000) | icarus | measured | 0.0057518 | 0.0034835 | 2.9964 | 2.9929 | 0.019718 | 7.4414 | 1.3697 |  |
| specify_paths (N=400000) | verilator | unsupported | — | — | — | — | — | — | — | Verilator does not apply module path delays (30.4); its output equals that of zero-delay paths; declared before execution |
| specify_paths (N=400000) | icarus_devel | measured | 0.0049162 | 0.003659 | 2.4967 | 2.4931 | 0.019391 | 7.8359 | 1.6443 |  |
| file_output (N=1000000) | latest | measured | — | 0.0053539 | 2.0678 | 2.0624 | 0.011347 | 35.414 | — |  |
| file_output (N=1000000) | baseline | measured | — | 0.0052044 | 2.5909 | 2.5857 | 0.014151 | 28.32 | 0.79761 |  |
| file_output (N=1000000) | icarus | measured | 0.0055862 | 0.0035145 | 4.5164 | 4.5128 | 0.01806 | 7.3906 | 0.45701 |  |
| file_output (N=1000000) | verilator | measured | 5.4549 | 0.0017492 | 0.71114 | 0.70939 | 0.0065613 | 3.9375 | 2.9073 |  |
| file_output (N=1000000) | icarus_devel | measured | 0.0049433 | 0.003295 | 4.2325 | 4.2292 | 0.034435 | 7.7266 | 0.48766 |  |
| bus_fabric_vcd (N=100000) | latest | measured | — | 0.0058983 | 1.1543 | 1.1484 | 0.0069776 | 35.418 | — |  |
| bus_fabric_vcd (N=100000) | baseline | measured | — | 0.006159 | 1.9873 | 1.9811 | 0.010272 | 28.379 | 0.57965 |  |
| bus_fabric_vcd (N=100000) | icarus | measured | 0.006373 | 0.0041762 | 1.8714 | 1.8672 | 0.0016306 | 7.6953 | 0.61501 |  |
| bus_fabric_vcd (N=100000) | verilator | measured | 7.5934 | 0.0018054 | 0.13628 | 0.13447 | 0.00043896 | 4.0586 | 8.5397 |  |
| bus_fabric_vcd (N=100000) | icarus_devel | measured | 0.005732 | 0.0043115 | 1.7717 | 1.7673 | 0.010187 | 8.0273 | 0.64977 |  |
| bus_fabric_fst (N=100000) | latest | measured | — | 0.0069419 | 1.4121 | 1.4052 | 0.017833 | 125.28 | — |  |
| bus_fabric_fst (N=100000) | baseline | measured | — | 0.006426 | 2.2686 | 2.2622 | 0.004982 | 122.41 | 0.62116 |  |
| bus_fabric_fst (N=100000) | icarus | measured | 0.0057862 | 0.0047023 | 2.2907 | 2.286 | 0.0071066 | 140.87 | 0.61469 |  |
| bus_fabric_fst (N=100000) | verilator | measured | 8.8325 | 0.0020946 | 0.26765 | 0.26555 | 0.0011512 | 59.164 | 5.2916 |  |
| bus_fabric_fst (N=100000) | icarus_devel | measured | 0.0058482 | 0.0045566 | 2.2633 | 2.2587 | 0.0094857 | 141.23 | 0.62211 |  |

Fixed comparison sets (all members required):

- **holdout-icarus14**: 0.71181; 9/9; class_pool, dynarray_resize, intf_modport, real_filter, delayed_nets, specify_paths, file_output, bus_fabric_vcd, bus_fabric_fst
- **holdout-regression**: 0.69662; 10/10; class_pool, dynarray_resize, intf_modport, real_filter, force_release, delayed_nets, specify_paths, file_output, bus_fabric_vcd, bus_fabric_fst
- **holdout-verilator**: 10.834; 9/9; class_pool, dynarray_resize, intf_modport, real_filter, force_release, delayed_nets, file_output, bus_fabric_vcd, bus_fabric_fst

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

- [actions-50788279125-1](holdout/runs/actions-50788279125-1.json): complete — `e6c7bac9cdbd`
- [actions-49380213609-1](holdout/runs/actions-49380213609-1.json): complete — `ec9af1c7a46d`
- [actions-47839819205-1](holdout/runs/actions-47839819205-1.json): complete — `f679373a5c88`
- [actions-46440122698-1](holdout/runs/actions-46440122698-1.json): complete — `11a2d32deccb`
- [actions-45186535033-1](holdout/runs/actions-45186535033-1.json): complete — `3fcc3ee078b3`
- [actions-44895777688-1](holdout/runs/actions-44895777688-1.json): complete — `557aae7ef84f`

<!-- holdout-end -->
</details>
