# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-01 JST — 0.60642** (25/25; complete)

[Raw / 生データ](runs/actions-46616049617-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/46616049617/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-46616049617-1` — complete
2026-12-01T10:09:58.145050+00:00 → 2026-12-01T11:24:41.136562+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-46616049617-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/46616049617/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `87a1e5d50b402a6ddc079cb5d8c187bc91b8d521` — kirimasim 0.3.0 (commit 87a1e5d50b40), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261130-bbb60a4
- `icarus_devel`: `837b0c0e5b1789288edd0fa044cc4c613ad4ec3c` — Icarus Verilog version 14.0 (devel) (837b0c0)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0052522 | 3.6134 | 3.6082 | 0.010066 | 28.039 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0055302 | 7.6874 | 7.6818 | 0.034947 | 28.371 | 0.46971 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0068415 | 0.0038819 | 8.3454 | 8.3416 | 0.042777 | 7.3008 | 0.43256 |  |
| casez_struct (N=5000000) | verilator | measured | 6.5815 | 0.0017352 | 0.031122 | 0.029387 | 4.1086e-05 | 3.8125 | 122.78 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0054692 | 0.0034976 | 7.7679 | 7.7644 | 0.0066169 | 7.4453 | 0.46471 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.005968 | 6.179 | 6.173 | 0.050699 | 27.883 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.006059 | 22.045 | 22.039 | 0.30397 | 28.371 | 0.2801 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0068784 | 0.0036619 | 26.537 | 26.533 | 0.17932 | 7.3711 | 0.23265 |  |
| comb_chain (N=3000000) | verilator | measured | 7.6534 | 0.0017535 | 0.45809 | 0.45633 | 0.0008465 | 3.7148 | 13.527 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0053793 | 0.0036573 | 17.343 | 17.339 | 0.10416 | 7.5664 | 0.35602 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0055214 | 6.5734 | 6.5678 | 0.034576 | 30.074 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0051829 | 8.708 | 8.7029 | 0.07037 | 28.148 | 0.75468 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0058317 | 0.0038525 | 13.746 | 13.742 | 0.10432 | 7.3359 | 0.47792 |  |
| dyn_queue (N=4000000) | verilator | measured | 6.7251 | 0.001731 | 0.16492 | 0.16319 | 0.00013856 | 3.7227 | 40.248 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0054248 | 0.0036217 | 12.851 | 12.848 | 0.069822 | 7.6367 | 0.51121 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0058606 | 8.6011 | 8.5952 | 0.03758 | 27.98 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0052277 | 11.536 | 11.531 | 0.044167 | 28.359 | 0.74541 |  |
| fork_join (N=4000000) | icarus | measured | 0.0072844 | 0.0037146 | 12.598 | 12.594 | 0.065293 | 7.3203 | 0.68249 |  |
| fork_join (N=4000000) | verilator | measured | 7.8086 | 0.0017747 | 2.4548 | 2.453 | 0.02156 | 3.7266 | 3.504 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0052742 | 0.0033768 | 9.699 | 9.6956 | 0.059088 | 7.4375 | 0.88651 |  |
| func_call (N=1500000) | latest | measured | — | 0.0055142 | 6.8791 | 6.8736 | 0.023995 | 28.008 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0052192 | 10.942 | 10.937 | 0.07043 | 28.34 | 0.6285 |  |
| func_call (N=1500000) | icarus | measured | 0.0058639 | 0.0037735 | 20.913 | 20.909 | 0.064518 | 7.2891 | 0.32874 |  |
| func_call (N=1500000) | verilator | measured | 6.6266 | 0.001734 | 0.011406 | 0.0096723 | 4.6318e-05 | 3.6797 | 710.65 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0054265 | 0.0035156 | 16.045 | 16.041 | 0.12217 | 7.4805 | 0.4285 |  |
| gate_udp (N=400000) | latest | measured | — | 0.008533 | 6.2977 | 6.2892 | 0.02144 | 32.07 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0064603 | 13.096 | 13.089 | 0.084409 | 28.281 | 0.48048 |  |
| gate_udp (N=400000) | icarus | measured | 0.0081533 | 0.0050103 | 6.3114 | 6.3064 | 0.010625 | 7.4258 | 0.99727 |  |
| gate_udp (N=400000) | verilator | measured | 7.7393 | 0.0017847 | 0.089957 | 0.088172 | 0.00017735 | 3.7266 | 71.329 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.007278 | 0.005104 | 6.0983 | 6.0932 | 0.032332 | 7.6016 | 1.0322 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0080153 | 5.2569 | 5.2489 | 0.017984 | 29.996 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0084295 | 11.388 | 11.38 | 0.025216 | 28.289 | 0.46125 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0064471 | 0.0043758 | 8.6306 | 8.6262 | 0.013415 | 7.3672 | 0.60848 |  |
| mem_rw (N=4000000) | verilator | measured | 7.6542 | 0.0017468 | 1.3568 | 1.355 | 0.0092327 | 3.6992 | 3.8737 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0054423 | 0.0043822 | 6.5468 | 6.5424 | 0.087271 | 7.5469 | 0.80228 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0052542 | 0.11305 | 0.1078 | 0.002633 | 104.02 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0055204 | 0.22634 | 0.22082 | 0.003792 | 124.4 | 0.48819 |  |
| nba_burst (N=500000) | icarus | measured | 0.0061881 | 0.0033254 | 0.24134 | 0.23802 | 0.0016638 | 33.777 | 0.4529 |  |
| nba_burst (N=500000) | verilator | measured | 7.5406 | 0.00169 | 0.0022476 | 0.00055755 | 8.4278e-05 | 0.57422 | 193.35 | short incremental time; sensitive to timing noise |
| nba_burst (N=500000) | icarus_devel | measured | 0.0051842 | 0.0033628 | 0.23329 | 0.22993 | 0.0015945 | 33.93 | 0.46883 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0059211 | 19.531 | 19.525 | 0.10823 | 30.07 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0070016 | 54.051 | 54.044 | 0.020844 | 28.309 | 0.36127 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0069409 | 0.0042367 | 49.173 | 49.169 | 0.06005 | 7.4023 | 0.3971 |  |
| nba_shift (N=1000000) | verilator | measured | 7.8983 | 0.0017265 | 0.42011 | 0.41838 | 0.0027568 | 3.6992 | 46.668 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0060124 | 0.00404 | 48.09 | 48.086 | 0.061493 | 7.6406 | 0.40604 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.010696 | 8.883 | 8.8723 | 0.066041 | 31.949 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0082297 | 19.64 | 19.632 | 0.24192 | 30.191 | 0.45193 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0078865 | 0.0053747 | 10.236 | 10.231 | 0.028458 | 7.7383 | 0.86719 |  |
| proc_wait (N=1000000) | verilator | measured | 10.095 | 0.0018268 | 4.0871 | 4.0853 | 0.015127 | 3.8594 | 2.1718 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0073306 | 0.0052801 | 9.7006 | 9.6953 | 0.027077 | 8.0391 | 0.91511 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0056606 | 4.9988 | 4.9932 | 0.0089199 | 30.012 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0054276 | 9.1008 | 9.0954 | 0.0043665 | 28.242 | 0.54898 |  |
| string_fmt (N=500000) | icarus | measured | 0.0065846 | 0.0038115 | 20.146 | 20.142 | 0.119 | 7.3086 | 0.2479 |  |
| string_fmt (N=500000) | verilator | measured | 6.5295 | 0.0017341 | 0.28608 | 0.28434 | 0.00090086 | 3.8008 | 17.56 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0050902 | 0.0036278 | 16.584 | 16.581 | 0.082954 | 7.4844 | 0.30114 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0057559 | 3.5759 | 3.5702 | 0.0024187 | 28.039 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0054712 | 9.397 | 9.3916 | 0.033282 | 28.148 | 0.38015 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0063752 | 0.0035824 | 16.028 | 16.024 | 0.023946 | 7.2656 | 0.2228 |  |
| wide_arith (N=1500000) | verilator | measured | 6.6231 | 0.0016642 | 0.14489 | 0.14323 | 1.3858e-05 | 3.7109 | 24.926 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0053387 | 0.003405 | 4.1828 | 4.1794 | 0.01196 | 7.4766 | 0.85423 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0057843 | 1.2073 | 1.2015 | 0.0041138 | 28.074 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0061485 | 2.7486 | 2.7424 | 0.020665 | 28.449 | 0.43812 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0059484 | 0.0037942 | 4.1648 | 4.161 | 0.0085583 | 7.2891 | 0.28875 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0054425 | 0.0037603 | 3.0415 | 3.0377 | 0.02432 | 7.4922 | 0.39553 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0057941 | 0.58709 | 0.58129 | 0.0033419 | 28.043 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0056478 | 1.2431 | 1.2375 | 0.022737 | 28.391 | 0.46975 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0073673 | 0.0035361 | 0.75709 | 0.75355 | 0.0021587 | 7.3828 | 0.7714 |  |
| fifo_stream (N=200000) | verilator | measured | 7.6843 | 0.0014696 | 0.0956 | 0.094131 | 0.00021333 | 3.7266 | 6.1754 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0058204 | 0.0033874 | 0.66727 | 0.66388 | 0.0031889 | 7.543 | 0.87559 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0062119 | 0.58985 | 0.58364 | 0.0011286 | 28.137 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0059859 | 1.1428 | 1.1368 | 0.0047128 | 28.367 | 0.51341 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0074358 | 0.0038609 | 0.48542 | 0.48156 | 0.0053973 | 7.3789 | 1.212 |  |
| uart_loopback (N=20000) | verilator | measured | 7.5475 | 0.0014516 | 0.11086 | 0.10941 | 0.00096625 | 3.7266 | 5.3346 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.005676 | 0.0035013 | 0.41406 | 0.41055 | 0.0033477 | 7.5352 | 1.4216 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0079235 | 1.3546 | 1.3466 | 0.0023066 | 28.137 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0064192 | 3.4171 | 3.4107 | 0.05456 | 28.387 | 0.39483 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0078325 | 0.0039863 | 1.0404 | 1.0365 | 0.00027425 | 7.4023 | 1.2993 |  |
| bus_fabric (N=150000) | verilator | measured | 7.71 | 0.0015267 | 0.12438 | 0.12285 | 0.00065899 | 3.7266 | 10.962 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0062738 | 0.0039751 | 0.9383 | 0.93432 | 0.0018963 | 7.6094 | 1.4413 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.015729 | 7.8488 | 7.8331 | 0.027543 | 36.008 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.012815 | 20.498 | 20.486 | 0.089455 | 36.293 | 0.38237 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.015284 | 0.013261 | 31.309 | 31.296 | 0.071061 | 8.2812 | 0.25029 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 7.7027 | 0.0017409 | 0.063568 | 0.061827 | 9.3948e-05 | 3.6914 | 126.69 |  |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.013258 | 0.012915 | 11.196 | 11.183 | 0.0083301 | 8.3906 | 0.70047 |  |
| event_fanout (N=50000) | latest | measured | — | 0.023083 | 3.9144 | 3.8913 | 0.032618 | 36.129 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.015247 | 5.0952 | 5.08 | 0.015297 | 42.32 | 0.76602 |  |
| event_fanout (N=50000) | icarus | measured | 0.014468 | 0.0107 | 4.3299 | 4.3192 | 0.016592 | 9.0195 | 0.90095 |  |
| event_fanout (N=50000) | verilator | measured | 8.0698 | 0.0017292 | 0.093661 | 0.091932 | 0.00012758 | 3.7461 | 42.328 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.014312 | 0.010682 | 3.9171 | 3.9064 | 0.011673 | 9.2422 | 0.99614 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0057122 | 6.569 | 6.5633 | 0.061798 | 28.004 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0051073 | 13.759 | 13.754 | 0.0021484 | 28.148 | 0.4772 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0069396 | 0.0037076 | 28.44 | 28.436 | 0.065475 | 7.2695 | 0.23081 |  |
| word_boundary (N=4000000) | verilator | measured | 6.5312 | 0.001732 | 0.076029 | 0.074297 | 0.00011575 | 3.6797 | 88.338 |  |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0053085 | 0.0034315 | 12.071 | 12.067 | 0.070097 | 7.418 | 0.54388 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0055569 | 0.18892 | 0.18336 | 0.0014023 | 28.012 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0056232 | 1.5505 | 1.5448 | 0.0069095 | 28.367 | 0.11869 |  |
| wide_divide (N=80000) | icarus | measured | 0.0062074 | 0.0033342 | 1.2703 | 1.267 | 0.00091218 | 7.3125 | 0.14472 |  |
| wide_divide (N=80000) | verilator | measured | 6.5943 | 0.0015669 | 0.012376 | 0.010809 | 2.088e-05 | 3.7148 | 16.964 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0053024 | 0.0032543 | 0.75483 | 0.75158 | 0.0027363 | 7.4648 | 0.24397 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0049129 | 2.5128 | 2.5079 | 0.0079229 | 28.012 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0059061 | 7.7135 | 7.7076 | 0.012045 | 28.211 | 0.32538 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0065185 | 0.0037137 | 11.612 | 11.608 | 0.26845 | 7.2812 | 0.21604 |  |
| packed_slice (N=1500000) | verilator | measured | 6.6048 | 0.0017298 | 0.10409 | 0.10236 | 0.0003158 | 3.7109 | 24.501 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0051852 | 0.003531 | 4.6526 | 4.649 | 0.0045749 | 7.4492 | 0.53944 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.058663 | 3.4663 | 3.4077 | 0.01465 | 38.062 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.070411 | 8.0078 | 7.9374 | 0.020964 | 42.371 | 0.42932 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0055335 | 0.033203 | 15.839 | 15.806 | 0.013983 | 7.793 | 0.2156 |  |
| memory_scatter (N=5000000) | verilator | measured | 6.4994 | 0.0018641 | 0.018354 | 0.01649 | 4.4825e-05 | 3.8398 | 206.65 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0051959 | 0.023421 | 10.106 | 10.082 | 0.038361 | 7.9648 | 0.33798 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0046914 | 0.17698 | 0.17229 | 0.00070828 | 27.949 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0050496 | 0.35478 | 0.34973 | 0.0013089 | 28.367 | 0.49264 |  |
| clock_domains (N=20000) | icarus | measured | 0.0066446 | 0.0035862 | 0.15433 | 0.15074 | 0.00039131 | 7.3164 | 1.1429 |  |
| clock_domains (N=20000) | verilator | measured | 7.7263 | 0.0013756 | 0.10263 | 0.10125 | 0.0004326 | 3.6914 | 1.7015 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0053638 | 0.0033071 | 0.14478 | 0.14147 | 0.00071024 | 7.4961 | 1.2178 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0058763 | 0.17363 | 0.16775 | 0.0036198 | 28.082 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0052278 | 0.24848 | 0.24326 | 0.001064 | 28.375 | 0.6896 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0064862 | 0.0032163 | 0.32218 | 0.31896 | 0.002462 | 7.2852 | 0.52592 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0052792 | 0.003227 | 0.30408 | 0.30085 | 0.00030533 | 7.5 | 0.55758 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0057656 | 0.2413 | 0.23553 | 0.0021061 | 28.008 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0067196 | 0.53785 | 0.53113 | 0.0015457 | 28.395 | 0.44346 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0062565 | 0.0038826 | 0.62134 | 0.61745 | 0.00034936 | 7.3242 | 0.38146 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0054341 | 0.0035911 | 0.6193 | 0.61571 | 0.00089888 | 7.5195 | 0.38254 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.48549; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.43812; 1/1; fourstate_mix
- **icarus-common**: 0.44253; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.28875; 1/1; fourstate_mix
- **verilator-common**: 29.264; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.44531; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.5117; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.45323; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.38693; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 25.634; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.60642; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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
