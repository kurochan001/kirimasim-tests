# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-30 JST — 0.77051** (25/25; incomplete)

[Raw / 生データ](runs/actions-52653620032-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/52653620032/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-52653620032-1` — incomplete
2026-12-30T03:10:53.850618+00:00 → 2026-12-30T04:05:28.967972+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-52653620032-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/52653620032/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `b6266ce0efeab76d9b72bb57dc85636b1f67a782` — kirimasim 0.7.5 (commit b6266ce0efea), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261230-bbb60a4
- `icarus_devel`: `3d9bdcc7eea4dedaaf37d025f0d63acd8093d798` — Icarus Verilog version 14.0 (devel) (3d9bdcc)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0047957 | 2.7852 | 2.7804 | 0.040212 | 37.922 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0043603 | 5.8429 | 5.8385 | 0.0048062 | 28.543 | 0.47622 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0058967 | 0.003287 | 6.3635 | 6.3602 | 0.030522 | 7.3672 | 0.43716 |  |
| casez_struct (N=5000000) | verilator | measured | 5.2142 | 0.0016264 | 0.025109 | 0.023483 | 0.00016661 | 3.8008 | 118.4 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0046581 | 0.0031296 | 3.9219 | 3.9188 | 0.015602 | 7.6797 | 0.70951 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.005312 | 4.9939 | 4.9886 | 0.026853 | 37.812 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.004133 | 15.75 | 15.746 | 0.091932 | 28.418 | 0.31682 |  |
| comb_chain (N=3000000) | icarus | measured | 0.12179 | 0.003331 | 20.904 | 20.9 | 0.090092 | 7.4336 | 0.23868 |  |
| comb_chain (N=3000000) | verilator | measured | 6.0527 | 0.0015993 | 0.3571 | 0.3555 | 0.0012173 | 3.8125 | 14.033 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0046356 | 0.002894 | 8.7223 | 8.7194 | 0.028103 | 7.7617 | 0.57213 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0048239 | 5.0487 | 5.0438 | 0.0099644 | 40.203 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0041648 | 6.1202 | 6.116 | 0.023541 | 28.297 | 0.82469 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0057278 | 0.0033254 | 10.951 | 10.948 | 0.098616 | 7.3984 | 0.46072 |  |
| dyn_queue (N=4000000) | verilator | measured | 5.3785 | 0.0016154 | 0.12301 | 0.1214 | 7.7752e-05 | 3.8164 | 41.548 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0044527 | 0.0034051 | 9.3905 | 9.3871 | 0.11561 | 7.9414 | 0.53732 |  |
| fork_join (N=4000000) | latest | measured | — | 0.00481 | 7.374 | 7.3692 | 0.013451 | 38.082 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0040303 | 8.3888 | 8.3848 | 0.044041 | 28.418 | 0.87888 |  |
| fork_join (N=4000000) | icarus | measured | 0.0053293 | 0.0031598 | 9.7946 | 9.7914 | 0.027607 | 7.3906 | 0.75262 |  |
| fork_join (N=4000000) | verilator | measured | 6.1498 | 0.0016182 | 1.8158 | 1.8142 | 0.015109 | 3.8516 | 4.062 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0044997 | 0.0027981 | 5.5987 | 5.5959 | 0.068863 | 7.6992 | 1.3169 |  |
| func_call (N=1500000) | latest | measured | — | 0.0047735 | 3.451 | 3.4462 | 0.015508 | 38.055 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0047688 | 8.1895 | 8.1847 | 0.035455 | 28.531 | 0.42106 |  |
| func_call (N=1500000) | icarus | measured | 0.0060966 | 0.003244 | 16.72 | 16.716 | 0.014269 | 7.3789 | 0.20616 |  |
| func_call (N=1500000) | verilator | measured | 5.2399 | 0.0015894 | 0.0091411 | 0.0075517 | 0.00015063 | 0.55078 | 456.35 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0044831 | 0.0030194 | 8.324 | 8.321 | 0.021884 | 7.7578 | 0.41416 |  |
| gate_udp (N=400000) | latest | measured | — | 0.006455 | 5.4066 | 5.4001 | 0.01034 | 39.938 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0056449 | 8.8465 | 8.8409 | 0.020546 | 28.316 | 0.61081 |  |
| gate_udp (N=400000) | icarus | measured | 0.0064116 | 0.0045843 | 5.3062 | 5.3017 | 0.019666 | 7.457 | 1.0186 |  |
| gate_udp (N=400000) | verilator | measured | 6.071 | 0.001583 | 0.063527 | 0.061944 | 0.00052734 | 3.8203 | 87.178 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0061359 | 0.0040156 | 5.1413 | 5.1373 | 0.04516 | 7.793 | 1.0512 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0071011 | 4.3255 | 4.3184 | 0.019609 | 39.906 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0064887 | 8.2952 | 8.2887 | 0.033981 | 28.266 | 0.521 |  |
| mem_rw (N=4000000) | icarus | measured | 0.005037 | 0.0037428 | 6.8134 | 6.8097 | 0.041007 | 7.4336 | 0.63416 |  |
| mem_rw (N=4000000) | verilator | measured | 6.0828 | 0.001621 | 1.047 | 1.0453 | 0.0074061 | 3.8242 | 4.1311 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0044915 | 0.0037445 | 2.9277 | 2.9239 | 0.0078325 | 7.7617 | 1.4769 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0052177 | 0.090761 | 0.085543 | 0.0040789 | 113.62 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0039933 | 0.16539 | 0.1614 | 0.00057237 | 124.43 | 0.53001 |  |
| nba_burst (N=500000) | icarus | measured | 0.005333 | 0.0027797 | 0.19121 | 0.18843 | 0.0025961 | 33.816 | 0.45398 |  |
| nba_burst (N=500000) | verilator | incomparable | 6.0187 | 0.0015681 | 0.0014562 | — | 4.1853e-05 | 0.48828 | — | non-positive or non-finite incremental elapsed time |
| nba_burst (N=500000) | icarus_devel | measured | 0.0043952 | 0.0027684 | 0.12694 | 0.12417 | 7.5963e-05 | 34.113 | 0.68889 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0054814 | 15.393 | 15.388 | 0.056222 | 37.77 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0044952 | 40.128 | 40.123 | 0.22624 | 28.418 | 0.38351 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0060219 | 0.0036185 | 37.962 | 37.958 | 0.13081 | 7.5 | 0.40539 |  |
| nba_shift (N=1000000) | verilator | measured | 6.2395 | 0.0016324 | 0.2955 | 0.29387 | 3.1915e-05 | 3.8555 | 52.363 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.005063 | 0.0036896 | 25.273 | 25.269 | 0.38137 | 7.8125 | 0.60896 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.0069731 | 6.9686 | 6.9616 | 0.018366 | 42.105 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0064429 | 12.903 | 12.897 | 0.10267 | 30.344 | 0.53979 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0075685 | 0.0046371 | 8.0914 | 8.0868 | 0.041649 | 7.8008 | 0.86086 |  |
| proc_wait (N=1000000) | verilator | measured | 8.0203 | 0.0016854 | 3.0722 | 3.0705 | 0.012868 | 3.9492 | 2.2673 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0063569 | 0.0042093 | 7.8755 | 7.8713 | 0.033587 | 8.3047 | 0.88443 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0046084 | 3.8694 | 3.8648 | 0.034475 | 40.23 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0046165 | 7.0148 | 7.0102 | 0.033593 | 28.371 | 0.55131 |  |
| string_fmt (N=500000) | icarus | measured | 0.0049996 | 0.0032401 | 16.545 | 16.541 | 0.27199 | 7.3672 | 0.23365 |  |
| string_fmt (N=500000) | verilator | measured | 5.2104 | 0.0016135 | 0.21063 | 0.20902 | 0.0022052 | 3.9609 | 18.49 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0043737 | 0.0033209 | 11.71 | 11.707 | 0.070629 | 7.7227 | 0.33014 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0050447 | 2.7378 | 2.7328 | 0.051264 | 37.973 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0042451 | 7.6737 | 7.6695 | 0.0021695 | 28.332 | 0.35632 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0052549 | 0.0031687 | 13.176 | 13.173 | 0.019733 | 7.3555 | 0.20745 |  |
| wide_arith (N=1500000) | verilator | measured | 5.2554 | 0.0016127 | 0.12312 | 0.1215 | 0.00023607 | 3.8281 | 22.491 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0045265 | 0.0028877 | 2.234 | 2.2311 | 0.0081835 | 7.6719 | 1.2249 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0047904 | 0.96703 | 0.96223 | 0.0034461 | 37.867 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0043637 | 2.0961 | 2.0917 | 0.021827 | 28.605 | 0.46002 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0062733 | 0.0032424 | 3.3251 | 3.3219 | 0.048471 | 7.3398 | 0.28967 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0047977 | 0.0032894 | 1.9454 | 1.9421 | 0.0090232 | 7.7109 | 0.49545 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0057299 | 0.49246 | 0.48673 | 0.0015283 | 37.883 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0045131 | 0.87673 | 0.87221 | 0.0085936 | 28.535 | 0.55804 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0057564 | 0.0032644 | 0.59555 | 0.59229 | 0.0021709 | 7.4414 | 0.82177 |  |
| fifo_stream (N=200000) | verilator | measured | 6.0507 | 0.0015532 | 0.072509 | 0.070955 | 0.00030134 | 3.8438 | 6.8596 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0049643 | 0.0029036 | 0.40445 | 0.40155 | 0.00049874 | 7.7617 | 1.2121 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0057981 | 0.51688 | 0.51108 | 0.010387 | 38.133 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0045016 | 0.83539 | 0.83089 | 0.0038633 | 28.535 | 0.6151 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0063942 | 0.0033537 | 0.36572 | 0.36237 | 0.00028513 | 7.4414 | 1.4104 |  |
| uart_loopback (N=20000) | verilator | measured | 6.0386 | 0.0015678 | 0.085179 | 0.083612 | 0.00084847 | 3.8203 | 6.1125 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0049137 | 0.0034058 | 0.22213 | 0.21873 | 0.0005245 | 7.8125 | 2.3366 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0060218 | 1.1619 | 1.1558 | 0.011276 | 37.961 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.004945 | 2.4425 | 2.4375 | 0.0058654 | 28.484 | 0.47419 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0064252 | 0.0037498 | 0.79159 | 0.78784 | 0.0031641 | 7.5 | 1.4671 |  |
| bus_fabric (N=150000) | verilator | measured | 6.1051 | 0.0015941 | 0.093089 | 0.091495 | 0.00012322 | 3.8164 | 12.633 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0053476 | 0.0031989 | 0.63298 | 0.62978 | 0.0017133 | 7.8164 | 1.8353 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.011048 | 6.4145 | 6.4035 | 0.0060034 | 43.926 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.0094033 | 14.417 | 14.407 | 0.022796 | 36.305 | 0.44445 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.012297 | 0.011326 | 25.702 | 25.691 | 0.11975 | 8.3047 | 0.24925 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 6.1134 | 0.0016363 | 0.050265 | 0.048629 | 1.4157e-05 | 3.8516 | 131.68 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.010972 | 0.010889 | 7.5374 | 7.5265 | 0.029252 | 8.6641 | 0.85079 |  |
| event_fanout (N=50000) | latest | measured | — | 0.013146 | 2.5399 | 2.5268 | 0.016371 | 44.043 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.012425 | 3.7936 | 3.7812 | 0.01045 | 42.484 | 0.66826 |  |
| event_fanout (N=50000) | icarus | measured | 0.011992 | 0.0092006 | 3.4946 | 3.4854 | 0.014319 | 9.0781 | 0.72496 |  |
| event_fanout (N=50000) | verilator | measured | 6.4971 | 0.0015814 | 0.059691 | 0.058109 | 3.5093e-05 | 3.8359 | 43.483 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.01211 | 0.0087517 | 2.7881 | 2.7794 | 0.0058437 | 9.3438 | 0.90913 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0049222 | 5.0179 | 5.013 | 0.06134 | 37.789 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0040595 | 10.682 | 10.678 | 0.03895 | 28.418 | 0.46946 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0055942 | 0.0031734 | 23.363 | 23.359 | 0.034994 | 7.3359 | 0.2146 |  |
| word_boundary (N=4000000) | verilator | measured | 5.2527 | 0.0015649 | 0.038077 | 0.036512 | 4.5982e-05 | 3.8359 | 137.3 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.004504 | 0.0030503 | 6.5879 | 6.5848 | 0.089327 | 7.7383 | 0.76129 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0048396 | 0.14779 | 0.14295 | 0.0056647 | 37.668 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0043729 | 1.2786 | 1.2742 | 0.0092925 | 28.441 | 0.11219 |  |
| wide_divide (N=80000) | icarus | measured | 0.0054085 | 0.0028494 | 1.0264 | 1.0235 | 0.0029021 | 7.3477 | 0.13967 |  |
| wide_divide (N=80000) | verilator | measured | 5.2171 | 0.00158 | 0.009187 | 0.0076069 | 2.5297e-05 | 0.54688 | 18.793 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0044858 | 0.0026504 | 0.62352 | 0.62087 | 0.0016673 | 7.7227 | 0.23025 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0046333 | 1.9145 | 1.9099 | 0.0093862 | 37.73 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0045674 | 6.0904 | 6.0858 | 0.020146 | 28.309 | 0.31383 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0053592 | 0.0031994 | 8.4556 | 8.4524 | 0.22508 | 7.3398 | 0.22596 |  |
| packed_slice (N=1500000) | verilator | measured | 5.2372 | 0.0015966 | 0.086733 | 0.085136 | 0.00064767 | 3.8047 | 22.433 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0044052 | 0.0032717 | 2.8071 | 2.8038 | 0.0086888 | 7.6602 | 0.68118 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.042642 | 2.79 | 2.7474 | 0.010247 | 45.98 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.054043 | 6.2277 | 6.1736 | 0.023804 | 42.484 | 0.44502 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0047849 | 0.0266 | 13.055 | 13.028 | 0.029318 | 7.8594 | 0.21088 |  |
| memory_scatter (N=5000000) | verilator | measured | 5.1948 | 0.0017082 | 0.01613 | 0.014421 | 4.9214e-05 | 3.9297 | 190.51 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0045024 | 0.014963 | 5.8533 | 5.8383 | 0.025025 | 8.1797 | 0.47058 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0046656 | 0.14076 | 0.13609 | 0.0033913 | 37.816 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0041263 | 0.25113 | 0.24701 | 0.0040833 | 28.543 | 0.55097 |  |
| clock_domains (N=20000) | icarus | measured | 0.0054502 | 0.003153 | 0.11443 | 0.11128 | 0.00038417 | 7.4102 | 1.223 |  |
| clock_domains (N=20000) | verilator | measured | 6.1233 | 0.0015532 | 0.07479 | 0.073237 | 0.00073107 | 3.8516 | 1.8582 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0045399 | 0.0031927 | 0.07902 | 0.075827 | 0.00025943 | 7.7227 | 1.7948 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0056581 | 0.11819 | 0.11253 | 0.0021296 | 37.93 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0043892 | 0.18534 | 0.18095 | 0.0011062 | 28.547 | 0.62189 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0063221 | 0.0032123 | 0.25035 | 0.24713 | 0.0017698 | 7.3516 | 0.45535 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0044749 | 0.0027067 | 0.20748 | 0.20477 | 0.00023088 | 7.6641 | 0.54955 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0057606 | 0.18054 | 0.17478 | 0.0011544 | 37.934 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0044435 | 0.3932 | 0.38875 | 0.0032127 | 28.543 | 0.4496 |  |
| resolved_bus (N=50000) | icarus | measured | 0.005184 | 0.0033459 | 0.48628 | 0.48293 | 0.00039362 | 7.375 | 0.36192 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0047557 | 0.0033833 | 0.36534 | 0.36196 | 0.0013447 | 7.7578 | 0.48288 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.51084; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.46002; 1/1; fourstate_mix
- **icarus-common**: 0.42725; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.28967; 1/1; fourstate_mix
- **verilator-common**: —; 11/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith — fixed comparison set incomplete or campaign invalid
- **expanded-regression-common**: 0.47026; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.50478; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.44659; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.36276; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: —; 21/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains — fixed comparison set incomplete or campaign invalid
- **daily-overall-icarus14**: 0.77051; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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

8 runs; 2026-12-02T17:20:20.036833+00:00 → 2026-12-29T05:18:43.197105+00:00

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
