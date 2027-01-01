# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2027-01-01 JST — 0.69136** (25/25; complete)

[Raw / 生データ](runs/actions-53068783581-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/53068783581/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-53068783581-1` — complete
2027-01-01T04:42:41.808958+00:00 → 2027-01-01T05:32:39.512010+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-53068783581-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/53068783581/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `cca53658c9c0e5157cef3977ad300813140fa289` — kirimasim 0.7.5 (commit cca53658c9c0), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20270101-bbb60a4
- `icarus_devel`: `3d9bdcc7eea4dedaaf37d025f0d63acd8093d798` — Icarus Verilog version 14.0 (devel) (3d9bdcc)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0053612 | 2.4195 | 2.4142 | 0.0011777 | 38.008 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0054233 | 5.1387 | 5.1332 | 0.11749 | 28.496 | 0.4703 |  |
| casez_struct (N=5000000) | icarus | measured | 0.003816 | 0.0027107 | 5.5271 | 5.5244 | 0.020985 | 7.3633 | 0.437 |  |
| casez_struct (N=5000000) | verilator | measured | 4.8005 | 0.0012718 | 0.029566 | 0.028294 | 8.2371e-05 | 3.8359 | 85.324 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0037274 | 0.0025823 | 3.5167 | 3.5141 | 0.019386 | 7.6484 | 0.687 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0058897 | 4.1886 | 4.1827 | 0.018489 | 37.926 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0050308 | 13.485 | 13.48 | 0.026128 | 28.48 | 0.31028 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0038905 | 0.0026654 | 19.398 | 19.396 | 0.034462 | 7.4297 | 0.21565 |  |
| comb_chain (N=3000000) | verilator | measured | 5.462 | 0.0013024 | 0.32332 | 0.32201 | 0.00052367 | 3.8164 | 12.989 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0037754 | 0.0024889 | 8.0741 | 8.0717 | 0.009822 | 7.8086 | 0.5182 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0054143 | 4.2115 | 4.2061 | 0.017033 | 40.195 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.00515 | 5.5474 | 5.5423 | 0.0043412 | 28.316 | 0.75892 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0043486 | 0.0027228 | 10.354 | 10.351 | 0.015362 | 7.3906 | 0.40635 |  |
| dyn_queue (N=4000000) | verilator | measured | 4.9087 | 0.001313 | 0.10307 | 0.10176 | 0.00046046 | 3.8086 | 41.334 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.003534 | 0.0025985 | 8.7287 | 8.7261 | 0.014224 | 7.9023 | 0.48202 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0062586 | 6.1752 | 6.169 | 0.0026305 | 38.195 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0048809 | 6.9778 | 6.9729 | 0.012926 | 28.184 | 0.88471 |  |
| fork_join (N=4000000) | icarus | measured | 0.0040803 | 0.0026609 | 8.9706 | 8.9679 | 0.026042 | 7.3906 | 0.68789 |  |
| fork_join (N=4000000) | verilator | measured | 5.6322 | 0.0013423 | 1.7677 | 1.7664 | 0.0040674 | 3.8438 | 3.4925 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.003504 | 0.00237 | 5.4278 | 5.4254 | 0.016507 | 7.7031 | 1.137 |  |
| func_call (N=1500000) | latest | measured | — | 0.005469 | 2.8237 | 2.8182 | 0.0023269 | 38.09 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0048242 | 6.7388 | 6.734 | 0.0048479 | 28.285 | 0.41851 |  |
| func_call (N=1500000) | icarus | measured | 0.0045211 | 0.0027251 | 15.197 | 15.194 | 0.067182 | 7.3516 | 0.18548 |  |
| func_call (N=1500000) | verilator | measured | 4.743 | 0.0013289 | 0.0084371 | 0.0071082 | 0.00018648 | 0.31641 | 396.48 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0036634 | 0.0023838 | 7.6132 | 7.6108 | 0.016963 | 7.6719 | 0.3703 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0071607 | 5.1129 | 5.1058 | 0.005034 | 40.203 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0057371 | 7.6109 | 7.6052 | 0.01438 | 28.316 | 0.67135 |  |
| gate_udp (N=400000) | icarus | measured | 0.0049413 | 0.0035009 | 4.8825 | 4.879 | 0.0052729 | 7.4375 | 1.0465 |  |
| gate_udp (N=400000) | verilator | measured | 5.5064 | 0.0012856 | 0.062608 | 0.061322 | 0.00038151 | 3.8477 | 83.261 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0049578 | 0.0034351 | 4.6138 | 4.6103 | 0.017407 | 7.8047 | 1.1075 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0074746 | 3.6817 | 3.6742 | 0.013169 | 39.941 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0071552 | 7.2763 | 7.2691 | 0.025492 | 28.328 | 0.50545 |  |
| mem_rw (N=4000000) | icarus | measured | 0.004685 | 0.0031626 | 6.0784 | 6.0753 | 0.01734 | 7.4023 | 0.60478 |  |
| mem_rw (N=4000000) | verilator | measured | 5.5489 | 0.0012843 | 0.98022 | 0.97894 | 0.0022859 | 3.8555 | 3.7533 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0037004 | 0.0029776 | 2.6261 | 2.6231 | 0.0054944 | 7.7578 | 1.4007 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0056219 | 0.080249 | 0.074627 | 0.0010841 | 113.63 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0053536 | 0.15267 | 0.14731 | 0.00026253 | 124.45 | 0.50659 |  |
| nba_burst (N=500000) | icarus | measured | 0.0046625 | 0.0023154 | 0.17028 | 0.16797 | 0.00039002 | 33.898 | 0.4443 |  |
| nba_burst (N=500000) | verilator | measured | 5.4701 | 0.0012006 | 0.0013745 | 0.00017388 | 2.5986e-05 | 0.30469 | 429.2 | short incremental time; sensitive to timing noise; incremental time is close to observed dispersion |
| nba_burst (N=500000) | icarus_devel | measured | 0.0035463 | 0.0023966 | 0.1218 | 0.1194 | 0.0004283 | 34.176 | 0.62501 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0063263 | 12.873 | 12.867 | 0.01357 | 37.902 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0053711 | 35.275 | 35.269 | 0.319 | 28.461 | 0.36482 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0044701 | 0.003066 | 34.599 | 34.595 | 0.055238 | 7.4453 | 0.37192 |  |
| nba_shift (N=1000000) | verilator | measured | 5.6882 | 0.0012842 | 0.28605 | 0.28477 | 0.00061895 | 3.8438 | 45.183 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0041988 | 0.0029761 | 25.842 | 25.839 | 0.038533 | 7.8125 | 0.49796 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.0089362 | 5.7314 | 5.7225 | 0.0066464 | 42.066 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0069181 | 10.442 | 10.436 | 0.019448 | 30.371 | 0.54836 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0055596 | 0.0037899 | 8.6527 | 8.6489 | 0.01091 | 7.832 | 0.66164 |  |
| proc_wait (N=1000000) | verilator | measured | 7.5326 | 0.0013845 | 2.9427 | 2.9413 | 0.006794 | 3.9492 | 1.9456 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0053641 | 0.0035091 | 8.2991 | 8.2955 | 0.0074293 | 8.3125 | 0.68982 |  |
| string_fmt (N=500000) | latest | measured | — | 0.005166 | 3.2421 | 3.2369 | 0.0077533 | 40.246 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0055191 | 5.8237 | 5.8182 | 0.017613 | 28.391 | 0.55635 |  |
| string_fmt (N=500000) | icarus | measured | 0.0046996 | 0.0027145 | 15.12 | 15.117 | 0.021412 | 7.4023 | 0.21412 |  |
| string_fmt (N=500000) | verilator | measured | 4.965 | 0.0013127 | 0.20046 | 0.19915 | 0.00070211 | 3.9609 | 16.254 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.003892 | 0.0027165 | 10.242 | 10.239 | 0.017539 | 7.7266 | 0.31614 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0057768 | 2.3885 | 2.3827 | 0.0038792 | 37.832 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.004693 | 7.1183 | 7.1136 | 0.020015 | 28.387 | 0.33495 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0044204 | 0.0023748 | 14.615 | 14.613 | 0.02075 | 7.3398 | 0.16306 |  |
| wide_arith (N=1500000) | verilator | measured | 4.7076 | 0.0012769 | 0.11989 | 0.11861 | 0.00020983 | 3.8359 | 20.088 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0035918 | 0.002416 | 2.0695 | 2.0671 | 0.0031827 | 7.6133 | 1.1527 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0048232 | 0.85721 | 0.85238 | 0.0022395 | 37.828 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0055281 | 1.7399 | 1.7344 | 0.0030292 | 28.605 | 0.49147 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0046135 | 0.002703 | 3.1952 | 3.1925 | 0.00043518 | 7.3516 | 0.267 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0038816 | 0.0026322 | 1.8931 | 1.8905 | 0.0050719 | 7.7891 | 0.45088 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0062866 | 0.41588 | 0.40959 | 0.0036656 | 38 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0052878 | 0.77125 | 0.76596 | 0.0030252 | 28.418 | 0.53474 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0050202 | 0.0024791 | 0.55487 | 0.55239 | 0.0004002 | 7.4453 | 0.74148 |  |
| fifo_stream (N=200000) | verilator | measured | 5.4363 | 0.0012458 | 0.062902 | 0.061657 | 2.0654e-05 | 3.8164 | 6.6431 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0039538 | 0.002508 | 0.38473 | 0.38222 | 9.8693e-05 | 7.7383 | 1.0716 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0060805 | 0.41182 | 0.40574 | 0.0015124 | 38.637 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0056231 | 0.70767 | 0.70204 | 0.0028799 | 28.535 | 0.57793 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0040812 | 0.0028151 | 0.33301 | 0.33019 | 0.00062778 | 7.4336 | 1.2288 |  |
| uart_loopback (N=20000) | verilator | measured | 5.4582 | 0.0012563 | 0.073371 | 0.072115 | 6.6343e-05 | 3.8047 | 5.6262 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0040122 | 0.0026748 | 0.21652 | 0.21385 | 0.00023456 | 7.75 | 1.8973 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0070421 | 0.9636 | 0.95656 | 0.0066867 | 38.102 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0058922 | 2.1455 | 2.1397 | 0.003546 | 28.488 | 0.44706 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0043907 | 0.0030046 | 0.72467 | 0.72167 | 0.002114 | 7.5 | 1.3255 |  |
| bus_fabric (N=150000) | verilator | measured | 5.5047 | 0.0012868 | 0.081346 | 0.080059 | 6.6244e-05 | 3.8516 | 11.948 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0042708 | 0.0028677 | 0.58392 | 0.58105 | 0.0024631 | 7.8203 | 1.6463 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.011931 | 5.4594 | 5.4474 | 0.021125 | 44.117 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.010009 | 11.309 | 11.299 | 0.034692 | 36.402 | 0.4821 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.0085654 | 0.0088421 | 25.918 | 25.909 | 0.0741 | 8.2773 | 0.21025 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 5.4609 | 0.0013123 | 0.027102 | 0.02579 | 0.00025229 | 3.8516 | 211.22 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.0088574 | 0.0083118 | 6.9232 | 6.9149 | 0.0020679 | 8.6328 | 0.78778 |  |
| event_fanout (N=50000) | latest | measured | — | 0.012851 | 1.9344 | 1.9215 | 0.0080814 | 44.012 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.012416 | 2.8955 | 2.8831 | 0.0035423 | 42.547 | 0.66649 |  |
| event_fanout (N=50000) | icarus | measured | 0.0096704 | 0.0071695 | 3.4541 | 3.4469 | 0.0093962 | 9.0781 | 0.55746 |  |
| event_fanout (N=50000) | verilator | measured | 6.0063 | 0.001338 | 0.054996 | 0.053658 | 0.00016843 | 3.8398 | 35.811 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.010216 | 0.0069679 | 2.6521 | 2.6452 | 0.00090579 | 9.3633 | 0.72643 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.00537 | 4.2993 | 4.2939 | 0.0049609 | 37.969 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0056327 | 10.237 | 10.231 | 0.013825 | 28.402 | 0.41968 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0045886 | 0.002679 | 23.948 | 23.945 | 0.0017486 | 7.3086 | 0.17932 |  |
| word_boundary (N=4000000) | verilator | measured | 4.8034 | 0.0012926 | 0.037883 | 0.036591 | 0.00021567 | 3.7969 | 117.35 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0035934 | 0.0025592 | 6.2533 | 6.2507 | 0.015516 | 7.7188 | 0.68695 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0060687 | 0.12639 | 0.12032 | 0.00046561 | 37.871 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0049074 | 1.1597 | 1.1548 | 0.00085935 | 28.543 | 0.1042 |  |
| wide_divide (N=80000) | icarus | measured | 0.0039615 | 0.0023522 | 1.0708 | 1.0684 | 0.0016833 | 7.3203 | 0.11262 |  |
| wide_divide (N=80000) | verilator | measured | 4.7597 | 0.0012872 | 0.0095727 | 0.0082854 | 0.00018658 | 0.3125 | 14.522 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0035447 | 0.0023931 | 0.58355 | 0.58116 | 0.00046088 | 7.6602 | 0.20704 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0053084 | 1.6662 | 1.6609 | 0.0081087 | 37.895 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0051654 | 6.1089 | 6.1038 | 0.002047 | 28.375 | 0.27211 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0043863 | 0.0026727 | 8.8841 | 8.8814 | 0.0083848 | 7.3438 | 0.18701 |  |
| packed_slice (N=1500000) | verilator | measured | 4.7564 | 0.0013005 | 0.092943 | 0.091642 | 0.00010273 | 3.7969 | 18.124 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0035026 | 0.002527 | 2.8213 | 2.8188 | 0.0098766 | 7.7734 | 0.58924 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.039611 | 2.4491 | 2.4095 | 0.0049798 | 45.789 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.054119 | 5.1593 | 5.1052 | 0.01256 | 42.531 | 0.47196 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0038505 | 0.025851 | 12.324 | 12.298 | 0.0064878 | 7.8594 | 0.19592 |  |
| memory_scatter (N=5000000) | verilator | measured | 4.7107 | 0.0013813 | 0.0084006 | 0.0070193 | 5.337e-05 | 0.3125 | 343.26 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0035974 | 0.013696 | 5.4271 | 5.4134 | 0.0052981 | 8.1797 | 0.44509 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0049736 | 0.12307 | 0.1181 | 0.0021312 | 37.895 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0048956 | 0.21149 | 0.20659 | 0.00074814 | 28.48 | 0.57164 |  |
| clock_domains (N=20000) | icarus | measured | 0.004189 | 0.0025491 | 0.10865 | 0.1061 | 0.00033823 | 7.4102 | 1.1131 |  |
| clock_domains (N=20000) | verilator | measured | 5.46 | 0.0011855 | 0.073195 | 0.07201 | 0.00033998 | 3.8516 | 1.64 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0034269 | 0.0022468 | 0.076155 | 0.073908 | 0.00026363 | 7.7344 | 1.5979 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0057445 | 0.10088 | 0.095137 | 0.00029418 | 37.906 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0047951 | 0.17582 | 0.17103 | 0.0013461 | 28.543 | 0.55627 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0045719 | 0.0024726 | 0.23973 | 0.23725 | 0.0003282 | 7.3477 | 0.40099 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0035138 | 0.0023058 | 0.19918 | 0.19688 | 0.00026027 | 7.7539 | 0.48323 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0047655 | 0.17078 | 0.16601 | 0.0047481 | 37.898 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0055045 | 0.34289 | 0.33739 | 0.00017124 | 28.418 | 0.49204 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0042528 | 0.0027847 | 0.47178 | 0.46899 | 0.00037734 | 7.375 | 0.35397 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.003685 | 0.0028045 | 0.37107 | 0.36827 | 0.00054027 | 7.7695 | 0.45079 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.50308; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.49147; 1/1; fourstate_mix
- **icarus-common**: 0.38845; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.267; 1/1; fourstate_mix
- **verilator-common**: 28.118; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.45965; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.51238; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.39556; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.3359; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 26.074; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.69136; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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

4 runs; 2026-12-10T10:13:22.904264+00:00 → 2026-12-30T03:10:53.850618+00:00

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

- [actions-52653620032-1](runs/actions-52653620032-1.json): incomplete — `b6266ce0efea`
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

6 runs; 2026-12-04T00:09:42.214387+00:00 → 2026-12-31T03:25:36.765185+00:00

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

- [actions-52875407320-1](runs/actions-52875407320-1.json): complete — `6a1240968549`
- [actions-51867671390-1](runs/actions-51867671390-1.json): complete — `da17b64574ef`
- [actions-50412417997-1](runs/actions-50412417997-1.json): infrastructure_failed — `0390527726db`
- [actions-48004852407-1](runs/actions-48004852407-1.json): complete — `6351c8286d4c`
- [actions-47467595691-1](runs/actions-47467595691-1.json): complete — `81e6e9f21cc4`
- [actions-47197219982-1](runs/actions-47197219982-1.json): complete — `d9d771544d55`
### `d0f825234d648217`

9 runs; 2026-12-02T17:20:20.036833+00:00 → 2027-01-01T04:42:41.808958+00:00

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

- [actions-53068783581-1](runs/actions-53068783581-1.json): complete — `cca53658c9c0`
- [actions-52437185424-1](runs/actions-52437185424-1.json): complete — `47050bf6049c`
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
