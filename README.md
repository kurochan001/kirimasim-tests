# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-14 JST — 0.61085** (25/25; incomplete)

[Raw / 生データ](runs/actions-49249392913-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/49249392913/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-49249392913-1` — incomplete
2026-12-14T09:50:27.282367+00:00 → 2026-12-14T10:48:15.096881+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-49249392913-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/49249392913/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `5ddda73331a94cbeea6682d61d7535b7c9b3e55b` — kirimasim 0.6.1 (commit 5ddda73331a9), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261213-bbb60a4
- `icarus_devel`: `6cfd0f611d4e9fe33410484e80ccf9a2cf82b318` — Icarus Verilog version 14.0 (devel) (6cfd0f6)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0047537 | 2.8821 | 2.8774 | 0.010782 | 34.352 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0052715 | 5.8099 | 5.8046 | 0.036872 | 28.375 | 0.4957 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0060528 | 0.003414 | 6.3744 | 6.371 | 0.015593 | 7.3633 | 0.45164 |  |
| casez_struct (N=5000000) | verilator | measured | 5.3404 | 0.001624 | 0.025283 | 0.023659 | 5.2325e-05 | 3.8359 | 121.62 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0048039 | 0.0032562 | 6.0665 | 6.0633 | 0.028054 | 7.7461 | 0.47456 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0050969 | 4.8026 | 4.7975 | 0.0078108 | 34.277 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0051111 | 15.882 | 15.877 | 0.090801 | 28.363 | 0.30217 |  |
| comb_chain (N=3000000) | icarus | measured | 0.005677 | 0.0033923 | 20.935 | 20.931 | 0.071284 | 7.4375 | 0.2292 |  |
| comb_chain (N=3000000) | verilator | measured | 6.1633 | 0.0016373 | 0.35874 | 0.35711 | 0.00047354 | 3.8438 | 13.435 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0048284 | 0.0029001 | 12.896 | 12.893 | 0.02312 | 7.7461 | 0.3721 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0044888 | 5.2299 | 5.2254 | 0.0074702 | 36.285 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0046777 | 6.1493 | 6.1446 | 0.011953 | 28.059 | 0.8504 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0053109 | 0.003418 | 10.892 | 10.889 | 0.14748 | 7.3516 | 0.47989 |  |
| dyn_queue (N=4000000) | verilator | measured | 5.4565 | 0.0015984 | 0.12433 | 0.12274 | 0.0013909 | 3.8477 | 42.575 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0045398 | 0.0034028 | 10.389 | 10.386 | 0.094358 | 7.7852 | 0.50312 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0046575 | 6.889 | 6.8844 | 0.0058682 | 34.289 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0050777 | 8.3794 | 8.3744 | 0.043939 | 28.289 | 0.82208 |  |
| fork_join (N=4000000) | icarus | measured | 0.0055116 | 0.003251 | 9.7708 | 9.7675 | 0.030633 | 7.3828 | 0.70482 |  |
| fork_join (N=4000000) | verilator | measured | 6.2976 | 0.0016051 | 1.801 | 1.7994 | 0.0069432 | 3.8164 | 3.826 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0045279 | 0.0030078 | 7.2581 | 7.2551 | 0.074049 | 7.7148 | 0.94891 |  |
| func_call (N=1500000) | latest | measured | — | 0.0053807 | 5.1295 | 5.1241 | 0.011877 | 34.262 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.004523 | 8.1244 | 8.1199 | 0.014037 | 28.234 | 0.63106 |  |
| func_call (N=1500000) | icarus | measured | 0.0050493 | 0.0033975 | 16.841 | 16.838 | 0.10366 | 7.3516 | 0.30432 |  |
| func_call (N=1500000) | verilator | measured | 5.3382 | 0.0016227 | 0.0093609 | 0.0077383 | 0.00018206 | 0.55078 | 662.18 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0045313 | 0.0030245 | 12.35 | 12.347 | 0.075104 | 7.6719 | 0.415 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0069899 | 5.2189 | 5.2119 | 0.0066751 | 36.355 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0062456 | 8.8825 | 8.8763 | 0.096116 | 28.18 | 0.58718 |  |
| gate_udp (N=400000) | icarus | measured | 0.0066798 | 0.0045748 | 5.2613 | 5.2568 | 0.03274 | 7.5234 | 0.99148 |  |
| gate_udp (N=400000) | verilator | measured | 6.2426 | 0.0016069 | 0.063227 | 0.06162 | 0.00016079 | 3.8555 | 84.583 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0061943 | 0.0041613 | 4.9923 | 4.9882 | 0.024563 | 7.7734 | 1.0449 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0072455 | 4.236 | 4.2288 | 0.0044919 | 36.273 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0066621 | 8.2783 | 8.2716 | 0.057687 | 28.16 | 0.51123 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0058351 | 0.0038303 | 6.8769 | 6.8731 | 0.02983 | 7.4375 | 0.61526 |  |
| mem_rw (N=4000000) | verilator | measured | 6.291 | 0.0016406 | 1.0567 | 1.055 | 0.0019772 | 3.8555 | 4.0081 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0047949 | 0.0038536 | 4.9835 | 4.9796 | 0.04482 | 7.7227 | 0.84921 |  |
| nba_burst (N=500000) | latest | measured | — | 0.005226 | 0.087851 | 0.082625 | 0.00029339 | 110.22 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.004806 | 0.16835 | 0.16355 | 0.0030442 | 124.38 | 0.5052 |  |
| nba_burst (N=500000) | icarus | measured | 0.0054524 | 0.0028 | 0.19001 | 0.18721 | 0.0009212 | 33.801 | 0.44134 |  |
| nba_burst (N=500000) | verilator | incomparable | 6.1956 | 0.0015795 | 0.0014498 | — | 2.8963e-05 | 0.55078 | — | non-positive or non-finite incremental elapsed time |
| nba_burst (N=500000) | icarus_devel | measured | 0.0043876 | 0.0027656 | 0.18527 | 0.18251 | 0.00041893 | 34.117 | 0.45272 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.005327 | 15.495 | 15.49 | 0.047246 | 34.344 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0052595 | 40.51 | 40.505 | 0.20409 | 28.242 | 0.38242 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0068765 | 0.0037241 | 37.309 | 37.305 | 0.18453 | 7.4648 | 0.41523 |  |
| nba_shift (N=1000000) | verilator | measured | 6.4481 | 0.0016226 | 0.29788 | 0.29626 | 0.0024818 | 3.8555 | 52.286 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.005057 | 0.0037576 | 37.026 | 37.022 | 0.16324 | 7.8398 | 0.4184 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.0076021 | 6.9267 | 6.9191 | 0.017654 | 38.293 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0065827 | 12.943 | 12.936 | 0.063737 | 30.129 | 0.53485 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0076931 | 0.0048661 | 8.115 | 8.1101 | 0.0046549 | 7.832 | 0.85314 |  |
| proc_wait (N=1000000) | verilator | measured | 8.1391 | 0.0017165 | 3.0771 | 3.0754 | 0.0020808 | 3.9766 | 2.2498 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0062294 | 0.0043771 | 7.6855 | 7.6811 | 0.0040669 | 8.1797 | 0.90079 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0049809 | 3.8431 | 3.8382 | 0.0028532 | 36.281 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0051906 | 6.9596 | 6.9544 | 0.052265 | 28.246 | 0.55191 |  |
| string_fmt (N=500000) | icarus | measured | 0.0056759 | 0.0033825 | 16.353 | 16.349 | 0.11036 | 7.3906 | 0.23476 |  |
| string_fmt (N=500000) | verilator | measured | 5.3241 | 0.0016267 | 0.21304 | 0.21141 | 0.0038194 | 3.9258 | 18.155 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0044708 | 0.0033629 | 12.941 | 12.937 | 0.13187 | 7.6836 | 0.29667 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0048578 | 2.9388 | 2.934 | 0.17895 | 34.277 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0045557 | 7.6998 | 7.6952 | 0.016985 | 28.262 | 0.38127 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0053371 | 0.0033364 | 13.223 | 13.22 | 0.017337 | 7.3281 | 0.22193 |  |
| wide_arith (N=1500000) | verilator | measured | 5.3582 | 0.0016345 | 0.12341 | 0.12178 | 0.0003762 | 3.8398 | 24.093 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.004492 | 0.0029832 | 3.0718 | 3.0688 | 0.023903 | 7.6406 | 0.95607 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0048727 | 0.973 | 0.96812 | 0.0040599 | 34.422 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0046706 | 2.0731 | 2.0684 | 0.0028005 | 28.418 | 0.46804 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0060705 | 0.0034015 | 3.2894 | 3.286 | 0.003853 | 7.375 | 0.29462 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0047252 | 0.0034247 | 2.3836 | 2.3802 | 0.0011772 | 7.6289 | 0.40674 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0059028 | 0.46636 | 0.46046 | 0.00059069 | 34.285 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0056729 | 0.87267 | 0.867 | 0.0026246 | 28.355 | 0.53109 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0073437 | 0.0033671 | 0.59302 | 0.58965 | 0.0018875 | 7.4375 | 0.7809 |  |
| fifo_stream (N=200000) | verilator | measured | 6.2194 | 0.0015909 | 0.072422 | 0.070831 | 0.00019332 | 3.8203 | 6.5007 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0052491 | 0.002905 | 0.51722 | 0.51432 | 0.0026941 | 7.7656 | 0.89527 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0055039 | 0.48029 | 0.47479 | 0.0041082 | 34.488 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0053995 | 0.83761 | 0.83221 | 0.0054171 | 28.363 | 0.57051 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0068758 | 0.0034671 | 0.36568 | 0.36221 | 0.001671 | 7.4062 | 1.3108 |  |
| uart_loopback (N=20000) | verilator | measured | 6.1992 | 0.0015822 | 0.084624 | 0.083042 | 0.00063095 | 3.8164 | 5.7174 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0048471 | 0.0034568 | 0.30016 | 0.2967 | 0.00035097 | 7.75 | 1.6002 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0063667 | 1.073 | 1.0666 | 0.0020736 | 34.312 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0058538 | 2.4293 | 2.4235 | 0.0025741 | 28.387 | 0.44011 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0071877 | 0.0038574 | 0.78629 | 0.78244 | 0.0016809 | 7.4609 | 1.3632 |  |
| bus_fabric (N=150000) | verilator | measured | 6.2637 | 0.0015984 | 0.093513 | 0.091915 | 0.00032835 | 3.8203 | 11.604 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0055213 | 0.0034179 | 0.69383 | 0.69041 | 0.0007346 | 7.7734 | 1.5449 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.010121 | 5.9611 | 5.951 | 0.031141 | 40.348 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.010017 | 14.36 | 14.35 | 0.038141 | 36.297 | 0.41471 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.013502 | 0.011474 | 25.787 | 25.776 | 0.016564 | 8.3047 | 0.23088 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 6.2242 | 0.0016446 | 0.050518 | 0.048873 | 0.00016033 | 3.8164 | 121.76 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.010807 | 0.011411 | 8.769 | 8.7576 | 0.021462 | 8.6562 | 0.67952 |  |
| event_fanout (N=50000) | latest | measured | — | 0.013545 | 2.5976 | 2.5841 | 0.0046075 | 40.316 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.012237 | 3.8017 | 3.7895 | 0.015873 | 42.406 | 0.6819 |  |
| event_fanout (N=50000) | icarus | measured | 0.012226 | 0.0094349 | 3.4984 | 3.489 | 0.00058146 | 9.1172 | 0.74063 |  |
| event_fanout (N=50000) | verilator | measured | 6.6334 | 0.0016281 | 0.059763 | 0.058135 | 6.2981e-05 | 3.8359 | 44.449 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.011946 | 0.009112 | 3.0735 | 3.0644 | 0.014322 | 9.4492 | 0.84325 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0049104 | 4.9439 | 4.939 | 0.064191 | 34.215 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0044773 | 10.886 | 10.882 | 0.067902 | 28.207 | 0.45389 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0055771 | 0.0033398 | 23.318 | 23.315 | 0.067786 | 7.3008 | 0.21184 |  |
| word_boundary (N=4000000) | verilator | measured | 5.3779 | 0.0016289 | 0.038448 | 0.036819 | 6.4115e-05 | 3.8359 | 134.14 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0046843 | 0.0031714 | 9.2731 | 9.27 | 0.031482 | 7.7383 | 0.5328 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0054026 | 0.13978 | 0.13438 | 0.0010992 | 34.457 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0049868 | 1.2831 | 1.2781 | 0.00081177 | 28.363 | 0.10514 |  |
| wide_divide (N=80000) | icarus | measured | 0.0057932 | 0.0029818 | 1.0261 | 1.0231 | 0.0025176 | 7.3125 | 0.13134 |  |
| wide_divide (N=80000) | verilator | measured | 5.3574 | 0.0015907 | 0.0092605 | 0.0076698 | 6.9783e-05 | 0.49219 | 17.521 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0045191 | 0.0029078 | 0.58811 | 0.58521 | 0.0011293 | 7.6875 | 0.22963 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0051392 | 1.9604 | 1.9553 | 0.0036417 | 34.344 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0045655 | 6.1077 | 6.1032 | 0.0070576 | 28.125 | 0.32037 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0060275 | 0.0033172 | 8.5146 | 8.5113 | 0.097058 | 7.3398 | 0.22973 |  |
| packed_slice (N=1500000) | verilator | measured | 5.3807 | 0.0016667 | 0.086623 | 0.084956 | 0.0024323 | 3.8047 | 23.015 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0044395 | 0.0034118 | 3.5579 | 3.5545 | 0.010812 | 7.6602 | 0.5501 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.04777 | 2.8477 | 2.8 | 0.016768 | 44.289 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.054854 | 6.2863 | 6.2315 | 0.050362 | 42.328 | 0.44933 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0049867 | 0.026987 | 13.091 | 13.064 | 0.071642 | 7.8594 | 0.21433 |  |
| memory_scatter (N=5000000) | verilator | measured | 5.352 | 0.0017217 | 0.016291 | 0.01457 | 4.0938e-05 | 3.9297 | 192.18 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0045935 | 0.018542 | 8.1802 | 8.1617 | 0.050234 | 8.1719 | 0.34306 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0048095 | 0.13719 | 0.13238 | 0.00074559 | 34.262 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0049119 | 0.24543 | 0.24052 | 0.0040693 | 28.371 | 0.5504 |  |
| clock_domains (N=20000) | icarus | measured | 0.0053049 | 0.0033351 | 0.11435 | 0.11101 | 0.00028192 | 7.3789 | 1.1925 |  |
| clock_domains (N=20000) | verilator | measured | 6.2438 | 0.0015786 | 0.074344 | 0.072765 | 0.00014838 | 3.8516 | 1.8193 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0045884 | 0.0032101 | 0.10438 | 0.10117 | 0.00035989 | 7.7266 | 1.3085 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0056894 | 0.12929 | 0.1236 | 0.0012801 | 34.355 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0053699 | 0.18455 | 0.17918 | 0.00070975 | 28.375 | 0.6898 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0065388 | 0.0032744 | 0.25085 | 0.24757 | 0.0014382 | 7.3477 | 0.49925 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0046492 | 0.00287 | 0.2377 | 0.23483 | 0.0005891 | 7.668 | 0.52635 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0053804 | 0.18011 | 0.17473 | 0.00087212 | 34.258 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0054803 | 0.39738 | 0.3919 | 0.0067492 | 28.387 | 0.44586 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0057922 | 0.0034516 | 0.48646 | 0.48301 | 0.00059978 | 7.3945 | 0.36176 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0049716 | 0.0034388 | 0.48738 | 0.48394 | 0.0022436 | 7.6953 | 0.36106 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.52428; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.46804; 1/1; fourstate_mix
- **icarus-common**: 0.4402; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.29462; 1/1; fourstate_mix
- **verilator-common**: —; 11/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith — fixed comparison set incomplete or campaign invalid
- **expanded-regression-common**: 0.47013; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.52409; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.44737; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.37612; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: —; 21/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains — fixed comparison set incomplete or campaign invalid
- **daily-overall-icarus14**: 0.61085; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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
