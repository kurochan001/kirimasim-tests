# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-11-30 JST — 0.55296** (25/25; complete)

[Raw / 生データ](runs/actions-46337771617-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/46337771617/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-46337771617-1` — complete
2026-11-30T02:07:01.434075+00:00 → 2026-11-30T02:59:20.173786+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-46337771617-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/46337771617/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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
  "image_version": "20261122.23.1",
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

- `latest`: `4f29ce63fc3627367bec253fe8e80d4555765fff` — kirimasim 0.3.0 (commit 4f29ce63fc36), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261126-bbb60a4
- `icarus_devel`: `d83e60876b3c1110891cfdb035bb0dc6e8e63eae` — Icarus Verilog version 14.0 (devel) (d83e608)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0052224 | 2.4694 | 2.4642 | 0.0027298 | 28.129 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0054738 | 5.1833 | 5.1779 | 0.058488 | 28.41 | 0.47591 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0039243 | 0.0027719 | 5.5206 | 5.5179 | 0.0099012 | 7.3672 | 0.44659 |  |
| casez_struct (N=5000000) | verilator | measured | 4.8673 | 0.0012899 | 0.029727 | 0.028437 | 1.6831e-05 | 3.8008 | 86.655 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0038531 | 0.0025466 | 5.1554 | 5.1528 | 0.017969 | 7.5664 | 0.47823 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0052086 | 3.8473 | 3.8421 | 0.012462 | 28.059 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0052654 | 13.546 | 13.541 | 0.064852 | 28.367 | 0.28373 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0042459 | 0.0027317 | 19.462 | 19.46 | 0.070028 | 7.4375 | 0.19744 |  |
| comb_chain (N=3000000) | verilator | measured | 5.5931 | 0.0013479 | 0.32476 | 0.32341 | 0.00064301 | 3.8477 | 11.88 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0038097 | 0.0024892 | 11.5 | 11.498 | 0.02381 | 7.5742 | 0.33416 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0051252 | 4.1019 | 4.0968 | 0.0034359 | 30.148 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0054347 | 5.5708 | 5.5654 | 0.012368 | 28.176 | 0.73611 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0044281 | 0.0027688 | 10.375 | 10.372 | 0.0024703 | 7.3906 | 0.39498 |  |
| dyn_queue (N=4000000) | verilator | measured | 4.9788 | 0.0012846 | 0.10504 | 0.10376 | 0.0006379 | 3.8086 | 39.484 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0038419 | 0.0026712 | 9.5324 | 9.5297 | 0.0037332 | 7.6719 | 0.42989 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0051374 | 5.1453 | 5.1402 | 0.02811 | 28.133 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0051496 | 7.0229 | 7.0177 | 0.0088682 | 28.191 | 0.73246 |  |
| fork_join (N=4000000) | icarus | measured | 0.0038273 | 0.0026297 | 9.0049 | 9.0023 | 0.018849 | 7.3867 | 0.57099 |  |
| fork_join (N=4000000) | verilator | measured | 5.6588 | 0.0013141 | 1.7702 | 1.7689 | 0.0048798 | 3.8477 | 2.9059 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0036248 | 0.0022774 | 6.6435 | 6.6412 | 0.012949 | 7.5586 | 0.77399 |  |
| func_call (N=1500000) | latest | measured | — | 0.0047552 | 4.3179 | 4.3132 | 0.024373 | 28.137 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0051875 | 6.7454 | 6.7403 | 0.014434 | 28.203 | 0.63991 |  |
| func_call (N=1500000) | icarus | measured | 0.0052621 | 0.002725 | 15.237 | 15.235 | 0.039297 | 7.3477 | 0.28311 |  |
| func_call (N=1500000) | verilator | measured | 4.8132 | 0.0013102 | 0.0083106 | 0.0070004 | 6.3606e-05 | 0.31641 | 616.13 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.003784 | 0.002407 | 10.567 | 10.565 | 0.013519 | 7.5508 | 0.40826 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0074317 | 4.926 | 4.9185 | 0.013351 | 30.137 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0064309 | 7.6815 | 7.6751 | 0.030915 | 28.18 | 0.64085 |  |
| gate_udp (N=400000) | icarus | measured | 0.0049024 | 0.0034951 | 4.935 | 4.9315 | 0.018681 | 7.4922 | 0.99738 |  |
| gate_udp (N=400000) | verilator | measured | 5.5344 | 0.0013345 | 0.063198 | 0.061864 | 6.2817e-05 | 3.8516 | 79.506 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0049457 | 0.0032004 | 4.6057 | 4.6025 | 0.015381 | 7.6602 | 1.0687 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0072782 | 3.3138 | 3.3065 | 0.010549 | 30.082 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0073355 | 7.3002 | 7.2929 | 0.0093427 | 28.254 | 0.45339 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0046219 | 0.0032031 | 6.1148 | 6.1116 | 0.02068 | 7.4023 | 0.54103 |  |
| mem_rw (N=4000000) | verilator | measured | 5.5192 | 0.0013534 | 0.98451 | 0.98316 | 0.0023628 | 3.8555 | 3.3632 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0037042 | 0.0031316 | 4.1452 | 4.1421 | 0.0056365 | 7.582 | 0.79828 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0050404 | 0.079692 | 0.074651 | 0.00056857 | 104.08 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0052892 | 0.15543 | 0.15014 | 0.0014548 | 124.37 | 0.49722 |  |
| nba_burst (N=500000) | icarus | measured | 0.0042578 | 0.0022911 | 0.16998 | 0.16769 | 0.00059735 | 33.801 | 0.44517 |  |
| nba_burst (N=500000) | verilator | measured | 5.7333 | 0.0013033 | 0.001316 | 1.2718e-05 | 2.5276e-05 | 0.32031 | 5869.7 | short incremental time; sensitive to timing noise; incremental time is close to observed dispersion |
| nba_burst (N=500000) | icarus_devel | measured | 0.0037386 | 0.0022116 | 0.16713 | 0.16492 | 0.00052666 | 34.004 | 0.45266 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0061296 | 12.024 | 12.018 | 0.016501 | 30.137 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0056286 | 35.169 | 35.163 | 0.29878 | 28.32 | 0.34178 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0053027 | 0.0031283 | 34.514 | 34.51 | 0.071798 | 7.5 | 0.34825 |  |
| nba_shift (N=1000000) | verilator | measured | 5.9489 | 0.0013265 | 0.28543 | 0.2841 | 0.00038915 | 3.8086 | 42.302 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0044782 | 0.0029591 | 34.199 | 34.196 | 0.043508 | 7.6992 | 0.35145 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.0091282 | 5.5211 | 5.512 | 0.014694 | 32.031 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0074011 | 10.506 | 10.499 | 0.037799 | 30.172 | 0.52501 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0068744 | 0.0037737 | 8.6739 | 8.6701 | 0.009587 | 7.7969 | 0.63574 |  |
| proc_wait (N=1000000) | verilator | measured | 7.5729 | 0.0013734 | 2.9511 | 2.9497 | 0.001628 | 3.9766 | 1.8686 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0051124 | 0.0034697 | 8.1561 | 8.1526 | 0.013887 | 8.0898 | 0.6761 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0049921 | 3.2746 | 3.2696 | 0.010589 | 30.133 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0054594 | 5.8729 | 5.8674 | 0.019742 | 28.281 | 0.55724 |  |
| string_fmt (N=500000) | icarus | measured | 0.0041038 | 0.00278 | 15.063 | 15.06 | 0.057367 | 7.4023 | 0.2171 |  |
| string_fmt (N=500000) | verilator | measured | 4.9213 | 0.0013477 | 0.2019 | 0.20055 | 0.00055307 | 3.9336 | 16.303 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0037203 | 0.0026617 | 11.692 | 11.689 | 0.0087569 | 7.5703 | 0.2797 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0053019 | 2.4506 | 2.4453 | 0.024523 | 28.07 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0052081 | 7.1589 | 7.1537 | 0.0067645 | 28.199 | 0.34183 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0040828 | 0.0025961 | 14.649 | 14.647 | 0.01525 | 7.3086 | 0.16696 |  |
| wide_arith (N=1500000) | verilator | measured | 4.8871 | 0.0013112 | 0.12042 | 0.11911 | 0.00049601 | 3.7969 | 20.531 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0036435 | 0.002321 | 2.7709 | 2.7686 | 0.0041007 | 7.4297 | 0.88325 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.004944 | 0.80072 | 0.79578 | 0.00046745 | 28.137 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0052103 | 1.7452 | 1.7399 | 0.0076637 | 28.336 | 0.45736 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0041082 | 0.0027293 | 3.2045 | 3.2018 | 0.011378 | 7.3828 | 0.24854 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0036624 | 0.0027004 | 2.222 | 2.2193 | 0.0042683 | 7.5781 | 0.35857 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0056848 | 0.35782 | 0.35214 | 0.0007721 | 28.137 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0052125 | 0.77148 | 0.76626 | 0.00048235 | 28.395 | 0.45955 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0054429 | 0.0025082 | 0.55499 | 0.55248 | 0.00052687 | 7.4414 | 0.63737 |  |
| fifo_stream (N=200000) | verilator | measured | 5.4506 | 0.0012147 | 0.06296 | 0.061745 | 8.3221e-05 | 3.8516 | 5.703 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0039405 | 0.0024487 | 0.47613 | 0.47368 | 0.00092398 | 7.5898 | 0.7434 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0053903 | 0.35141 | 0.34602 | 0.0029397 | 28.121 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.006009 | 0.70796 | 0.70196 | 0.00088363 | 28.391 | 0.49293 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0040927 | 0.0027708 | 0.33342 | 0.33065 | 0.00035785 | 7.4375 | 1.0465 |  |
| uart_loopback (N=20000) | verilator | measured | 5.4294 | 0.0011704 | 0.073546 | 0.072376 | 7.4512e-05 | 3.8438 | 4.7808 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0038279 | 0.0024667 | 0.28137 | 0.27891 | 0.00052988 | 7.582 | 1.2406 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0066691 | 0.85473 | 0.84806 | 0.00029805 | 28.133 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0062491 | 2.1584 | 2.1521 | 0.00188 | 28.371 | 0.39406 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0043585 | 0.0031089 | 0.73278 | 0.72967 | 0.00076517 | 7.4727 | 1.1623 |  |
| bus_fabric (N=150000) | verilator | measured | 5.4344 | 0.0011977 | 0.081779 | 0.080581 | 0.00021248 | 3.8516 | 10.524 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0043306 | 0.0028202 | 0.63734 | 0.63452 | 0.0013178 | 7.6758 | 1.3365 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.013142 | 4.7809 | 4.7678 | 0.0012016 | 36.184 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.010964 | 11.375 | 11.365 | 0.03384 | 36.164 | 0.41953 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.0098763 | 0.0089852 | 26.153 | 26.144 | 0.076269 | 8.3047 | 0.18236 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 5.599 | 0.0012828 | 0.027022 | 0.025739 | 0.00036494 | 3.8516 | 185.23 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.0087926 | 0.0085105 | 7.9952 | 7.9867 | 0.03392 | 8.4414 | 0.59696 |  |
| event_fanout (N=50000) | latest | measured | — | 0.018927 | 2.4123 | 2.3934 | 0.001748 | 36.074 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.013594 | 2.8907 | 2.8771 | 0.0019758 | 42.391 | 0.83186 |  |
| event_fanout (N=50000) | icarus | measured | 0.012109 | 0.0072093 | 3.4478 | 3.4406 | 0.0020274 | 9.0898 | 0.69563 |  |
| event_fanout (N=50000) | verilator | measured | 5.946 | 0.0012998 | 0.054917 | 0.053617 | 0.00025412 | 3.875 | 44.638 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.0097897 | 0.0070766 | 3.0618 | 3.0547 | 0.0043729 | 9.2773 | 0.7835 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0050691 | 4.3629 | 4.3579 | 0.0059796 | 28.137 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0050325 | 10.238 | 10.233 | 0.013187 | 28.199 | 0.42585 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0044139 | 0.0026535 | 23.977 | 23.974 | 0.015484 | 7.3008 | 0.18177 |  |
| word_boundary (N=4000000) | verilator | measured | 4.7756 | 0.001343 | 0.037824 | 0.036481 | 7.9321e-05 | 3.8359 | 119.46 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0035672 | 0.0023944 | 8.4817 | 8.4793 | 0.023698 | 7.5156 | 0.51394 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0048694 | 0.12833 | 0.12346 | 0.0019029 | 28.074 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0049168 | 1.1593 | 1.1544 | 0.0016859 | 28.309 | 0.10695 |  |
| wide_divide (N=80000) | icarus | measured | 0.0038399 | 0.0023874 | 1.0695 | 1.0671 | 0.001999 | 7.3125 | 0.1157 |  |
| wide_divide (N=80000) | verilator | measured | 4.7376 | 0.0012004 | 0.0094578 | 0.0082574 | 1.3746e-05 | 0.31641 | 14.952 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0036092 | 0.0023233 | 0.53484 | 0.53252 | 0.0014325 | 7.4922 | 0.23185 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0045197 | 1.7211 | 1.7166 | 0.0019104 | 28.074 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0049017 | 6.1103 | 6.1054 | 0.0034132 | 28.176 | 0.28115 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0041646 | 0.0026817 | 8.88 | 8.8773 | 0.014361 | 7.3438 | 0.19336 |  |
| packed_slice (N=1500000) | verilator | measured | 4.7088 | 0.0012598 | 0.092483 | 0.091223 | 0.00026061 | 3.8398 | 18.817 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.003627 | 0.0024152 | 3.3667 | 3.3643 | 0.0026065 | 7.4883 | 0.51023 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.040892 | 2.4528 | 2.4119 | 0.012451 | 38.078 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.050341 | 5.1807 | 5.1304 | 0.0075176 | 42.414 | 0.47012 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0038807 | 0.025914 | 12.332 | 12.306 | 0.023879 | 7.8672 | 0.196 |  |
| memory_scatter (N=5000000) | verilator | measured | 4.6675 | 0.001361 | 0.0084155 | 0.0070545 | 7.7234e-05 | 0.31641 | 341.9 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0036004 | 0.01645 | 7.1798 | 7.1634 | 0.020852 | 8.0664 | 0.3367 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0045887 | 0.10573 | 0.10114 | 0.00068321 | 28.133 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0050162 | 0.21526 | 0.21024 | 0.0019931 | 28.312 | 0.48105 |  |
| clock_domains (N=20000) | icarus | measured | 0.0045455 | 0.0026702 | 0.10901 | 0.10634 | 0.00062072 | 7.3906 | 0.95109 |  |
| clock_domains (N=20000) | verilator | measured | 5.5663 | 0.0012374 | 0.073887 | 0.072649 | 0.00015536 | 3.8203 | 1.3921 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0035657 | 0.0024981 | 0.098231 | 0.095733 | 0.0008276 | 7.5586 | 1.0565 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0053089 | 0.11999 | 0.11468 | 0.00047161 | 28.195 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0050321 | 0.17324 | 0.16821 | 0.001109 | 28.379 | 0.68178 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0041284 | 0.0025964 | 0.24043 | 0.23783 | 0.00065342 | 7.3242 | 0.4822 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0035393 | 0.0023717 | 0.22597 | 0.2236 | 0.00052553 | 7.5195 | 0.5129 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0051169 | 0.15727 | 0.15215 | 0.0019971 | 28.117 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0057164 | 0.34529 | 0.33957 | 0.0010816 | 28.379 | 0.44807 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0041962 | 0.002857 | 0.47468 | 0.47183 | 0.0018573 | 7.3867 | 0.32248 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0038207 | 0.0027945 | 0.46771 | 0.46492 | 0.00074238 | 7.5273 | 0.32727 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.49753; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.45736; 1/1; fourstate_mix
- **icarus-common**: 0.38574; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.24854; 1/1; fourstate_mix
- **verilator-common**: 34.676; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.44748; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.5189; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.38612; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.3381; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 28.658; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.55296; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
## Latest weekly attempt

[JSON](latest-weekly.json)

**Run:** `actions-46353834173-1` — complete
2026-11-30T05:02:13.807575+00:00 → 2026-11-30T05:40:00.490238+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-46353834173-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/46353834173/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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
  "image_version": "20261122.23.1",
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

- `latest`: `8f4ced235ec22c21c0a9f21fbb3ed4fa0d94a082` — kirimasim 0.3.0 (commit 8f4ced235ec2), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261130-bbb60a4
- `icarus_devel`: `d83e60876b3c1110891cfdb035bb0dc6e8e63eae` — Icarus Verilog version 14.0 (devel) (d83e608)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| large_hierarchy (N=20000) | latest | measured | — | 0.19563 | 17.711 | 17.515 | 0.359 | 114.08 | — |  |
| large_hierarchy (N=20000) | baseline | measured | — | 0.13245 | 34.762 | 34.63 | 3.5384 | 108.44 | 0.50577 |  |
| large_hierarchy (N=20000) | icarus | measured | 0.15153 | 0.089232 | 75.274 | 75.185 | 0.37397 | 23 | 0.23296 |  |
| large_hierarchy (N=20000) | verilator | measured | 13.053 | 0.0016734 | 0.080341 | 0.078667 | 0.001653 | 3.9258 | 222.64 |  |
| large_hierarchy (N=20000) | icarus_devel | measured | 0.16173 | 0.087433 | 11.884 | 11.796 | 0.011627 | 23.309 | 1.4848 |  |
| large_memory (N=500000) | latest | measured | — | 0.054557 | 14.289 | 14.234 | 0.18648 | 40.133 | — |  |
| large_memory (N=500000) | baseline | measured | — | 0.11669 | 33.897 | 33.781 | 1.1811 | 44.539 | 0.42136 |  |
| large_memory (N=500000) | icarus | measured | 0.0049164 | 0.17211 | 49.392 | 49.219 | 0.30066 | 11.328 | 0.28919 |  |
| large_memory (N=500000) | verilator | measured | 6.3642 | 0.0024957 | 0.10773 | 0.10524 | 0.00016605 | 4.8438 | 135.25 |  |
| large_memory (N=500000) | icarus_devel | measured | 0.0047159 | 0.11867 | 41.38 | 41.262 | 0.40484 | 11.5 | 0.34497 |  |
| stream_pipeline (N=250000) | latest | measured | — | 0.0079013 | 11.575 | 11.567 | 0.0082017 | 30.172 | — |  |
| stream_pipeline (N=250000) | baseline | measured | — | 0.0062499 | 29.119 | 29.112 | 0.32771 | 28.418 | 0.39732 |  |
| stream_pipeline (N=250000) | icarus | measured | 0.0061962 | 0.005262 | 67.17 | 67.165 | 0.0093527 | 7.5742 | 0.17222 |  |
| stream_pipeline (N=250000) | verilator | measured | 6.61 | 0.0016735 | 0.099962 | 0.098289 | 0.00016538 | 3.832 | 117.68 |  |
| stream_pipeline (N=250000) | icarus_devel | measured | 0.056721 | 0.0053201 | 53.463 | 53.458 | 0.065252 | 7.7227 | 0.21638 |  |

Fixed comparison sets (all members required):

- **weekly-regression**: 0.43912; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-icarus**: 0.22638; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-verilator**: 152.46; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-icarus14-common**: 0.48034; 3/3; large_hierarchy, large_memory, stream_pipeline

## Separate environment / definition series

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

**Run:** `actions-46440122698-1` — complete
2026-11-30T14:47:16.114559+00:00 → 2026-11-30T14:58:55.559176+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](holdout/runs/actions-46440122698-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/46440122698/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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
  "image_version": "20261122.23.1",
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

- `latest`: `11a2d32deccb6a51ae9a982c725043ffe56cb8e8` — kirimasim 0.3.0 (commit 11a2d32deccb), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261130-bbb60a4
- `icarus_devel`: `837b0c0e5b1789288edd0fa044cc4c613ad4ec3c` — Icarus Verilog version 14.0 (devel) (837b0c0)

Definition and measurement identity: `{'config_sha256': '3b1543f8256fb66a689c77e1e8350434b8ff9d645e4d507e1f433d8ade07d16f', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_holdout.py': '422e7ec147459f8dca2f42b91af07e6c2cf05435345a7eb11757a93305c500c2'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| class_pool (N=800000) | latest | measured | — | 0.0052634 | 4.6123 | 4.6071 | 0.044541 | 31.961 | — |  |
| class_pool (N=800000) | baseline | measured | — | 0.0062469 | 5.7811 | 5.7748 | 0.1993 | 30.285 | 0.79779 |  |
| class_pool (N=800000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog 13.0 calls the base-class method instead of the virtual override for a base-class handle (8.20); 14.0 devel calls the override; declared before execution |
| class_pool (N=800000) | verilator | measured | 6.7464 | 0.0017134 | 0.096997 | 0.095284 | 0.00055441 | 52.719 | 48.351 |  |
| class_pool (N=800000) | icarus_devel | measured | 0.0053223 | 0.00392 | 4.9596 | 4.9557 | 0.015777 | 7.582 | 0.92965 |  |
| dynarray_resize (N=120000) | latest | measured | — | 0.0056293 | 1.2882 | 1.2826 | 0.0044399 | 30.074 | — |  |
| dynarray_resize (N=120000) | baseline | measured | — | 0.0054711 | 2.0718 | 2.0663 | 0.022736 | 28.383 | 0.6207 |  |
| dynarray_resize (N=120000) | icarus | measured | 0.007045 | 0.0036973 | 4.1751 | 4.1714 | 0.02423 | 7.3594 | 0.30747 |  |
| dynarray_resize (N=120000) | verilator | measured | 6.8644 | 0.0016988 | 0.046199 | 0.0445 | 0.00012584 | 3.7305 | 28.822 | short incremental time; sensitive to timing noise |
| dynarray_resize (N=120000) | icarus_devel | measured | 0.0052353 | 0.0036217 | 3.4105 | 3.4069 | 0.0081735 | 7.5625 | 0.37646 |  |
| intf_modport (N=1000000) | latest | measured | — | 0.0059542 | 2.9073 | 2.9014 | 0.016509 | 28.199 | — |  |
| intf_modport (N=1000000) | baseline | measured | — | 0.0052077 | 5.6461 | 5.6409 | 0.016278 | 28.168 | 0.51435 |  |
| intf_modport (N=1000000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog 13.0 does not parse modport port declarations; 14.0 devel does; declared before execution |
| intf_modport (N=1000000) | verilator | measured | 7.7094 | 0.0017496 | 0.7969 | 0.79515 | 0.003655 | 3.6914 | 3.6489 |  |
| intf_modport (N=1000000) | icarus_devel | measured | 0.0052585 | 0.0037744 | 2.8148 | 2.811 | 0.032495 | 7.5234 | 1.0321 |  |
| real_filter (N=2000000) | latest | measured | — | 0.0057084 | 1.7746 | 1.7689 | 0.0051762 | 28.07 | — |  |
| real_filter (N=2000000) | baseline | measured | — | 0.0050539 | 3.0231 | 3.018 | 0.017594 | 28.355 | 0.5861 |  |
| real_filter (N=2000000) | icarus | measured | 0.0066873 | 0.0033546 | 6.043 | 6.0397 | 0.075728 | 7.4023 | 0.29288 |  |
| real_filter (N=2000000) | verilator | measured | 6.5781 | 0.0017356 | 0.023593 | 0.021858 | 2.7709e-05 | 3.7109 | 80.927 | short incremental time; sensitive to timing noise |
| real_filter (N=2000000) | icarus_devel | measured | 0.0049414 | 0.0032224 | 4.1935 | 4.1903 | 0.018958 | 7.5 | 0.42214 |  |
| force_release (N=1500000) | latest | measured | — | 0.0049434 | 2.1929 | 2.1879 | 0.015805 | 28.094 | — |  |
| force_release (N=1500000) | baseline | measured | — | 0.0058448 | 3.8414 | 3.8356 | 0.042607 | 28.383 | 0.57043 |  |
| force_release (N=1500000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog evaluates the right-hand side of assign and force once (its &quot;sorry: procedural continuous assignments are not yet fully supported&quot;), while 10.6 reevaluates it when an operand changes; declared before execution |
| force_release (N=1500000) | verilator | measured | 7.8224 | 0.0017512 | 0.24341 | 0.24165 | 0.0012192 | 3.6953 | 9.0539 |  |
| force_release (N=1500000) | icarus_devel | unsupported | — | — | — | — | — | — | — | Icarus Verilog evaluates the right-hand side of assign and force once (its &quot;sorry: procedural continuous assignments are not yet fully supported&quot;), while 10.6 reevaluates it when an operand changes; declared before execution |
| delayed_nets (N=400000) | latest | measured | — | 0.0059674 | 2.1614 | 2.1554 | 0.016854 | 28.062 | — |  |
| delayed_nets (N=400000) | baseline | measured | — | 0.0052259 | 3.5205 | 3.5153 | 0.04207 | 28.367 | 0.61316 |  |
| delayed_nets (N=400000) | icarus | measured | 0.0079303 | 0.0038262 | 2.9946 | 2.9908 | 0.0037494 | 7.3672 | 0.72069 |  |
| delayed_nets (N=400000) | verilator | measured | 7.8295 | 0.0017588 | 0.8036 | 0.80185 | 0.0058773 | 3.7305 | 2.6881 |  |
| delayed_nets (N=400000) | icarus_devel | measured | 0.0054072 | 0.0034476 | 2.4995 | 2.4961 | 0.0095851 | 7.6289 | 0.86352 |  |
| specify_paths (N=400000) | latest | measured | — | 0.0056532 | 3.5495 | 3.5438 | 0.048242 | 28.07 | — |  |
| specify_paths (N=400000) | baseline | measured | — | 0.0062707 | 5.393 | 5.3867 | 0.071227 | 28.172 | 0.65789 |  |
| specify_paths (N=400000) | icarus | measured | 0.0059948 | 0.0038415 | 3.8738 | 3.87 | 0.021669 | 7.3828 | 0.91572 |  |
| specify_paths (N=400000) | verilator | unsupported | — | — | — | — | — | — | — | Verilator does not apply module path delays (30.4); its output equals that of zero-delay paths; declared before execution |
| specify_paths (N=400000) | icarus_devel | measured | 0.0052338 | 0.0038876 | 3.4176 | 3.4137 | 0.0082118 | 7.6719 | 1.0381 |  |
| file_output (N=1000000) | latest | measured | — | 0.0051436 | 2.6058 | 2.6006 | 0.0024793 | 30.086 | — |  |
| file_output (N=1000000) | baseline | measured | — | 0.0052478 | 3.3054 | 3.3001 | 0.021205 | 28.355 | 0.78805 |  |
| file_output (N=1000000) | icarus | measured | 0.0072916 | 0.003788 | 5.5578 | 5.554 | 0.058064 | 7.3633 | 0.46825 |  |
| file_output (N=1000000) | verilator | measured | 6.5766 | 0.0017702 | 0.97029 | 0.96852 | 0.002802 | 3.8438 | 2.6852 |  |
| file_output (N=1000000) | icarus_devel | measured | 0.0050955 | 0.0033132 | 5.1225 | 5.1192 | 0.017465 | 7.5234 | 0.50802 |  |
| bus_fabric_vcd (N=100000) | latest | measured | — | 0.0073304 | 1.3694 | 1.3621 | 0.032311 | 28.172 | — |  |
| bus_fabric_vcd (N=100000) | baseline | measured | — | 0.0066055 | 2.9573 | 2.9507 | 0.030282 | 28.379 | 0.46161 |  |
| bus_fabric_vcd (N=100000) | icarus | measured | 0.0082642 | 0.0045826 | 2.3666 | 2.362 | 0.0069964 | 7.6328 | 0.57667 |  |
| bus_fabric_vcd (N=100000) | verilator | measured | 9.4309 | 0.0018335 | 0.19605 | 0.19422 | 0.0039481 | 3.9258 | 7.0132 |  |
| bus_fabric_vcd (N=100000) | icarus_devel | measured | 0.00615 | 0.0046049 | 2.2235 | 2.2189 | 0.0062666 | 7.7891 | 0.61386 |  |
| bus_fabric_fst (N=100000) | latest | measured | — | 0.0076149 | 1.5697 | 1.5621 | 0.0053042 | 118.09 | — |  |
| bus_fabric_fst (N=100000) | baseline | measured | — | 0.0075536 | 2.9505 | 2.943 | 0.016621 | 122.41 | 0.53078 |  |
| bus_fabric_fst (N=100000) | icarus | measured | 0.0084203 | 0.0053173 | 2.6739 | 2.6686 | 0.0068917 | 140.8 | 0.58536 |  |
| bus_fabric_fst (N=100000) | verilator | measured | 10.601 | 0.002221 | 0.37202 | 0.3698 | 0.0024027 | 58.855 | 4.2241 |  |
| bus_fabric_fst (N=100000) | icarus_devel | measured | 0.0060811 | 0.0049468 | 2.5573 | 2.5524 | 0.0015245 | 141.01 | 0.61201 |  |

Fixed comparison sets (all members required):

- **holdout-icarus14**: 0.66689; 9/9; class_pool, dynarray_resize, intf_modport, real_filter, delayed_nets, specify_paths, file_output, bus_fabric_vcd, bus_fabric_fst
- **holdout-regression**: 0.60557; 10/10; class_pool, dynarray_resize, intf_modport, real_filter, force_release, delayed_nets, specify_paths, file_output, bus_fabric_vcd, bus_fabric_fst
- **holdout-verilator**: 9.7506; 9/9; class_pool, dynarray_resize, intf_modport, real_filter, force_release, delayed_nets, file_output, bus_fabric_vcd, bus_fabric_fst

Waveform file size at full N (median bytes; contents are not compared):

| Condition | Tool | Bytes |
|---|---|---:|
| bus_fabric_vcd (N=100000) | latest | 74,839,976 |
| bus_fabric_vcd (N=100000) | baseline | 74,839,978 |
| bus_fabric_vcd (N=100000) | icarus | 130,983,583 |
| bus_fabric_vcd (N=100000) | verilator | 62,699,582 |
| bus_fabric_vcd (N=100000) | icarus_devel | 130,983,583 |
| bus_fabric_fst (N=100000) | latest | 3,084,968 |
| bus_fabric_fst (N=100000) | baseline | 3,084,970 |
| bus_fabric_fst (N=100000) | icarus | 3,300,103 |
| bus_fabric_fst (N=100000) | verilator | 4,698,181 |
| bus_fabric_fst (N=100000) | icarus_devel | 3,300,103 |

Holdout runs, including failures:

- [actions-46440122698-1](holdout/runs/actions-46440122698-1.json): complete — `11a2d32deccb`
- [actions-45186535033-1](holdout/runs/actions-45186535033-1.json): complete — `3fcc3ee078b3`
- [actions-44895777688-1](holdout/runs/actions-44895777688-1.json): complete — `557aae7ef84f`

<!-- holdout-end -->
</details>
