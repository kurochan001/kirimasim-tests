# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-05 JST — 0.53924** (25/25; complete)

[Raw / 生データ](runs/actions-47467595691-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/47467595691/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-47467595691-1` — complete
2026-12-05T03:22:48.548697+00:00 → 2026-12-05T04:34:03.743995+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-47467595691-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/47467595691/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `81e6e9f21cc4fdb9d38b002caf77dd7bef47d37d` — kirimasim 0.4.1 (commit 81e6e9f21cc4), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261204-bbb60a4
- `icarus_devel`: `9044170643d9a6dbc9c3f3a6aaaa717b8ac1e6a9` — Icarus Verilog version 14.0 (devel) (9044170)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0068934 | 3.2533 | 3.2464 | 0.0090724 | 33.281 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0070217 | 7.0681 | 7.0611 | 0.011227 | 28.363 | 0.45976 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0064812 | 0.0033975 | 7.4198 | 7.4164 | 0.013099 | 7.3945 | 0.43773 |  |
| casez_struct (N=5000000) | verilator | measured | 6.3161 | 0.0014841 | 0.038641 | 0.037157 | 2.3929e-05 | 3.7422 | 87.371 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0071339 | 0.0032856 | 7.17 | 7.1667 | 0.0097006 | 7.6602 | 0.45298 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0075456 | 5.2812 | 5.2736 | 0.0083137 | 33.293 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0060889 | 18.822 | 18.816 | 0.12179 | 28.316 | 0.28028 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0057093 | 0.0034128 | 26.273 | 26.269 | 0.040532 | 7.4023 | 0.20075 |  |
| comb_chain (N=3000000) | verilator | measured | 7.3916 | 0.0015444 | 0.50525 | 0.50371 | 0.0045256 | 3.75 | 10.47 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0051515 | 0.0030684 | 15.911 | 15.908 | 0.042374 | 7.7422 | 0.33151 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0068183 | 5.7448 | 5.738 | 0.0058986 | 35.461 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0068404 | 7.9195 | 7.9127 | 0.02171 | 28.207 | 0.72517 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0055349 | 0.0035336 | 14.333 | 14.33 | 0.01262 | 7.3906 | 0.40042 |  |
| dyn_queue (N=4000000) | verilator | measured | 6.5062 | 0.0015321 | 0.14964 | 0.1481 | 0.00025273 | 3.7812 | 38.743 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0049217 | 0.0034388 | 13.526 | 13.523 | 0.00478 | 7.7656 | 0.42433 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0075861 | 7.3738 | 7.3662 | 0.0079877 | 33.383 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0064731 | 9.735 | 9.7285 | 0.13712 | 28.23 | 0.75717 |  |
| fork_join (N=4000000) | icarus | measured | 0.006593 | 0.0033877 | 12.106 | 12.102 | 0.02266 | 7.3555 | 0.60865 |  |
| fork_join (N=4000000) | verilator | measured | 7.6147 | 0.0015603 | 2.6772 | 2.6756 | 0.0071649 | 3.7891 | 2.7531 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0049175 | 0.0032104 | 9.2812 | 9.2779 | 0.0085904 | 7.6836 | 0.79394 |  |
| func_call (N=1500000) | latest | measured | — | 0.00675 | 6.0603 | 6.0535 | 0.0040626 | 33.309 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0064422 | 9.4521 | 9.4457 | 0.0017198 | 28.277 | 0.64088 |  |
| func_call (N=1500000) | icarus | measured | 0.0069245 | 0.0034588 | 20.575 | 20.571 | 0.027427 | 7.3203 | 0.29427 |  |
| func_call (N=1500000) | verilator | measured | 6.3844 | 0.0015262 | 0.0099736 | 0.0084474 | 7.518e-06 | 0.57812 | 716.61 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0049108 | 0.0033136 | 14.241 | 14.237 | 0.037156 | 7.6133 | 0.42519 |  |
| gate_udp (N=400000) | latest | measured | — | 0.01063 | 6.352 | 6.3413 | 0.0069328 | 35.168 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0076064 | 10.647 | 10.639 | 0.023995 | 28.316 | 0.59602 |  |
| gate_udp (N=400000) | icarus | measured | 0.0087228 | 0.0049547 | 6.4239 | 6.4189 | 0.020652 | 7.4883 | 0.98791 |  |
| gate_udp (N=400000) | verilator | measured | 7.6188 | 0.0015219 | 0.093247 | 0.091725 | 0.00035797 | 3.7891 | 69.134 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.006732 | 0.0046679 | 5.96 | 5.9553 | 0.0051006 | 7.7266 | 1.0648 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0097517 | 4.4126 | 4.4029 | 0.0038098 | 35.473 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0095049 | 10.154 | 10.144 | 0.011715 | 28.234 | 0.43402 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0065996 | 0.0040795 | 8.3058 | 8.3017 | 0.064856 | 7.4375 | 0.53036 |  |
| mem_rw (N=4000000) | verilator | measured | 7.6638 | 0.0015668 | 1.5032 | 1.5017 | 0.006077 | 3.793 | 2.932 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.1424 | 0.0040473 | 6.1289 | 6.1249 | 0.0078635 | 7.7383 | 0.71885 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0072775 | 0.10583 | 0.098553 | 0.00056331 | 109.19 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0063475 | 0.22883 | 0.22248 | 0.0020624 | 124.41 | 0.44298 |  |
| nba_burst (N=500000) | icarus | measured | 0.0068011 | 0.0031979 | 0.2413 | 0.2381 | 0.00058231 | 33.836 | 0.41391 |  |
| nba_burst (N=500000) | verilator | measured | 7.6499 | 0.0015313 | 0.0019319 | 0.00040062 | 0.00011692 | 0.58203 | 246 | short incremental time; sensitive to timing noise; incremental time is close to observed dispersion |
| nba_burst (N=500000) | icarus_devel | measured | 0.014212 | 0.003174 | 0.24459 | 0.24142 | 0.00053927 | 34.141 | 0.40823 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0083608 | 15.934 | 15.925 | 0.014034 | 35.277 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.007439 | 47.309 | 47.302 | 0.093345 | 28.129 | 0.33667 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0067684 | 0.0037766 | 50.377 | 50.373 | 0.034667 | 7.4648 | 0.31615 |  |
| nba_shift (N=1000000) | verilator | measured | 7.7991 | 0.0015588 | 0.43399 | 0.43243 | 0.00042149 | 3.7617 | 36.827 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0058938 | 0.0038143 | 49.18 | 49.176 | 0.028212 | 7.8008 | 0.32384 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.013314 | 7.4037 | 7.3904 | 0.023594 | 37.246 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.010872 | 13.98 | 13.969 | 0.027602 | 30.141 | 0.52906 |  |
| proc_wait (N=1000000) | icarus | measured | 0.010086 | 0.0049326 | 11.436 | 11.431 | 0.025285 | 7.8008 | 0.64651 |  |
| proc_wait (N=1000000) | verilator | measured | 10.025 | 0.00163 | 4.1829 | 4.1813 | 0.012184 | 3.8828 | 1.7675 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0069911 | 0.0047233 | 10.675 | 10.67 | 0.037517 | 8.1992 | 0.6926 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0066409 | 4.4193 | 4.4126 | 0.0026563 | 35.324 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0069723 | 8.1633 | 8.1563 | 0.031021 | 28.207 | 0.54101 |  |
| string_fmt (N=500000) | icarus | measured | 0.0071278 | 0.0033497 | 19.697 | 19.694 | 0.036325 | 7.4062 | 0.22406 |  |
| string_fmt (N=500000) | verilator | measured | 6.2856 | 0.0015545 | 0.27463 | 0.27307 | 0.00024992 | 3.9023 | 16.159 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0049155 | 0.0033649 | 17.011 | 17.008 | 0.047472 | 7.7305 | 0.25944 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0072872 | 3.2491 | 3.2418 | 0.020574 | 33.223 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0064728 | 9.3284 | 9.3219 | 0.14355 | 28.148 | 0.34776 |  |
| wide_arith (N=1500000) | icarus | measured | 0.006284 | 0.0032855 | 19.123 | 19.12 | 0.02368 | 7.3164 | 0.16955 |  |
| wide_arith (N=1500000) | verilator | measured | 6.4984 | 0.0015405 | 0.16169 | 0.16015 | 0.00031134 | 3.7656 | 20.242 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0052934 | 0.0028554 | 3.7388 | 3.7359 | 0.017136 | 7.6367 | 0.86774 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0068959 | 1.0867 | 1.0798 | 0.0043051 | 33.523 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0064603 | 2.4642 | 2.4577 | 0.0035672 | 28.391 | 0.43935 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0074416 | 0.0033529 | 4.1871 | 4.1838 | 0.0092522 | 7.3516 | 0.25809 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.005035 | 0.0033466 | 3.0318 | 3.0285 | 0.0017489 | 7.6484 | 0.35655 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0084573 | 0.49855 | 0.49009 | 0.0035948 | 33.297 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0064125 | 1.0717 | 1.0653 | 0.0025093 | 28.41 | 0.46003 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0072549 | 0.0033762 | 0.73148 | 0.7281 | 0.0039093 | 7.4453 | 0.67311 |  |
| fifo_stream (N=200000) | verilator | measured | 7.3022 | 0.001488 | 0.099051 | 0.097563 | 5.8857e-05 | 3.793 | 5.0233 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0057648 | 0.002937 | 0.6602 | 0.65726 | 0.005398 | 7.75 | 0.74565 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0076119 | 0.49168 | 0.48406 | 0.0017748 | 33.414 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.007518 | 0.97155 | 0.96403 | 0.0049293 | 28.391 | 0.50213 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0075156 | 0.0035518 | 0.479 | 0.47545 | 0.0006948 | 7.4023 | 1.0181 |  |
| uart_loopback (N=20000) | verilator | measured | 7.3288 | 0.0014815 | 0.11403 | 0.11255 | 0.0014799 | 3.7891 | 4.301 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0052689 | 0.0033883 | 0.39738 | 0.39399 | 0.00056035 | 7.7383 | 1.2286 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0091688 | 1.1537 | 1.1445 | 0.0072916 | 33.234 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0072621 | 2.9322 | 2.9249 | 0.014845 | 28.402 | 0.39129 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0062056 | 0.0039021 | 0.98507 | 0.98117 | 0.0041008 | 7.5 | 1.1665 |  |
| bus_fabric (N=150000) | verilator | measured | 7.2961 | 0.0014709 | 0.1275 | 0.12603 | 0.0011867 | 3.7852 | 9.0814 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0059435 | 0.0034745 | 0.87137 | 0.8679 | 0.0042197 | 7.7695 | 1.3187 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.018541 | 6.386 | 6.3675 | 0.012887 | 41.422 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.013026 | 15.609 | 15.596 | 0.055442 | 36.285 | 0.40827 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.013072 | 0.012395 | 34.932 | 34.92 | 0.16234 | 8.3438 | 0.18234 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 7.3151 | 0.0015259 | 0.035915 | 0.03439 | 0.00017475 | 3.7891 | 185.16 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.011699 | 0.011374 | 11.404 | 11.393 | 0.11278 | 8.5859 | 0.5589 |  |
| event_fanout (N=50000) | latest | measured | — | 0.025581 | 3.2001 | 3.1745 | 0.0061827 | 41.301 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.01682 | 3.8367 | 3.8198 | 0.015594 | 42.398 | 0.83105 |  |
| event_fanout (N=50000) | icarus | measured | 0.014174 | 0.009755 | 4.419 | 4.4093 | 0.016933 | 9.1172 | 0.71996 |  |
| event_fanout (N=50000) | verilator | measured | 7.7198 | 0.0015018 | 0.081684 | 0.080182 | 0.00060628 | 3.8047 | 39.591 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.012927 | 0.0093113 | 4.0295 | 4.0202 | 0.031696 | 9.4023 | 0.78964 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.006488 | 5.8189 | 5.8124 | 0.018588 | 33.238 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0064641 | 13.366 | 13.36 | 0.05367 | 28.285 | 0.43508 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0058299 | 0.0033604 | 30.86 | 30.856 | 0.024382 | 7.3359 | 0.18837 |  |
| word_boundary (N=4000000) | verilator | measured | 6.3687 | 0.0015172 | 0.049168 | 0.04765 | 5.7662e-05 | 3.7734 | 121.98 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0051455 | 0.0032715 | 11.662 | 11.659 | 0.0099501 | 7.668 | 0.49854 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0069761 | 0.17229 | 0.16532 | 0.00063803 | 33.332 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0065943 | 1.5323 | 1.5257 | 0.004838 | 28.344 | 0.10836 |  |
| wide_divide (N=80000) | icarus | measured | 0.006074 | 0.0032205 | 1.3679 | 1.3647 | 0.0021512 | 7.3438 | 0.12114 |  |
| wide_divide (N=80000) | verilator | measured | 6.4453 | 0.0015106 | 0.012498 | 0.010987 | 0.00023399 | 3.7383 | 15.047 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0050112 | 0.0030101 | 0.71669 | 0.71368 | 0.0010561 | 7.6602 | 0.23164 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0069091 | 2.29 | 2.2831 | 0.0061379 | 33.316 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.006669 | 8.1539 | 8.1472 | 0.021263 | 28.086 | 0.28023 |  |
| packed_slice (N=1500000) | icarus | measured | 0.00777 | 0.0033341 | 11.204 | 11.201 | 0.012304 | 7.3398 | 0.20384 |  |
| packed_slice (N=1500000) | verilator | measured | 6.4798 | 0.0015076 | 0.10603 | 0.10453 | 0.00011623 | 3.7734 | 21.843 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0052518 | 0.0032798 | 4.5612 | 4.5579 | 0.0037079 | 7.6523 | 0.50092 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.05723 | 3.201 | 3.1438 | 0.014767 | 43.215 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.06671 | 7.3569 | 7.2902 | 0.0096189 | 42.359 | 0.43123 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0050342 | 0.03533 | 16.439 | 16.403 | 0.026099 | 7.8594 | 0.19165 |  |
| memory_scatter (N=5000000) | verilator | measured | 6.3799 | 0.0016307 | 0.016776 | 0.015145 | 9.3479e-05 | 3.8711 | 207.57 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0050115 | 0.023172 | 9.8021 | 9.779 | 0.035624 | 8.1797 | 0.32148 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0062408 | 0.14443 | 0.13819 | 0.0018836 | 33.402 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.006465 | 0.30133 | 0.29487 | 0.003821 | 28.379 | 0.46866 |  |
| clock_domains (N=20000) | icarus | measured | 0.0065162 | 0.0032956 | 0.14879 | 0.1455 | 0.00036554 | 7.3672 | 0.94978 |  |
| clock_domains (N=20000) | verilator | measured | 7.417 | 0.0015391 | 0.10616 | 0.10462 | 0.00011518 | 3.7891 | 1.3209 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0048069 | 0.0033054 | 0.14442 | 0.14112 | 0.00053667 | 7.7188 | 0.97926 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0073855 | 0.16477 | 0.15739 | 0.0069783 | 33.484 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0070848 | 0.23311 | 0.22603 | 0.004027 | 28.418 | 0.69634 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0073727 | 0.0033617 | 0.3206 | 0.31724 | 0.0014431 | 7.3477 | 0.49612 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0052974 | 0.0030322 | 0.30473 | 0.30169 | 0.00019683 | 7.6094 | 0.52169 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0070075 | 0.21784 | 0.21083 | 0.0032985 | 33.383 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0068209 | 0.47487 | 0.46804 | 0.0011987 | 28.395 | 0.45046 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0072327 | 0.0035562 | 0.66263 | 0.65907 | 0.00039852 | 7.3828 | 0.3199 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0055061 | 0.0035257 | 0.65948 | 0.65596 | 0.0022569 | 7.6445 | 0.32141 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.48612; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.43935; 1/1; fourstate_mix
- **icarus-common**: 0.38502; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.25809; 1/1; fourstate_mix
- **verilator-common**: 25.461; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.43991; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.51653; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.38882; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.34471; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 23.27; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.53924; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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

### `8f4839db651e1977`

2 runs; 2026-12-04T00:09:42.214387+00:00 → 2026-12-05T03:22:48.548697+00:00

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

- [actions-47467595691-1](runs/actions-47467595691-1.json): complete — `81e6e9f21cc4`
- [actions-47197219982-1](runs/actions-47197219982-1.json): complete — `d9d771544d55`
### `d0f825234d648217`

1 runs; 2026-12-02T17:20:20.036833+00:00 → 2026-12-02T17:20:20.036833+00:00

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
