# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2027-01-02 JST — 0.68814** (25/25; complete)

[Raw / 生データ](runs/actions-53227892799-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/53227892799/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-53227892799-1` — complete
2027-01-02T02:16:11.513757+00:00 → 2027-01-02T03:06:19.005698+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-53227892799-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/53227892799/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `cd0e5b533eec2fd082a2f1d857e7b1ff392b3110` — kirimasim 0.7.6 (commit cd0e5b533eec), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20270101-bbb60a4
- `icarus_devel`: `3d9bdcc7eea4dedaaf37d025f0d63acd8093d798` — Icarus Verilog version 14.0 (devel) (3d9bdcc)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0054867 | 2.4216 | 2.4161 | 0.001245 | 37.996 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0052133 | 5.1696 | 5.1644 | 0.0094499 | 28.355 | 0.46784 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0046244 | 0.0027828 | 5.5174 | 5.5146 | 0.0087042 | 7.3945 | 0.43813 |  |
| casez_struct (N=5000000) | verilator | measured | 4.84 | 0.0013206 | 0.029662 | 0.028341 | 5.1404e-05 | 3.8008 | 85.251 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0038969 | 0.0025215 | 3.526 | 3.5235 | 0.020316 | 7.6523 | 0.68572 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0063398 | 4.2118 | 4.2055 | 0.0065622 | 37.945 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0050107 | 13.51 | 13.505 | 0.030101 | 28.387 | 0.3114 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0040732 | 0.0027428 | 19.404 | 19.401 | 0.017311 | 7.3906 | 0.21677 |  |
| comb_chain (N=3000000) | verilator | measured | 5.5313 | 0.0012798 | 0.32309 | 0.32181 | 0.0002267 | 3.8477 | 13.068 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0038422 | 0.0024606 | 8.0685 | 8.0661 | 0.0041949 | 7.7617 | 0.52138 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0051706 | 4.1702 | 4.165 | 0.0075077 | 40.27 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0051415 | 5.5481 | 5.543 | 0.0043021 | 28.113 | 0.7514 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0038292 | 0.0027773 | 10.348 | 10.345 | 0.0049564 | 7.3672 | 0.4026 |  |
| dyn_queue (N=4000000) | verilator | measured | 4.8157 | 0.0013496 | 0.10434 | 0.10299 | 0.00066827 | 3.8203 | 40.441 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0036318 | 0.0026696 | 8.7635 | 8.7608 | 0.0082101 | 7.8477 | 0.47541 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0058218 | 6.2089 | 6.2031 | 0.011776 | 38.27 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.005021 | 6.9703 | 6.9653 | 0.012143 | 28.211 | 0.89057 |  |
| fork_join (N=4000000) | icarus | measured | 0.0039921 | 0.0026571 | 8.9662 | 8.9635 | 0.0064849 | 7.3867 | 0.69204 |  |
| fork_join (N=4000000) | verilator | measured | 5.5944 | 0.0013167 | 1.7649 | 1.7636 | 0.0023456 | 3.8203 | 3.5174 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0035484 | 0.0024046 | 5.409 | 5.4066 | 0.0041915 | 7.668 | 1.1473 |  |
| func_call (N=1500000) | latest | measured | — | 0.005531 | 2.8611 | 2.8555 | 0.023384 | 37.945 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0050902 | 6.7424 | 6.7374 | 0.0035763 | 28.137 | 0.42384 |  |
| func_call (N=1500000) | icarus | measured | 0.0043576 | 0.0027138 | 15.212 | 15.21 | 0.049789 | 7.3516 | 0.18774 |  |
| func_call (N=1500000) | verilator | measured | 4.8176 | 0.0013166 | 0.0083362 | 0.0070196 | 4.0003e-05 | 0.31641 | 406.79 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.003681 | 0.0025013 | 7.6283 | 7.6258 | 0.02753 | 7.6719 | 0.37446 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0072546 | 5.1644 | 5.1572 | 0.0083073 | 39.902 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.006376 | 7.6445 | 7.6381 | 0.017866 | 28.184 | 0.67519 |  |
| gate_udp (N=400000) | icarus | measured | 0.0051293 | 0.0035667 | 4.917 | 4.9134 | 0.014381 | 7.4961 | 1.0496 |  |
| gate_udp (N=400000) | verilator | measured | 5.4964 | 0.0012892 | 0.063777 | 0.062488 | 0.00016443 | 3.8438 | 82.531 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0048468 | 0.0034392 | 4.6383 | 4.6349 | 0.0032316 | 7.8086 | 1.1127 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0073648 | 3.7112 | 3.7038 | 0.012453 | 39.895 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0070629 | 7.3186 | 7.3115 | 0.027293 | 28.285 | 0.50657 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0047752 | 0.003248 | 6.136 | 6.1328 | 0.002126 | 7.4023 | 0.60393 |  |
| mem_rw (N=4000000) | verilator | measured | 5.7302 | 0.001406 | 0.98576 | 0.98435 | 0.0032439 | 3.8203 | 3.7627 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0039903 | 0.0031609 | 2.6596 | 2.6564 | 0.016992 | 7.7812 | 1.3943 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0055908 | 0.080062 | 0.074472 | 0.00097791 | 113.52 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0048767 | 0.15488 | 0.15 | 0.00065819 | 124.4 | 0.49648 |  |
| nba_burst (N=500000) | icarus | measured | 0.0052393 | 0.0024378 | 0.17122 | 0.16878 | 0.0011504 | 33.848 | 0.44124 |  |
| nba_burst (N=500000) | verilator | measured | 5.7184 | 0.0013214 | 0.001401 | 7.9604e-05 | 1.592e-05 | 0.31641 | 935.53 | short incremental time; sensitive to timing noise; incremental time is close to observed dispersion |
| nba_burst (N=500000) | icarus_devel | measured | 0.0037579 | 0.002336 | 0.12261 | 0.12028 | 0.00049937 | 34.148 | 0.61916 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0062465 | 12.822 | 12.816 | 0.07304 | 38.082 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0060245 | 35.467 | 35.461 | 0.19485 | 28.238 | 0.36142 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0046924 | 0.0030543 | 34.654 | 34.651 | 0.072026 | 7.4961 | 0.36986 |  |
| nba_shift (N=1000000) | verilator | measured | 5.8353 | 0.0013329 | 0.28705 | 0.28572 | 0.0011054 | 3.8164 | 44.856 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0044487 | 0.0030209 | 26.011 | 26.008 | 0.06734 | 7.8164 | 0.49277 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.0082616 | 5.734 | 5.7257 | 0.0059115 | 41.949 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0078015 | 10.443 | 10.435 | 0.022856 | 30.078 | 0.54869 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0064364 | 0.0037747 | 8.6468 | 8.643 | 0.023375 | 7.832 | 0.66247 |  |
| proc_wait (N=1000000) | verilator | measured | 7.5604 | 0.0013719 | 2.9336 | 2.9322 | 0.0071122 | 3.9531 | 1.9527 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0053688 | 0.0034519 | 8.2973 | 8.2938 | 0.010391 | 8.1914 | 0.69036 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0052686 | 3.2548 | 3.2496 | 0.0093674 | 40.07 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0051005 | 5.8428 | 5.8377 | 0.027194 | 28.266 | 0.55665 |  |
| string_fmt (N=500000) | icarus | measured | 0.0056591 | 0.0027773 | 15.037 | 15.034 | 0.03783 | 7.4062 | 0.21615 |  |
| string_fmt (N=500000) | verilator | measured | 4.9319 | 0.0012978 | 0.2008 | 0.1995 | 0.00024159 | 3.9414 | 16.288 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.004061 | 0.0026455 | 10.279 | 10.276 | 0.023482 | 7.7227 | 0.31623 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0058073 | 2.3916 | 2.3858 | 0.037554 | 37.77 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0054502 | 7.135 | 7.1296 | 0.0068852 | 28.137 | 0.33463 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0047098 | 0.0026576 | 14.616 | 14.614 | 0.027935 | 7.332 | 0.16326 |  |
| wide_arith (N=1500000) | verilator | measured | 4.7347 | 0.0013269 | 0.12018 | 0.11886 | 0.00046936 | 3.8359 | 20.073 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0035601 | 0.0024675 | 2.0808 | 2.0784 | 0.0075252 | 7.6445 | 1.1479 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0060132 | 0.86264 | 0.85663 | 0.0024784 | 37.969 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0051245 | 1.7421 | 1.737 | 0.0047229 | 28.395 | 0.49317 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0047426 | 0.0027448 | 3.196 | 3.1932 | 0.0035106 | 7.3789 | 0.26827 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0039397 | 0.0027854 | 1.8938 | 1.891 | 0.0036715 | 7.7383 | 0.45301 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0064376 | 0.41279 | 0.40635 | 0.00059598 | 38.023 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0056327 | 0.77541 | 0.76978 | 0.00053623 | 28.395 | 0.52788 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0041935 | 0.0027369 | 0.55782 | 0.55509 | 0.00074359 | 7.4414 | 0.73205 |  |
| fifo_stream (N=200000) | verilator | measured | 5.5976 | 0.0013133 | 0.063507 | 0.062194 | 6.8964e-05 | 3.8281 | 6.5336 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0042793 | 0.0026328 | 0.38477 | 0.38214 | 0.00082593 | 7.7461 | 1.0634 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0067544 | 0.41693 | 0.41018 | 0.003599 | 38.449 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0055288 | 0.71434 | 0.70881 | 0.0026125 | 28.371 | 0.57868 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0043516 | 0.0028232 | 0.3354 | 0.33257 | 0.00073447 | 7.4375 | 1.2333 |  |
| uart_loopback (N=20000) | verilator | measured | 5.5629 | 0.0013139 | 0.074004 | 0.07269 | 0.00027052 | 3.8555 | 5.6428 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0040469 | 0.0027017 | 0.21722 | 0.21452 | 0.0020065 | 7.7578 | 1.9121 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.006736 | 0.96253 | 0.95579 | 0.0030876 | 37.906 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0058844 | 2.1563 | 2.1504 | 0.0068928 | 28.422 | 0.44447 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0045628 | 0.0029961 | 0.73348 | 0.73048 | 0.0027557 | 7.457 | 1.3084 |  |
| bus_fabric (N=150000) | verilator | measured | 5.6278 | 0.0013096 | 0.081734 | 0.080425 | 0.0004214 | 3.8242 | 11.884 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0044702 | 0.0029122 | 0.58685 | 0.58394 | 0.00069091 | 7.8203 | 1.6368 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.012531 | 5.4777 | 5.4652 | 0.018944 | 43.82 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.01213 | 11.336 | 11.324 | 0.014955 | 36.168 | 0.48263 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.0096011 | 0.0090962 | 26.035 | 26.026 | 0.037155 | 8.2891 | 0.20999 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 5.5497 | 0.0013349 | 0.026987 | 0.025652 | 0.00022778 | 3.8516 | 213.05 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.0085834 | 0.0084877 | 6.9757 | 6.9672 | 0.0069587 | 8.6719 | 0.78442 |  |
| event_fanout (N=50000) | latest | measured | — | 0.012509 | 1.938 | 1.9255 | 0.0042029 | 43.902 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.012937 | 2.9 | 2.8871 | 0.0017563 | 42.395 | 0.66692 |  |
| event_fanout (N=50000) | icarus | measured | 0.009983 | 0.0073967 | 3.4612 | 3.4538 | 0.0071117 | 9.1172 | 0.55749 |  |
| event_fanout (N=50000) | verilator | measured | 6.1829 | 0.0013533 | 0.055097 | 0.053744 | 0.0001809 | 3.8398 | 35.827 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.01039 | 0.0067948 | 2.6512 | 2.6445 | 0.0054481 | 9.3516 | 0.72812 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0060859 | 4.2314 | 4.2254 | 0.017428 | 37.867 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0051138 | 10.28 | 10.275 | 0.046954 | 28.234 | 0.41122 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0039809 | 0.0027547 | 23.964 | 23.962 | 0.020375 | 7.3125 | 0.17634 |  |
| word_boundary (N=4000000) | verilator | measured | 4.967 | 0.0013196 | 0.037907 | 0.036587 | 4.9266e-05 | 3.8086 | 115.49 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0039845 | 0.0026239 | 6.3001 | 6.2974 | 0.049612 | 7.6484 | 0.67096 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0059616 | 0.12507 | 0.11911 | 0.0019198 | 37.84 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0051232 | 1.16 | 1.1548 | 0.0044443 | 28.383 | 0.10314 |  |
| wide_divide (N=80000) | icarus | measured | 0.0042206 | 0.0024274 | 1.0699 | 1.0675 | 0.0011097 | 7.3086 | 0.11158 |  |
| wide_divide (N=80000) | verilator | measured | 4.8556 | 0.0013695 | 0.009516 | 0.0081465 | 3.1304e-05 | 0.31641 | 14.621 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0038666 | 0.0024784 | 0.58375 | 0.58127 | 0.0011497 | 7.7188 | 0.20491 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0058564 | 1.6371 | 1.6312 | 0.019769 | 37.656 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0050983 | 6.127 | 6.1219 | 0.014007 | 28.223 | 0.26646 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0039699 | 0.0027213 | 8.893 | 8.8903 | 0.012926 | 7.3203 | 0.18348 |  |
| packed_slice (N=1500000) | verilator | measured | 4.7988 | 0.0013001 | 0.092812 | 0.091512 | 0.00028449 | 3.8359 | 17.825 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0037632 | 0.0026058 | 2.8225 | 2.8199 | 0.0048121 | 7.6719 | 0.57846 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.038403 | 2.4477 | 2.4093 | 0.0056639 | 45.758 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.051822 | 5.1583 | 5.1065 | 0.0088601 | 42.316 | 0.4718 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0040784 | 0.026026 | 12.345 | 12.319 | 0.0065809 | 7.8359 | 0.19557 |  |
| memory_scatter (N=5000000) | verilator | measured | 4.8245 | 0.0014046 | 0.008419 | 0.0070144 | 6.5508e-05 | 0.32031 | 343.48 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0037866 | 0.013862 | 5.4386 | 5.4247 | 0.013493 | 8.1797 | 0.44413 |  |
| clock_domains (N=20000) | latest | measured | — | 0.005487 | 0.12301 | 0.11753 | 0.00055936 | 37.715 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0052824 | 0.21487 | 0.20959 | 0.0024454 | 28.352 | 0.56075 |  |
| clock_domains (N=20000) | icarus | measured | 0.004058 | 0.0026959 | 0.10821 | 0.10551 | 0.00016226 | 7.4062 | 1.1139 |  |
| clock_domains (N=20000) | verilator | measured | 5.5921 | 0.0012736 | 0.073276 | 0.072003 | 0.00012858 | 3.8516 | 1.6323 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0037402 | 0.0025067 | 0.077447 | 0.07494 | 0.00049889 | 7.7891 | 1.5683 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0065183 | 0.10236 | 0.095843 | 0.0019824 | 37.809 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.00541 | 0.17188 | 0.16647 | 0.0007886 | 28.383 | 0.57574 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0044551 | 0.0027339 | 0.24079 | 0.23806 | 0.00072537 | 7.3438 | 0.40261 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.003768 | 0.0025939 | 0.19883 | 0.19624 | 0.00010388 | 7.6602 | 0.48841 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0053469 | 0.16498 | 0.15963 | 0.00076189 | 37.93 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0054419 | 0.34554 | 0.34009 | 0.0012663 | 28.41 | 0.46938 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0044125 | 0.0029089 | 0.47343 | 0.47052 | 0.00022729 | 7.4062 | 0.33927 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0040655 | 0.0028744 | 0.37105 | 0.36817 | 0.00019364 | 7.7461 | 0.43358 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.5025; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.49317; 1/1; fourstate_mix
- **icarus-common**: 0.38902; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.26827; 1/1; fourstate_mix
- **verilator-common**: 30.023; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.45755; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.5108; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.39463; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.33215; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 26.974; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.68814; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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

10 runs; 2026-12-02T17:20:20.036833+00:00 → 2027-01-02T02:16:11.513757+00:00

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

- [actions-53227892799-1](runs/actions-53227892799-1.json): complete — `cd0e5b533eec`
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
