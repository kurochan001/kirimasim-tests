# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-28 JST — 0.75796** (25/25; complete)

[Raw / 生データ](runs/actions-52191080777-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/52191080777/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-52191080777-1` — complete
2026-12-28T00:57:48.121593+00:00 → 2026-12-28T02:09:44.059232+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-52191080777-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/52191080777/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `fee7aa44685ed0f1d00f0719bf787c08b0ef7636` — kirimasim 0.7.5 (commit fee7aa44685e), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261223-bbb60a4
- `icarus_devel`: `3fe0dedf74decbe774a8da034e346cc4cb11b923` — Icarus Verilog version 14.0 (devel) (3fe0ded)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0063387 | 3.5034 | 3.497 | 0.01488 | 37.711 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0056916 | 7.7279 | 7.7222 | 0.024434 | 28.383 | 0.45285 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0068431 | 0.0038948 | 8.3647 | 8.3608 | 0.08565 | 7.3555 | 0.41826 |  |
| casez_struct (N=5000000) | verilator | measured | 6.9021 | 0.0017644 | 0.031353 | 0.029589 | 2.5195e-05 | 3.7109 | 118.19 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0057064 | 0.0038937 | 5.3708 | 5.3669 | 0.045599 | 7.6719 | 0.65159 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0060982 | 6.9036 | 6.8975 | 0.0090911 | 37.621 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0065994 | 21.918 | 21.912 | 0.11063 | 28.363 | 0.31479 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0065923 | 0.0039519 | 26.436 | 26.432 | 0.10936 | 7.3672 | 0.26095 |  |
| comb_chain (N=3000000) | verilator | measured | 7.9521 | 0.0018049 | 0.45961 | 0.45781 | 0.0026741 | 3.6914 | 15.066 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0052714 | 0.0036865 | 12.45 | 12.446 | 0.025295 | 7.7305 | 0.55419 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0066642 | 6.9833 | 6.9766 | 0.045 | 39.68 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0058419 | 8.7334 | 8.7275 | 0.023011 | 28.195 | 0.79938 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.005803 | 0.0039146 | 13.912 | 13.908 | 0.026716 | 7.3008 | 0.50162 |  |
| dyn_queue (N=4000000) | verilator | measured | 6.859 | 0.0017809 | 0.16551 | 0.16373 | 0.00046949 | 3.6914 | 42.611 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0052379 | 0.0037816 | 12.249 | 12.245 | 0.087013 | 7.8906 | 0.56976 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0054909 | 10.478 | 10.472 | 0.019297 | 37.789 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0050524 | 11.614 | 11.609 | 0.06517 | 28.383 | 0.90208 |  |
| fork_join (N=4000000) | icarus | measured | 0.0069598 | 0.0037112 | 12.795 | 12.791 | 0.010048 | 7.332 | 0.81872 |  |
| fork_join (N=4000000) | verilator | measured | 8.0283 | 0.0018308 | 2.5471 | 2.5453 | 0.043623 | 3.7266 | 4.1143 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0050679 | 0.0034475 | 7.9947 | 7.9912 | 0.031572 | 7.75 | 1.3105 |  |
| func_call (N=1500000) | latest | measured | — | 0.005989 | 4.4235 | 4.4175 | 0.014226 | 37.465 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0061874 | 11.039 | 11.032 | 0.019124 | 28.195 | 0.40041 |  |
| func_call (N=1500000) | icarus | measured | 0.0065015 | 0.0038787 | 20.967 | 20.963 | 0.084514 | 7.2656 | 0.21073 |  |
| func_call (N=1500000) | verilator | measured | 6.9834 | 0.0017647 | 0.011483 | 0.0097187 | 5.4196e-05 | 3.6602 | 454.54 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0053591 | 0.0036623 | 11.715 | 11.711 | 0.017133 | 7.7227 | 0.3772 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0074928 | 6.532 | 6.5246 | 0.020625 | 39.703 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0066847 | 12.635 | 12.629 | 0.28913 | 28.41 | 0.51665 |  |
| gate_udp (N=400000) | icarus | measured | 0.0083163 | 0.0054688 | 6.3196 | 6.3141 | 0.0081157 | 7.4609 | 1.0333 |  |
| gate_udp (N=400000) | verilator | measured | 8.157 | 0.0017989 | 0.090312 | 0.088513 | 0.00020591 | 3.6953 | 73.713 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0073635 | 0.0049168 | 6.1969 | 6.192 | 0.0083438 | 7.8242 | 1.0537 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0085803 | 5.6945 | 5.6859 | 0.015975 | 39.809 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0076935 | 11.563 | 11.555 | 0.054861 | 28.379 | 0.49206 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0062526 | 0.0044927 | 8.6723 | 8.6678 | 0.052971 | 7.3477 | 0.65598 |  |
| mem_rw (N=4000000) | verilator | measured | 7.8971 | 0.0017617 | 1.3541 | 1.3523 | 0.0028722 | 3.6953 | 4.2046 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0053824 | 0.0042958 | 3.9878 | 3.9836 | 0.0091153 | 7.75 | 1.4273 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0057824 | 0.10848 | 0.10269 | 0.0016653 | 113.68 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0050497 | 0.22121 | 0.21616 | 0.00067996 | 124.33 | 0.47509 |  |
| nba_burst (N=500000) | icarus | measured | 0.0063727 | 0.0033673 | 0.24288 | 0.23951 | 0.0011006 | 33.742 | 0.42876 |  |
| nba_burst (N=500000) | verilator | measured | 7.9247 | 0.0017369 | 0.0021918 | 0.00045482 | 3.774e-05 | 0.55469 | 225.79 | short incremental time; sensitive to timing noise |
| nba_burst (N=500000) | icarus_devel | measured | 0.0049535 | 0.0033866 | 0.17042 | 0.16703 | 0.00032946 | 34.098 | 0.61482 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0066954 | 20.183 | 20.176 | 0.14436 | 37.566 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0065473 | 54.699 | 54.692 | 0.2086 | 28.383 | 0.36891 |  |
| nba_shift (N=1000000) | icarus | measured | 0.007742 | 0.0042489 | 49.378 | 49.373 | 0.3294 | 7.3984 | 0.40865 |  |
| nba_shift (N=1000000) | verilator | measured | 8.179 | 0.001804 | 0.41888 | 0.41708 | 0.0018984 | 3.7305 | 48.375 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0061482 | 0.0043467 | 36.503 | 36.499 | 0.055201 | 7.7969 | 0.5528 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.010128 | 9.5511 | 9.5409 | 0.08842 | 42.008 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0082431 | 19.457 | 19.449 | 0.078463 | 30.199 | 0.49056 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0095535 | 0.0055297 | 10.225 | 10.219 | 0.021561 | 7.7422 | 0.9336 |  |
| proc_wait (N=1000000) | verilator | measured | 10.245 | 0.0018362 | 4.1315 | 4.1297 | 0.019649 | 3.8516 | 2.3103 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0073714 | 0.0052025 | 9.8752 | 9.87 | 0.0085216 | 8.1836 | 0.96666 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0056445 | 4.8838 | 4.8782 | 0.010186 | 40.238 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0057141 | 9.1491 | 9.1434 | 0.05315 | 28.18 | 0.53352 |  |
| string_fmt (N=500000) | icarus | measured | 0.007133 | 0.0038423 | 20.249 | 20.245 | 0.066228 | 7.3398 | 0.24096 |  |
| string_fmt (N=500000) | verilator | measured | 6.8721 | 0.0017872 | 0.28597 | 0.28418 | 0.0017556 | 3.8047 | 17.166 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0051764 | 0.0037356 | 15.271 | 15.268 | 0.026982 | 7.707 | 0.31951 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0058823 | 3.5406 | 3.5347 | 0.012017 | 37.773 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0055529 | 9.4543 | 9.4488 | 0.030083 | 28.121 | 0.37409 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0064636 | 0.0038253 | 16.099 | 16.095 | 0.017063 | 7.2656 | 0.21961 |  |
| wide_arith (N=1500000) | verilator | measured | 6.7477 | 0.0017856 | 0.14446 | 0.14267 | 0.00017939 | 3.6719 | 24.774 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0052599 | 0.0033706 | 3.125 | 3.1217 | 0.010925 | 7.6289 | 1.1323 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0062683 | 1.286 | 1.2798 | 0.0039036 | 37.594 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0066053 | 2.7536 | 2.747 | 0.016476 | 28.461 | 0.46587 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0065817 | 0.0038526 | 4.1843 | 4.1805 | 0.016279 | 7.2969 | 0.30613 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0055994 | 0.0038774 | 2.5939 | 2.59 | 0.016842 | 7.6758 | 0.49411 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0065846 | 0.67809 | 0.67151 | 0.0043785 | 37.762 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0064735 | 1.2472 | 1.2408 | 0.012482 | 28.379 | 0.5412 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0074126 | 0.0038769 | 0.76046 | 0.75658 | 0.0023954 | 7.3789 | 0.88755 |  |
| fifo_stream (N=200000) | verilator | measured | 8.1497 | 0.0017794 | 0.096031 | 0.094251 | 0.00029209 | 3.7266 | 7.1246 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0056515 | 0.0036484 | 0.5327 | 0.52906 | 0.00098769 | 7.7422 | 1.2693 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0065939 | 0.70191 | 0.69532 | 0.0059166 | 38.082 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0067382 | 1.1624 | 1.1557 | 0.0076611 | 28.355 | 0.60166 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0071859 | 0.0039598 | 0.49001 | 0.48605 | 0.003134 | 7.3789 | 1.4306 |  |
| uart_loopback (N=20000) | verilator | measured | 8.1104 | 0.001793 | 0.11329 | 0.1115 | 0.0020895 | 3.6953 | 6.2361 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.005488 | 0.0038619 | 0.32013 | 0.31627 | 0.00108 | 7.6992 | 2.1985 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0072708 | 1.5386 | 1.5314 | 0.012059 | 37.941 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0065969 | 3.3768 | 3.3702 | 0.024071 | 28.379 | 0.45438 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0092411 | 0.0045432 | 1.0421 | 1.0376 | 0.0034311 | 7.4375 | 1.4759 |  |
| bus_fabric (N=150000) | verilator | measured | 8.1237 | 0.0018137 | 0.12597 | 0.12416 | 0.0017348 | 3.7227 | 12.334 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0082352 | 0.0040329 | 0.84629 | 0.84226 | 0.0051995 | 7.7734 | 1.8182 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.01461 | 8.5177 | 8.5031 | 0.06236 | 43.617 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.013304 | 20.397 | 20.384 | 0.31404 | 36.242 | 0.41715 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.014963 | 0.013522 | 31.371 | 31.357 | 0.086165 | 8.2773 | 0.27117 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 8.1703 | 0.0018112 | 0.063921 | 0.06211 | 0.00018221 | 3.6953 | 136.9 |  |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.013471 | 0.012935 | 9.7863 | 9.7733 | 0.067381 | 8.6211 | 0.87003 |  |
| event_fanout (N=50000) | latest | measured | — | 0.017583 | 3.5267 | 3.5091 | 0.027255 | 44.004 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.016946 | 5.1332 | 5.1163 | 0.017492 | 42.371 | 0.68586 |  |
| event_fanout (N=50000) | icarus | measured | 0.015449 | 0.011555 | 4.3383 | 4.3267 | 0.016202 | 9.0156 | 0.81103 |  |
| event_fanout (N=50000) | verilator | measured | 9.0003 | 0.0018655 | 0.092564 | 0.090699 | 0.00080761 | 3.75 | 38.689 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.015555 | 0.011114 | 3.4645 | 3.4534 | 0.0094664 | 9.3203 | 1.0161 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0064718 | 6.4797 | 6.4732 | 0.040046 | 37.664 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0054259 | 13.809 | 13.803 | 0.073392 | 28.105 | 0.46897 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0072818 | 0.0038846 | 28.527 | 28.523 | 0.041572 | 7.2656 | 0.22695 |  |
| word_boundary (N=4000000) | verilator | measured | 6.9862 | 0.0017232 | 0.076048 | 0.074325 | 0.00013855 | 3.707 | 87.093 |  |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0052946 | 0.0036706 | 8.9805 | 8.9769 | 0.030956 | 7.6367 | 0.7211 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0061496 | 0.18837 | 0.18223 | 0.000773 | 37.75 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0056649 | 1.5536 | 1.548 | 0.011103 | 28.395 | 0.11772 |  |
| wide_divide (N=80000) | icarus | measured | 0.0070837 | 0.0039513 | 1.2754 | 1.2714 | 0.0032387 | 7.25 | 0.14332 |  |
| wide_divide (N=80000) | verilator | measured | 7.221 | 0.0018077 | 0.012706 | 0.010898 | 4.9497e-05 | 3.7031 | 16.721 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0053638 | 0.0036654 | 0.79755 | 0.79388 | 0.00070741 | 7.707 | 0.22954 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0064254 | 2.5393 | 2.5329 | 0.0098784 | 37.762 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0058073 | 7.7554 | 7.7496 | 0.030802 | 28.359 | 0.32684 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0067911 | 0.0038416 | 11.147 | 11.144 | 0.32035 | 7.2773 | 0.22729 |  |
| packed_slice (N=1500000) | verilator | measured | 7.1275 | 0.0018065 | 0.1043 | 0.10249 | 0.00035783 | 3.707 | 24.712 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0055337 | 0.0037018 | 3.7482 | 3.7445 | 0.0048941 | 7.6406 | 0.67643 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.059838 | 3.4322 | 3.3723 | 0.013046 | 45.75 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.071004 | 8.0535 | 7.9825 | 0.021989 | 42.367 | 0.42247 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.00568 | 0.034069 | 15.961 | 15.927 | 0.0090233 | 7.7969 | 0.21174 |  |
| memory_scatter (N=5000000) | verilator | measured | 7.291 | 0.0019417 | 0.018405 | 0.016463 | 8.322e-05 | 3.8398 | 204.84 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0056344 | 0.018558 | 7.4769 | 7.4584 | 0.0053314 | 8.1523 | 0.45215 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0060902 | 0.20493 | 0.19884 | 0.0040999 | 37.613 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0055288 | 0.3666 | 0.36107 | 0.0038904 | 28.398 | 0.55069 |  |
| clock_domains (N=20000) | icarus | measured | 0.0067793 | 0.0038465 | 0.15736 | 0.15351 | 0.00071914 | 7.3125 | 1.2953 |  |
| clock_domains (N=20000) | verilator | measured | 8.3423 | 0.0018167 | 0.10329 | 0.10147 | 0.00040736 | 3.6953 | 1.9596 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0054101 | 0.0038094 | 0.11404 | 0.11023 | 0.00066638 | 7.7344 | 1.8038 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0063384 | 0.15675 | 0.15041 | 0.00096162 | 37.887 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0058235 | 0.24942 | 0.2436 | 0.0017424 | 28.387 | 0.61746 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0077399 | 0.0037725 | 0.32996 | 0.32619 | 0.0017344 | 7.2539 | 0.46112 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0053708 | 0.0035434 | 0.27217 | 0.26863 | 0.00095271 | 7.6016 | 0.55992 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0063968 | 0.24574 | 0.23934 | 0.0072067 | 37.746 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.005843 | 0.53236 | 0.52652 | 0.0038741 | 28.379 | 0.45457 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0076845 | 0.0040279 | 0.62641 | 0.62238 | 0.00093947 | 7.3203 | 0.38456 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.005886 | 0.0039278 | 0.50712 | 0.50319 | 0.0015708 | 7.7383 | 0.47565 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.48736; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.46587; 1/1; fourstate_mix
- **icarus-common**: 0.44189; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.30613; 1/1; fourstate_mix
- **verilator-common**: 29.705; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.45632; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.50757; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.46411; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.37864; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 26.458; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.75796; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
## Latest weekly attempt

[JSON](latest-weekly.json)

**Run:** `actions-52216127897-1` — complete
2026-12-28T04:44:51.838086+00:00 → 2026-12-28T05:16:32.194314+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-52216127897-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/52216127897/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `b5735d80497c267616d617a22975403355e91373` — kirimasim 0.7.5 (commit b5735d80497c), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261228-bbb60a4
- `icarus_devel`: `061649c96b384c1a7611e2a99a9093c296a57d03` — Icarus Verilog version 14.0 (devel) (061649c)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| large_hierarchy (N=20000) | latest | measured | — | 0.12314 | 18.026 | 17.903 | 0.021004 | 109.92 | — |  |
| large_hierarchy (N=20000) | baseline | measured | — | 0.1076 | 32.08 | 31.972 | 0.09131 | 108.48 | 0.55994 |  |
| large_hierarchy (N=20000) | icarus | measured | 0.12238 | 0.069257 | 76.536 | 76.467 | 0.028988 | 23.035 | 0.23412 |  |
| large_hierarchy (N=20000) | verilator | measured | 10.45 | 0.0013215 | 0.054426 | 0.053105 | 7.4997e-05 | 3.9258 | 337.12 |  |
| large_hierarchy (N=20000) | icarus_devel | measured | 0.13793 | 0.065305 | 10.155 | 10.09 | 0.01658 | 23.105 | 1.7744 |  |
| large_memory (N=500000) | latest | measured | — | 0.049835 | 11.46 | 11.41 | 0.011626 | 47.91 | — |  |
| large_memory (N=500000) | baseline | measured | — | 0.095289 | 25.467 | 25.372 | 0.058644 | 44.543 | 0.44971 |  |
| large_memory (N=500000) | icarus | measured | 0.0041746 | 0.15666 | 43.973 | 43.816 | 0.1017 | 11.383 | 0.26041 |  |
| large_memory (N=500000) | verilator | measured | 5.6062 | 0.0019689 | 0.081525 | 0.079556 | 0.00079843 | 4.832 | 143.42 |  |
| large_memory (N=500000) | icarus_devel | measured | 0.0035779 | 0.087921 | 26.733 | 26.645 | 0.054884 | 11.727 | 0.42824 |  |
| stream_pipeline (N=250000) | latest | measured | — | 0.0079223 | 9.5054 | 9.4975 | 0.018016 | 40.008 | — |  |
| stream_pipeline (N=250000) | baseline | measured | — | 0.0070485 | 24.702 | 24.695 | 0.19201 | 28.48 | 0.38459 |  |
| stream_pipeline (N=250000) | icarus | measured | 0.0061565 | 0.0043199 | 58.09 | 58.086 | 0.30196 | 7.5742 | 0.16351 |  |
| stream_pipeline (N=250000) | verilator | measured | 5.7983 | 0.0013154 | 0.090497 | 0.089181 | 0.0003386 | 3.8672 | 106.5 |  |
| stream_pipeline (N=250000) | icarus_devel | measured | 0.0049946 | 0.0040936 | 37.266 | 37.261 | 0.04426 | 7.9375 | 0.25489 |  |

Fixed comparison sets (all members required):

- **weekly-regression**: 0.45922; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-icarus**: 0.21522; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-verilator**: 172.68; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-icarus14-common**: 0.57857; 3/3; large_hierarchy, large_memory, stream_pipeline

## Separate environment / definition series

### `1cba4fbe20755fad`

1 runs; 2026-12-25T00:25:31Z → 2026-12-25T00:25:31Z

Definition: `daily-v4-icarus14`; case count: **25**

![regression-common](charts/1cba4fbe20755fadad6c24e4c2c21429aefe15cacbf4e9acd78bdd6f274923c0/regression-common.svg)

![regression-fourstate](charts/1cba4fbe20755fadad6c24e4c2c21429aefe15cacbf4e9acd78bdd6f274923c0/regression-fourstate.svg)

![icarus-common](charts/1cba4fbe20755fadad6c24e4c2c21429aefe15cacbf4e9acd78bdd6f274923c0/icarus-common.svg)

![icarus-fourstate](charts/1cba4fbe20755fadad6c24e4c2c21429aefe15cacbf4e9acd78bdd6f274923c0/icarus-fourstate.svg)

![verilator-common](charts/1cba4fbe20755fadad6c24e4c2c21429aefe15cacbf4e9acd78bdd6f274923c0/verilator-common.svg)

![expanded-regression-common](charts/1cba4fbe20755fadad6c24e4c2c21429aefe15cacbf4e9acd78bdd6f274923c0/expanded-regression-common.svg)

![expanded-regression-fourstate](charts/1cba4fbe20755fadad6c24e4c2c21429aefe15cacbf4e9acd78bdd6f274923c0/expanded-regression-fourstate.svg)

![expanded-icarus-common](charts/1cba4fbe20755fadad6c24e4c2c21429aefe15cacbf4e9acd78bdd6f274923c0/expanded-icarus-common.svg)

![expanded-icarus-fourstate](charts/1cba4fbe20755fadad6c24e4c2c21429aefe15cacbf4e9acd78bdd6f274923c0/expanded-icarus-fourstate.svg)

![expanded-verilator-common](charts/1cba4fbe20755fadad6c24e4c2c21429aefe15cacbf4e9acd78bdd6f274923c0/expanded-verilator-common.svg)

![daily-overall-icarus14](charts/1cba4fbe20755fadad6c24e4c2c21429aefe15cacbf4e9acd78bdd6f274923c0/daily-overall-icarus14.svg)

Runs, including failures:

- [actions-51692380983-1](runs/actions-51692380983-1.json): infrastructure_failed — `unknown`
### `57bedc1a80739d70`

2 runs; 2026-12-23T03:21:11.743853+00:00 → 2026-12-27T01:12:41.718700+00:00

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

- [actions-52026285538-1](runs/actions-52026285538-1.json): complete — `858e720d6c3e`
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

2 runs; 2026-12-14T12:21:08.510409+00:00 → 2026-12-28T04:44:51.838086+00:00

Definition: `weekly-v2-icarus14`; case count: **3**

![weekly-regression](charts/a5ac9f27ac2e1d4a0ad2a50f53437d928c68cbc213d14f760b99a3fdf3af4ad6/weekly-regression.svg)

![weekly-icarus](charts/a5ac9f27ac2e1d4a0ad2a50f53437d928c68cbc213d14f760b99a3fdf3af4ad6/weekly-icarus.svg)

![weekly-verilator](charts/a5ac9f27ac2e1d4a0ad2a50f53437d928c68cbc213d14f760b99a3fdf3af4ad6/weekly-verilator.svg)

![weekly-icarus14-common](charts/a5ac9f27ac2e1d4a0ad2a50f53437d928c68cbc213d14f760b99a3fdf3af4ad6/weekly-icarus14-common.svg)

Runs, including failures:

- [actions-52216127897-1](runs/actions-52216127897-1.json): complete — `b5735d80497c`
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

6 runs; 2026-12-06T02:58:55.157986+00:00 → 2026-12-28T00:57:48.121593+00:00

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

- [actions-52191080777-1](runs/actions-52191080777-1.json): complete — `fee7aa44685e`
- [actions-51472264890-1](runs/actions-51472264890-1.json): complete — `1a0fe8abd877`
- [actions-50551174471-1](runs/actions-50551174471-1.json): complete — `18b858aad742`
- [actions-50184990713-1](runs/actions-50184990713-1.json): complete — `795504b5c558`
- [actions-49569609664-1](runs/actions-49569609664-1.json): complete — `1980a56b8da3`
- [actions-47594389838-1](runs/actions-47594389838-1.json): complete — `1a5838e35997`
### `8f4839db651e1977`

5 runs; 2026-12-04T00:09:42.214387+00:00 → 2026-12-26T01:15:22.784150+00:00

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

- [actions-51867671390-1](runs/actions-51867671390-1.json): complete — `da17b64574ef`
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

**Run:** `actions-52295521547-1` — complete
2026-12-28T13:29:42.070988+00:00 → 2026-12-28T13:36:12.604072+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](holdout/runs/actions-52295521547-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/52295521547/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Environment: github-hosted-ubuntu-24.04 / AMD EPYC 9V45 96-Core Processor / Linux-7.0.0-1020-azure-x86_64-with-glibc2.39

<details><summary>Measurement settings</summary>

```json
{
  "machine": {
    "os": "Linux-7.0.0-1020-azure-x86_64-with-glibc2.39",
    "cores": 4,
    "cpu": "AMD EPYC 9V45 96-Core Processor",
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

- `latest`: `46a03983a29610a18606eb47be13bd28870be049` — kirimasim 0.7.5 (commit 46a03983a296), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261228-bbb60a4
- `icarus_devel`: `59e908aa2259a0d69063104a43f736b5e723c685` — Icarus Verilog version 14.0 (devel) (59e908a)

Definition and measurement identity: `{'config_sha256': '3b1543f8256fb66a689c77e1e8350434b8ff9d645e4d507e1f433d8ade07d16f', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_holdout.py': '422e7ec147459f8dca2f42b91af07e6c2cf05435345a7eb11757a93305c500c2'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| class_pool (N=800000) | latest | measured | — | 0.0058248 | 1.3663 | 1.3604 | 0.0069995 | 40.574 | — |  |
| class_pool (N=800000) | baseline | measured | — | 0.004642 | 2.9458 | 2.9411 | 0.02241 | 30.516 | 0.46256 |  |
| class_pool (N=800000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog 13.0 calls the base-class method instead of the virtual override for a base-class handle (8.20); 14.0 devel calls the override; declared before execution |
| class_pool (N=800000) | verilator | measured | 4.5416 | 0.0016382 | 0.077297 | 0.075659 | 0.0017027 | 52.844 | 17.981 |  |
| class_pool (N=800000) | icarus_devel | measured | 0.0047746 | 0.0033083 | 2.5491 | 2.5457 | 0.018653 | 7.8711 | 0.5344 |  |
| dynarray_resize (N=120000) | latest | measured | — | 0.0051582 | 0.72036 | 0.7152 | 0.00093565 | 39.996 | — |  |
| dynarray_resize (N=120000) | baseline | measured | — | 0.0042224 | 1.0564 | 1.0522 | 0.010261 | 28.547 | 0.67975 |  |
| dynarray_resize (N=120000) | icarus | measured | 0.0053212 | 0.0029611 | 2.6127 | 2.6097 | 0.0023687 | 7.3906 | 0.27405 |  |
| dynarray_resize (N=120000) | verilator | measured | 4.2363 | 0.0014707 | 0.028716 | 0.027245 | 2.678e-05 | 3.8516 | 26.251 | short incremental time; sensitive to timing noise |
| dynarray_resize (N=120000) | icarus_devel | measured | 0.00439 | 0.0025499 | 1.8741 | 1.8715 | 0.009118 | 7.8828 | 0.38215 |  |
| intf_modport (N=1000000) | latest | measured | — | 0.0053544 | 1.5903 | 1.5849 | 0.010481 | 37.992 | — |  |
| intf_modport (N=1000000) | baseline | measured | — | 0.0046797 | 2.687 | 2.6823 | 0.019491 | 28.535 | 0.59087 |  |
| intf_modport (N=1000000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog 13.0 does not parse modport port declarations; 14.0 devel does; declared before execution |
| intf_modport (N=1000000) | verilator | measured | 4.6712 | 0.0015387 | 0.33972 | 0.33818 | 0.0022715 | 3.8164 | 4.6865 |  |
| intf_modport (N=1000000) | icarus_devel | measured | 0.0043022 | 0.0029528 | 1.0284 | 1.0255 | 0.0037486 | 7.8164 | 1.5455 |  |
| real_filter (N=2000000) | latest | measured | — | 0.005094 | 0.94039 | 0.93529 | 0.0089389 | 38.059 | — |  |
| real_filter (N=2000000) | baseline | measured | — | 0.0048612 | 1.4832 | 1.4783 | 0.026633 | 28.48 | 0.63266 |  |
| real_filter (N=2000000) | icarus | measured | 0.0046313 | 0.0026505 | 3.9271 | 3.9244 | 0.035202 | 7.4375 | 0.23833 |  |
| real_filter (N=2000000) | verilator | measured | 4.0615 | 0.0015738 | 0.016856 | 0.015282 | 0.00038037 | 3.8086 | 61.201 | short incremental time; sensitive to timing noise |
| real_filter (N=2000000) | icarus_devel | measured | 0.0041799 | 0.0024723 | 2.3429 | 2.3404 | 0.031686 | 7.7852 | 0.39962 |  |
| force_release (N=1500000) | latest | measured | — | 0.0056672 | 1.3717 | 1.366 | 0.0063002 | 37.809 | — |  |
| force_release (N=1500000) | baseline | measured | — | 0.0042224 | 2.0146 | 2.0104 | 0.018317 | 28.535 | 0.67949 |  |
| force_release (N=1500000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog evaluates the right-hand side of assign and force once (its &quot;sorry: procedural continuous assignments are not yet fully supported&quot;), while 10.6 reevaluates it when an operand changes; declared before execution |
| force_release (N=1500000) | verilator | measured | 4.998 | 0.0015654 | 0.13926 | 0.1377 | 0.00078639 | 3.8516 | 9.9205 |  |
| force_release (N=1500000) | icarus_devel | unsupported | — | — | — | — | — | — | — | Icarus Verilog evaluates the right-hand side of assign and force once (its &quot;sorry: procedural continuous assignments are not yet fully supported&quot;), while 10.6 reevaluates it when an operand changes; declared before execution |
| delayed_nets (N=400000) | latest | measured | — | 0.005511 | 1.1533 | 1.1478 | 0.026285 | 38.465 | — |  |
| delayed_nets (N=400000) | baseline | measured | — | 0.0041242 | 1.8738 | 1.8697 | 0.023587 | 28.539 | 0.61391 |  |
| delayed_nets (N=400000) | icarus | measured | 0.0045188 | 0.0027469 | 1.7192 | 1.7165 | 0.0056936 | 7.4258 | 0.66869 |  |
| delayed_nets (N=400000) | verilator | measured | 4.9107 | 0.0011391 | 0.39832 | 0.39718 | 0.0093975 | 3.8555 | 2.8899 |  |
| delayed_nets (N=400000) | icarus_devel | measured | 0.0045134 | 0.0026209 | 1.1557 | 1.1531 | 0.019545 | 7.9141 | 0.99539 |  |
| specify_paths (N=400000) | latest | measured | — | 0.0056123 | 2.7247 | 2.7191 | 0.014099 | 38.68 | — |  |
| specify_paths (N=400000) | baseline | measured | — | 0.0046108 | 2.8752 | 2.8706 | 0.027973 | 28.543 | 0.94721 |  |
| specify_paths (N=400000) | icarus | measured | 0.0048437 | 0.0030693 | 2.1912 | 2.1881 | 0.026773 | 7.4102 | 1.2426 |  |
| specify_paths (N=400000) | verilator | unsupported | — | — | — | — | — | — | — | Verilator does not apply module path delays (30.4); its output equals that of zero-delay paths; declared before execution |
| specify_paths (N=400000) | icarus_devel | measured | 0.0042644 | 0.0030919 | 1.6603 | 1.6572 | 0.012723 | 7.8945 | 1.6408 |  |
| file_output (N=1000000) | latest | measured | — | 0.0060955 | 1.7037 | 1.6976 | 0.03157 | 38.34 | — |  |
| file_output (N=1000000) | baseline | measured | — | 0.0049705 | 2.0244 | 2.0194 | 0.026667 | 28.535 | 0.84064 |  |
| file_output (N=1000000) | icarus | measured | 0.0055054 | 0.0032238 | 3.3417 | 3.3385 | 0.051073 | 7.4219 | 0.50848 |  |
| file_output (N=1000000) | verilator | measured | 4.251 | 0.0016729 | 0.42059 | 0.41892 | 0.0085525 | 3.9375 | 4.0523 |  |
| file_output (N=1000000) | icarus_devel | measured | 0.0043461 | 0.0030089 | 3.0484 | 3.0454 | 0.011811 | 7.7891 | 0.55742 |  |
| bus_fabric_vcd (N=100000) | latest | measured | — | 0.00628 | 0.82086 | 0.81458 | 0.001435 | 38.094 | — |  |
| bus_fabric_vcd (N=100000) | baseline | measured | — | 0.0049654 | 1.4138 | 1.4088 | 0.015088 | 28.418 | 0.5782 |  |
| bus_fabric_vcd (N=100000) | icarus | measured | 0.0061259 | 0.0037735 | 1.3055 | 1.3018 | 0.0026482 | 7.6953 | 0.62575 |  |
| bus_fabric_vcd (N=100000) | verilator | measured | 6.4428 | 0.0016921 | 0.11421 | 0.11252 | 0.0012413 | 4.0234 | 7.2396 |  |
| bus_fabric_vcd (N=100000) | icarus_devel | measured | 0.005047 | 0.003737 | 1.2754 | 1.2716 | 0.0063743 | 8.0273 | 0.64058 |  |
| bus_fabric_fst (N=100000) | latest | measured | — | 0.0065203 | 0.99209 | 0.98557 | 0.0073317 | 128.12 | — |  |
| bus_fabric_fst (N=100000) | baseline | measured | — | 0.0057593 | 1.5911 | 1.5854 | 0.0032412 | 122.46 | 0.62166 |  |
| bus_fabric_fst (N=100000) | icarus | measured | 0.0052073 | 0.0040892 | 1.7133 | 1.7092 | 0.0083691 | 140.89 | 0.57663 |  |
| bus_fabric_fst (N=100000) | verilator | measured | 6.696 | 0.0019351 | 0.1841 | 0.18217 | 0.00085642 | 59.109 | 5.4102 |  |
| bus_fabric_fst (N=100000) | icarus_devel | measured | 0.0049876 | 0.0036281 | 1.6698 | 1.6662 | 0.013064 | 141.29 | 0.59151 |  |

Fixed comparison sets (all members required):

- **holdout-icarus14**: 0.70588; 9/9; class_pool, dynarray_resize, intf_modport, real_filter, delayed_nets, specify_paths, file_output, bus_fabric_vcd, bus_fabric_fst
- **holdout-regression**: 0.6527; 10/10; class_pool, dynarray_resize, intf_modport, real_filter, force_release, delayed_nets, specify_paths, file_output, bus_fabric_vcd, bus_fabric_fst
- **holdout-verilator**: 9.476; 9/9; class_pool, dynarray_resize, intf_modport, real_filter, force_release, delayed_nets, file_output, bus_fabric_vcd, bus_fabric_fst

Waveform file size at full N (median bytes; contents are not compared):

| Condition | Tool | Bytes |
|---|---|---:|
| bus_fabric_vcd (N=100000) | latest | 74,839,976 |
| bus_fabric_vcd (N=100000) | baseline | 74,839,978 |
| bus_fabric_vcd (N=100000) | icarus | 130,983,583 |
| bus_fabric_vcd (N=100000) | verilator | 62,699,582 |
| bus_fabric_vcd (N=100000) | icarus_devel | 130,983,583 |
| bus_fabric_fst (N=100000) | latest | 3,084,969 |
| bus_fabric_fst (N=100000) | baseline | 3,084,970 |
| bus_fabric_fst (N=100000) | icarus | 3,300,103 |
| bus_fabric_fst (N=100000) | verilator | 4,698,181 |
| bus_fabric_fst (N=100000) | icarus_devel | 3,300,103 |

Holdout runs, including failures:

- [actions-52295521547-1](holdout/runs/actions-52295521547-1.json): complete — `46a03983a296`
- [actions-50788279125-1](holdout/runs/actions-50788279125-1.json): complete — `e6c7bac9cdbd`
- [actions-49380213609-1](holdout/runs/actions-49380213609-1.json): complete — `ec9af1c7a46d`
- [actions-47839819205-1](holdout/runs/actions-47839819205-1.json): complete — `f679373a5c88`
- [actions-46440122698-1](holdout/runs/actions-46440122698-1.json): complete — `11a2d32deccb`
- [actions-45186535033-1](holdout/runs/actions-45186535033-1.json): complete — `3fcc3ee078b3`
- [actions-44895777688-1](holdout/runs/actions-44895777688-1.json): complete — `557aae7ef84f`

<!-- holdout-end -->
</details>
