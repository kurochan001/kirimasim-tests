# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-27 JST — 0.71627** (25/25; complete)

[Raw / 生データ](runs/actions-52026285538-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/52026285538/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-52026285538-1` — complete
2026-12-27T01:12:41.718700+00:00 → 2026-12-27T01:54:53.820818+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-52026285538-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/52026285538/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `858e720d6c3e42d84ba03f92060e367798d9b758` — kirimasim 0.7.4 (commit 858e720d6c3e), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261223-bbb60a4
- `icarus_devel`: `54277f8e73b4e75989124dcead202a1ff3333a4d` — Icarus Verilog version 14.0 (devel) (54277f8)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0066264 | 2.0989 | 2.0923 | 0.012477 | 37.008 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0050134 | 4.0388 | 4.0338 | 0.032784 | 28.383 | 0.51869 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0052015 | 0.0033599 | 4.738 | 4.7346 | 0.045757 | 7.3633 | 0.44191 |  |
| casez_struct (N=5000000) | verilator | measured | 4.5933 | 0.0016354 | 0.026028 | 0.024392 | 0.00012466 | 3.8008 | 85.777 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0050779 | 0.0032874 | 3.0278 | 3.0245 | 0.0044742 | 7.6992 | 0.69177 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0060445 | 3.3666 | 3.3606 | 0.010826 | 36.926 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0049291 | 11.035 | 11.03 | 0.070189 | 28.359 | 0.30469 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0059974 | 0.0032683 | 17.242 | 17.239 | 0.15538 | 7.3984 | 0.19495 |  |
| comb_chain (N=3000000) | verilator | measured | 5.6897 | 0.0017054 | 0.25038 | 0.24868 | 0.0047855 | 3.8398 | 13.514 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0048516 | 0.0030114 | 6.7947 | 6.7917 | 0.32986 | 7.8008 | 0.49481 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0060603 | 3.9063 | 3.9002 | 0.017527 | 39.039 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0047981 | 4.4496 | 4.4448 | 0.01167 | 28.223 | 0.87749 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0059727 | 0.0034156 | 9.554 | 9.5505 | 0.065016 | 7.3711 | 0.40838 |  |
| dyn_queue (N=4000000) | verilator | measured | 4.757 | 0.0016287 | 0.093051 | 0.091422 | 0.0010267 | 3.8359 | 42.662 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0045726 | 0.0032992 | 8.0429 | 8.0396 | 0.163 | 7.9609 | 0.48513 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0052906 | 5.5935 | 5.5882 | 0.010426 | 37.066 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0053831 | 6.3824 | 6.377 | 0.02968 | 28.172 | 0.87631 |  |
| fork_join (N=4000000) | icarus | measured | 0.0057825 | 0.0032643 | 7.178 | 7.1748 | 0.036275 | 7.3555 | 0.77887 |  |
| fork_join (N=4000000) | verilator | measured | 5.7364 | 0.001705 | 1.222 | 1.2203 | 0.0080876 | 3.8516 | 4.5794 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0048174 | 0.002985 | 4.1749 | 4.1719 | 0.027028 | 7.7148 | 1.3395 |  |
| func_call (N=1500000) | latest | measured | — | 0.0051671 | 3.5234 | 3.5182 | 0.038165 | 37.051 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0047675 | 5.7484 | 5.7436 | 0.055088 | 28.184 | 0.61254 |  |
| func_call (N=1500000) | icarus | measured | 0.0052813 | 0.0032701 | 13.054 | 13.05 | 0.052431 | 7.3242 | 0.26958 |  |
| func_call (N=1500000) | verilator | measured | 4.9978 | 0.0016168 | 0.0073587 | 0.0057419 | 0.00013575 | 0.42188 | 612.72 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0047915 | 0.0030006 | 6.1441 | 6.1411 | 0.02256 | 7.7266 | 0.57289 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0061037 | 4.0932 | 4.0871 | 0.030974 | 39.004 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0058482 | 6.3049 | 6.2991 | 0.031875 | 28.27 | 0.64884 |  |
| gate_udp (N=400000) | icarus | measured | 0.0063826 | 0.003838 | 4.1184 | 4.1146 | 0.019522 | 7.4844 | 0.99331 |  |
| gate_udp (N=400000) | verilator | measured | 5.2179 | 0.00149 | 0.045181 | 0.043691 | 0.00045738 | 3.8516 | 93.546 | short incremental time; sensitive to timing noise |
| gate_udp (N=400000) | icarus_devel | measured | 0.0060203 | 0.0037764 | 4.0022 | 3.9984 | 0.0053745 | 7.8867 | 1.0222 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0070434 | 2.9441 | 2.937 | 0.029575 | 38.93 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0061992 | 5.7186 | 5.7124 | 0.079243 | 28.109 | 0.51414 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0061411 | 0.0035669 | 5.3288 | 5.3252 | 0.043869 | 7.4375 | 0.55153 |  |
| mem_rw (N=4000000) | verilator | measured | 5.0576 | 0.0015594 | 0.75679 | 0.75523 | 0.0057538 | 3.8516 | 3.8889 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0045281 | 0.0034293 | 2.2742 | 2.2707 | 0.02151 | 7.8086 | 1.2934 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0052234 | 0.060881 | 0.055657 | 0.00035814 | 112.75 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0047549 | 0.11917 | 0.11442 | 0.0048648 | 124.4 | 0.48644 |  |
| nba_burst (N=500000) | icarus | measured | 0.0056157 | 0.0028293 | 0.13635 | 0.13352 | 0.0010138 | 33.84 | 0.41686 |  |
| nba_burst (N=500000) | verilator | measured | 5.1036 | 0.0014155 | 0.0014386 | 2.3095e-05 | 4.3093e-05 | 0.48047 | 2409.9 | short incremental time; sensitive to timing noise; incremental time is close to observed dispersion |
| nba_burst (N=500000) | icarus_devel | measured | 0.048256 | 0.0025817 | 0.09448 | 0.091899 | 0.001399 | 34.152 | 0.60564 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0062682 | 10.523 | 10.517 | 0.092431 | 37.145 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0052663 | 28.578 | 28.573 | 0.13051 | 28.223 | 0.36807 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0049456 | 0.003472 | 28.017 | 28.014 | 0.41988 | 7.4648 | 0.37542 |  |
| nba_shift (N=1000000) | verilator | measured | 4.9128 | 0.0016579 | 0.22666 | 0.225 | 0.00041542 | 3.8203 | 46.74 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0046675 | 0.0035454 | 19.927 | 19.923 | 0.33352 | 7.8594 | 0.52786 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.0086021 | 4.8969 | 4.8883 | 0.011899 | 41.207 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0069658 | 8.85 | 8.8431 | 0.038221 | 30.188 | 0.55279 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0077412 | 0.0043925 | 7.016 | 7.0116 | 0.064023 | 7.793 | 0.69718 |  |
| proc_wait (N=1000000) | verilator | measured | 7.5094 | 0.0017259 | 2.3523 | 2.3505 | 0.0062866 | 3.9531 | 2.0797 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0063766 | 0.0042628 | 7.0909 | 7.0866 | 0.0098532 | 8.2539 | 0.6898 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0056677 | 2.8461 | 2.8404 | 0.040126 | 38.922 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0051191 | 4.7336 | 4.7285 | 0.092862 | 28.398 | 0.60071 |  |
| string_fmt (N=500000) | icarus | measured | 0.0095977 | 0.0032147 | 12.971 | 12.968 | 0.017783 | 7.4023 | 0.21904 |  |
| string_fmt (N=500000) | verilator | measured | 4.8206 | 0.0016312 | 0.12763 | 0.126 | 0.00027497 | 3.9297 | 22.544 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0042969 | 0.0032452 | 8.972 | 8.9688 | 0.11043 | 7.7734 | 0.3167 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0059668 | 1.925 | 1.919 | 0.0026897 | 37.082 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0046015 | 6.4596 | 6.455 | 0.035273 | 28.168 | 0.29729 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0051448 | 0.0032466 | 12.27 | 12.267 | 0.089933 | 7.293 | 0.15644 |  |
| wide_arith (N=1500000) | verilator | measured | 4.7029 | 0.0016696 | 0.085074 | 0.083405 | 0.00070617 | 3.8359 | 23.008 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0047865 | 0.0027454 | 1.5664 | 1.5637 | 0.026486 | 7.6602 | 1.2272 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0056555 | 0.75761 | 0.75196 | 0.0068212 | 37.02 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0047364 | 1.4107 | 1.406 | 0.021119 | 28.383 | 0.53483 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.005833 | 0.00319 | 2.6652 | 2.662 | 0.032201 | 7.3711 | 0.28248 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.004711 | 0.0031709 | 1.5322 | 1.5291 | 0.024917 | 7.7734 | 0.49177 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0060917 | 0.3503 | 0.34421 | 0.0045752 | 37.02 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0055003 | 0.63835 | 0.63285 | 0.0037254 | 28.367 | 0.5439 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0053127 | 0.0032756 | 0.46389 | 0.46061 | 0.0033328 | 7.4414 | 0.74728 |  |
| fifo_stream (N=200000) | verilator | measured | 5.2836 | 0.0016155 | 0.053938 | 0.052322 | 9.6549e-05 | 3.8516 | 6.5787 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0050362 | 0.0028708 | 0.31376 | 0.31089 | 0.0037325 | 7.7812 | 1.1072 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0062547 | 0.39066 | 0.3844 | 0.0026265 | 37.086 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0055897 | 0.61695 | 0.61136 | 0.014546 | 28.375 | 0.62876 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0051898 | 0.0032789 | 0.28348 | 0.28021 | 0.0051204 | 7.3984 | 1.3719 |  |
| uart_loopback (N=20000) | verilator | measured | 5.1967 | 0.0015814 | 0.063574 | 0.061993 | 0.00031479 | 3.8438 | 6.2008 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0071863 | 0.0031684 | 0.17739 | 0.17422 | 0.00038021 | 7.8008 | 2.2064 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0064471 | 0.8319 | 0.82545 | 0.008706 | 37.18 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0055763 | 1.7364 | 1.7308 | 0.03467 | 28.418 | 0.47691 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0066579 | 0.0035584 | 0.58664 | 0.58308 | 0.0071124 | 7.4648 | 1.4157 |  |
| bus_fabric (N=150000) | verilator | measured | 5.2029 | 0.0015442 | 0.065482 | 0.063938 | 0.00067036 | 3.8516 | 12.91 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0052982 | 0.0031471 | 0.47312 | 0.46997 | 0.0065809 | 7.8672 | 1.7564 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.010856 | 4.4771 | 4.4663 | 0.063351 | 43.117 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.010365 | 9.7254 | 9.715 | 0.093646 | 36.32 | 0.45973 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.012326 | 0.0091081 | 23.128 | 23.119 | 0.33133 | 8.2773 | 0.19318 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 5.2146 | 0.0016176 | 0.023063 | 0.021445 | 8.3142e-05 | 3.8438 | 208.27 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.009228 | 0.0083337 | 5.762 | 5.7537 | 0.040558 | 8.7109 | 0.77624 |  |
| event_fanout (N=50000) | latest | measured | — | 0.012116 | 1.7108 | 1.6987 | 0.024315 | 43.023 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.012184 | 2.4961 | 2.4839 | 0.035004 | 42.383 | 0.68388 |  |
| event_fanout (N=50000) | icarus | measured | 0.010836 | 0.0079534 | 2.8949 | 2.887 | 0.012902 | 9.1172 | 0.58841 |  |
| event_fanout (N=50000) | verilator | measured | 5.9626 | 0.001675 | 0.050448 | 0.048773 | 0.00057419 | 3.8359 | 34.829 | short incremental time; sensitive to timing noise |
| event_fanout (N=50000) | icarus_devel | measured | 0.010386 | 0.0070951 | 2.3852 | 2.3781 | 0.026456 | 9.3438 | 0.71431 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0051245 | 3.5528 | 3.5477 | 0.082069 | 36.984 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0045987 | 8.1456 | 8.141 | 0.0047892 | 28.316 | 0.43578 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0056393 | 0.0032522 | 20.664 | 20.661 | 0.1108 | 7.3359 | 0.17171 |  |
| word_boundary (N=4000000) | verilator | measured | 4.6885 | 0.0016335 | 0.036412 | 0.034778 | 0.00041794 | 3.8008 | 102.01 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.004981 | 0.0031855 | 5.1444 | 5.1412 | 0.033322 | 7.6953 | 0.69006 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0057609 | 0.10423 | 0.098468 | 0.0003098 | 36.918 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0044947 | 1.08 | 1.0755 | 0.004002 | 28.363 | 0.091554 |  |
| wide_divide (N=80000) | icarus | measured | 0.0051785 | 0.0030265 | 0.89733 | 0.8943 | 0.0058681 | 7.3125 | 0.11011 |  |
| wide_divide (N=80000) | verilator | measured | 4.5073 | 0.0015977 | 0.0078777 | 0.00628 | 0.00016047 | 0.46484 | 15.68 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0046262 | 0.0027631 | 0.49802 | 0.49526 | 0.0010754 | 7.7109 | 0.19882 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0065553 | 1.3815 | 1.375 | 0.0058795 | 36.938 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0047683 | 4.8503 | 4.8456 | 0.016443 | 28.164 | 0.28376 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0048639 | 0.0033029 | 6.9552 | 6.9519 | 0.0094591 | 7.3398 | 0.19778 |  |
| packed_slice (N=1500000) | verilator | measured | 4.5655 | 0.0017035 | 0.05053 | 0.048827 | 0.00067501 | 3.8008 | 28.16 | short incremental time; sensitive to timing noise |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0046582 | 0.0033612 | 2.3623 | 2.359 | 0.036008 | 7.7109 | 0.58286 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.036995 | 2.1394 | 2.1024 | 0.038736 | 44.789 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.043229 | 4.1408 | 4.0976 | 0.061473 | 42.391 | 0.51307 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0051455 | 0.023457 | 10.865 | 10.842 | 0.039531 | 7.8281 | 0.19392 |  |
| memory_scatter (N=5000000) | verilator | measured | 5.2434 | 0.0017495 | 0.009026 | 0.0072765 | 0.00015877 | 0.32031 | 288.92 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0049053 | 0.0124 | 4.5006 | 4.4882 | 0.036723 | 8.2188 | 0.46842 |  |
| clock_domains (N=20000) | latest | measured | — | 0.005546 | 0.10356 | 0.098016 | 0.0028836 | 36.832 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0044727 | 0.17624 | 0.17176 | 0.0016885 | 28.379 | 0.57065 |  |
| clock_domains (N=20000) | icarus | measured | 0.0048449 | 0.0030759 | 0.089836 | 0.086761 | 0.0041517 | 7.4141 | 1.1297 |  |
| clock_domains (N=20000) | verilator | measured | 5.3694 | 0.0015654 | 0.056323 | 0.054757 | 0.0011666 | 3.8203 | 1.79 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0043929 | 0.0029648 | 0.065761 | 0.062796 | 0.0025806 | 7.75 | 1.5609 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0056542 | 0.089855 | 0.0842 | 0.0018429 | 36.855 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0054845 | 0.13939 | 0.1339 | 0.00031577 | 28.371 | 0.62883 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0083706 | 0.003133 | 0.19708 | 0.19395 | 0.00042116 | 7.3359 | 0.43414 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0043996 | 0.0030009 | 0.16567 | 0.16267 | 0.0039103 | 7.6992 | 0.51763 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0059806 | 0.14238 | 0.1364 | 0.00094057 | 37.074 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0054907 | 0.28375 | 0.27826 | 0.0016166 | 28.398 | 0.49019 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0061947 | 0.0031792 | 0.37146 | 0.36828 | 0.0028447 | 7.4023 | 0.37038 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0056553 | 0.0030637 | 0.29581 | 0.29275 | 0.0025281 | 7.7695 | 0.46593 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.52505; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.53483; 1/1; fourstate_mix
- **icarus-common**: 0.39657; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.28248; 1/1; fourstate_mix
- **verilator-common**: 36.783; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.47428; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.54832; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.40274; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.3568; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 30.764; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.71627; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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
