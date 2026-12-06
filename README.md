# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-06 JST — 0.61346** (25/25; complete)

[Raw / 生データ](runs/actions-47594389838-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/47594389838/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-47594389838-1` — complete
2026-12-06T02:58:55.157986+00:00 → 2026-12-06T04:14:39.238755+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-47594389838-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/47594389838/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `1a5838e35997801c0d354eeab84224d0d1867f4e` — kirimasim 0.5.0 (commit 1a5838e35997), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261204-bbb60a4
- `icarus_devel`: `8e9401fb2a2f40f8a2195f68ed4b7e7d10ffa782` — Icarus Verilog version 14.0 (devel) (8e9401f)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0070045 | 3.6294 | 3.6224 | 0.021207 | 33.836 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0067131 | 7.6931 | 7.6864 | 0.051592 | 28.348 | 0.47127 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0075042 | 0.0040272 | 8.4202 | 8.4162 | 0.015047 | 7.3125 | 0.4304 |  |
| casez_struct (N=5000000) | verilator | measured | 7.0798 | 0.0018579 | 0.031482 | 0.029624 | 9.2924e-05 | 3.9102 | 122.28 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0055164 | 0.004094 | 8.1543 | 8.1502 | 0.089868 | 7.5586 | 0.44445 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0066545 | 6.4654 | 6.4588 | 0.10673 | 34.035 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0058318 | 22.328 | 22.322 | 0.34066 | 28.371 | 0.28935 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0070047 | 0.0041057 | 26.399 | 26.395 | 0.095043 | 7.375 | 0.24469 |  |
| comb_chain (N=3000000) | verilator | measured | 8.6369 | 0.0018378 | 0.46613 | 0.4643 | 0.0052224 | 3.7148 | 13.911 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.005516 | 0.0038274 | 17.385 | 17.381 | 0.090413 | 7.5859 | 0.37159 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.006077 | 6.6183 | 6.6122 | 0.039203 | 35.973 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0053107 | 8.7331 | 8.7278 | 0.035456 | 28.246 | 0.7576 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0057313 | 0.0038986 | 13.935 | 13.931 | 0.033839 | 7.3359 | 0.47463 |  |
| dyn_queue (N=4000000) | verilator | measured | 6.8996 | 0.0017738 | 0.16565 | 0.16387 | 0.00045162 | 3.6875 | 40.349 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0052191 | 0.0038535 | 13.193 | 13.19 | 0.12358 | 7.6172 | 0.50132 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0059653 | 9.4539 | 9.4479 | 0.032041 | 34.035 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.005233 | 11.731 | 11.726 | 0.069874 | 28.332 | 0.80574 |  |
| fork_join (N=4000000) | icarus | measured | 0.0072671 | 0.0038079 | 12.707 | 12.703 | 0.031212 | 7.3008 | 0.74373 |  |
| fork_join (N=4000000) | verilator | measured | 8.305 | 0.0017753 | 2.4438 | 2.4421 | 0.027923 | 3.6914 | 3.8688 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0051277 | 0.0033373 | 9.7741 | 9.7708 | 0.032317 | 7.5156 | 0.96696 |  |
| func_call (N=1500000) | latest | measured | — | 0.0058161 | 7.1388 | 7.133 | 0.0073239 | 33.902 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0052038 | 11.073 | 11.067 | 0.027575 | 28.289 | 0.6445 |  |
| func_call (N=1500000) | icarus | measured | 0.0066713 | 0.0039233 | 20.949 | 20.945 | 0.068291 | 7.2852 | 0.34056 |  |
| func_call (N=1500000) | verilator | measured | 7.0118 | 0.0017283 | 0.011432 | 0.0097037 | 0.00013773 | 3.7148 | 735.08 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0053201 | 0.0038758 | 16.125 | 16.121 | 0.014668 | 7.5508 | 0.44246 |  |
| gate_udp (N=400000) | latest | measured | — | 0.008939 | 6.3737 | 6.3648 | 0.024398 | 36.023 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0070359 | 12.918 | 12.911 | 0.042334 | 28.395 | 0.49297 |  |
| gate_udp (N=400000) | icarus | measured | 0.007968 | 0.0055498 | 6.4135 | 6.408 | 0.039819 | 7.4141 | 0.99326 |  |
| gate_udp (N=400000) | verilator | measured | 8.3918 | 0.0018255 | 0.090316 | 0.088491 | 0.00039068 | 3.6914 | 71.926 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0074046 | 0.0051523 | 6.1639 | 6.1588 | 0.023218 | 7.6094 | 1.0334 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0082971 | 5.3913 | 5.383 | 0.00095518 | 35.969 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.007601 | 11.526 | 11.518 | 0.13369 | 28.363 | 0.46735 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0063788 | 0.0045377 | 8.6702 | 8.6657 | 0.022933 | 7.3359 | 0.62119 |  |
| mem_rw (N=4000000) | verilator | measured | 8.2564 | 0.0017904 | 1.3498 | 1.348 | 0.0027411 | 3.7227 | 3.9934 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0053492 | 0.0044541 | 6.8565 | 6.8521 | 0.014255 | 7.5781 | 0.7856 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0057526 | 0.11239 | 0.10664 | 0.000483 | 109.79 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0052097 | 0.22281 | 0.2176 | 0.003314 | 124.39 | 0.49006 |  |
| nba_burst (N=500000) | icarus | measured | 0.0069724 | 0.0036226 | 0.24259 | 0.23897 | 0.0038038 | 33.781 | 0.44624 |  |
| nba_burst (N=500000) | verilator | measured | 8.3251 | 0.0018468 | 0.0024079 | 0.00056113 | 3.4243e-05 | 0.56641 | 190.04 | short incremental time; sensitive to timing noise |
| nba_burst (N=500000) | icarus_devel | measured | 0.0053259 | 0.0034569 | 0.24294 | 0.23949 | 0.001578 | 34.023 | 0.44528 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0077741 | 19.745 | 19.737 | 0.054883 | 36.031 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0067007 | 54.917 | 54.91 | 0.29897 | 28.312 | 0.35945 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0079964 | 0.0044672 | 50.15 | 50.146 | 0.14005 | 7.4375 | 0.3936 |  |
| nba_shift (N=1000000) | verilator | measured | 8.6413 | 0.0018549 | 0.41748 | 0.41563 | 0.00018359 | 3.6992 | 47.488 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0059883 | 0.0044682 | 47.551 | 47.546 | 0.15712 | 7.6172 | 0.41512 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.011562 | 9.5206 | 9.5091 | 0.18086 | 37.969 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0088826 | 19.58 | 19.572 | 0.25535 | 30.184 | 0.48586 |  |
| proc_wait (N=1000000) | icarus | measured | 0.010019 | 0.0056171 | 10.237 | 10.232 | 0.05551 | 7.7383 | 0.92937 |  |
| proc_wait (N=1000000) | verilator | measured | 10.826 | 0.0018419 | 4.1061 | 4.1042 | 0.0092364 | 3.8594 | 2.3169 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0076321 | 0.0054785 | 8.9157 | 8.9102 | 0.015085 | 8.0938 | 1.0672 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0063857 | 5.0597 | 5.0533 | 0.015221 | 35.84 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0057975 | 9.1105 | 9.1047 | 0.053495 | 28.242 | 0.55502 |  |
| string_fmt (N=500000) | icarus | measured | 0.0069831 | 0.0039741 | 20.309 | 20.305 | 0.033279 | 7.3398 | 0.24887 |  |
| string_fmt (N=500000) | verilator | measured | 7.0898 | 0.001825 | 0.28498 | 0.28316 | 0.00067348 | 3.832 | 17.846 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0051632 | 0.0038907 | 17.1 | 17.097 | 0.07608 | 7.7031 | 0.29557 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0061245 | 3.6275 | 3.6214 | 0.013454 | 33.875 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0060712 | 9.4639 | 9.4578 | 0.013294 | 28.184 | 0.3829 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0067161 | 0.0039113 | 16.062 | 16.058 | 0.028462 | 7.2734 | 0.22552 |  |
| wide_arith (N=1500000) | verilator | measured | 7.2446 | 0.0017872 | 0.14502 | 0.14323 | 7.8945e-05 | 3.707 | 25.283 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0056727 | 0.0036477 | 4.3775 | 4.3739 | 0.020814 | 7.5195 | 0.82796 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0066822 | 1.2667 | 1.26 | 0.0034583 | 33.996 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0055899 | 2.7371 | 2.7315 | 0.013867 | 28.371 | 0.46128 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0066971 | 0.0039916 | 4.2035 | 4.1995 | 0.018356 | 7.3438 | 0.30003 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0055381 | 0.0039016 | 3.1491 | 3.1452 | 0.011183 | 7.6484 | 0.4006 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0074064 | 0.61325 | 0.60584 | 0.0067603 | 34.035 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0056716 | 1.2453 | 1.2396 | 0.028167 | 28.371 | 0.48873 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0074118 | 0.00408 | 0.76259 | 0.75851 | 0.0045087 | 7.3789 | 0.79873 |  |
| fifo_stream (N=200000) | verilator | measured | 8.2485 | 0.0018428 | 0.097237 | 0.095394 | 0.00083788 | 3.6953 | 6.351 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.005889 | 0.0038014 | 0.6916 | 0.6878 | 0.0056221 | 7.5703 | 0.88085 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0078237 | 0.62997 | 0.62215 | 0.012501 | 34.031 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0074011 | 1.1715 | 1.1641 | 0.011919 | 28.379 | 0.53446 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0072846 | 0.0041355 | 0.49171 | 0.48758 | 0.0014412 | 7.3359 | 1.276 |  |
| uart_loopback (N=20000) | verilator | measured | 8.467 | 0.0018254 | 0.11068 | 0.10886 | 0.00039603 | 3.7266 | 5.7153 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0058522 | 0.0041663 | 0.42221 | 0.41804 | 0.0019723 | 7.5625 | 1.4882 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0085693 | 1.3999 | 1.3913 | 0.0036517 | 33.973 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0076389 | 3.4582 | 3.4505 | 0.05313 | 28.316 | 0.40322 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0068012 | 0.004751 | 1.0559 | 1.0512 | 0.014991 | 7.4297 | 1.3236 |  |
| bus_fabric (N=150000) | verilator | measured | 8.4247 | 0.0018009 | 0.12679 | 0.12499 | 0.0012243 | 3.6953 | 11.132 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0068709 | 0.0043389 | 0.94885 | 0.94451 | 0.0012645 | 7.625 | 1.4731 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.017182 | 8.2758 | 8.2587 | 0.041772 | 42.129 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.0153 | 20.682 | 20.666 | 0.040368 | 36.273 | 0.39962 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.016139 | 0.01353 | 31.338 | 31.324 | 0.07397 | 8.2461 | 0.26365 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 8.4015 | 0.0018549 | 0.063633 | 0.061778 | 6.0644e-05 | 3.7266 | 133.68 |  |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.013797 | 0.01316 | 11.334 | 11.321 | 0.032602 | 8.4766 | 0.72952 |  |
| event_fanout (N=50000) | latest | measured | — | 0.025934 | 4.0585 | 4.0325 | 0.063559 | 41.973 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.016199 | 5.3049 | 5.2887 | 0.059891 | 42.316 | 0.76247 |  |
| event_fanout (N=50000) | icarus | measured | 0.016667 | 0.011497 | 4.3353 | 4.3238 | 0.010379 | 9.0508 | 0.93263 |  |
| event_fanout (N=50000) | verilator | measured | 8.9081 | 0.00184 | 0.093005 | 0.091165 | 0.00075723 | 3.7461 | 44.233 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.014711 | 0.011407 | 3.991 | 3.9795 | 0.01471 | 9.3203 | 1.0133 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0063134 | 6.64 | 6.6337 | 0.017242 | 33.906 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0057574 | 13.795 | 13.789 | 0.091026 | 28.117 | 0.48107 |  |
| word_boundary (N=4000000) | icarus | measured | 0.010226 | 0.003984 | 28.442 | 28.438 | 0.025894 | 7.2734 | 0.23327 |  |
| word_boundary (N=4000000) | verilator | measured | 7.2388 | 0.0018754 | 0.076387 | 0.074512 | 1.1669e-05 | 3.707 | 89.029 |  |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0056845 | 0.0038628 | 12.556 | 12.552 | 0.032544 | 7.5508 | 0.52849 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0066521 | 0.1921 | 0.18545 | 0.0022758 | 33.871 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.005613 | 1.5788 | 1.5732 | 0.0086322 | 28.324 | 0.11788 |  |
| wide_divide (N=80000) | icarus | measured | 0.0065481 | 0.0039431 | 1.2724 | 1.2684 | 0.011239 | 7.293 | 0.1462 |  |
| wide_divide (N=80000) | verilator | measured | 7.4509 | 0.0018505 | 0.012915 | 0.011064 | 0.0001652 | 3.7031 | 16.762 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0057443 | 0.0038046 | 0.74136 | 0.73756 | 0.0049299 | 7.5352 | 0.25144 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0060271 | 2.5452 | 2.5392 | 0.020139 | 33.871 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.005388 | 7.8296 | 7.8242 | 0.0013386 | 28.25 | 0.32453 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0061963 | 0.003894 | 10.63 | 10.626 | 0.16137 | 7.2773 | 0.23897 |  |
| packed_slice (N=1500000) | verilator | measured | 7.2634 | 0.0018494 | 0.10459 | 0.10274 | 0.00020612 | 3.7109 | 24.714 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0053013 | 0.0038971 | 4.6948 | 4.6909 | 0.011071 | 7.5547 | 0.54131 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.062105 | 3.5939 | 3.5318 | 0.0060899 | 43.875 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.071534 | 8.2575 | 8.186 | 0.025599 | 42.324 | 0.43144 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0056159 | 0.034112 | 16.132 | 16.097 | 0.061907 | 7.793 | 0.2194 |  |
| memory_scatter (N=5000000) | verilator | measured | 7.1846 | 0.0020065 | 0.01876 | 0.016753 | 0.00011313 | 3.832 | 210.81 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0056941 | 0.02368 | 10.303 | 10.28 | 0.038029 | 8.1094 | 0.34357 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0057597 | 0.1868 | 0.18104 | 0.0023082 | 33.832 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0052976 | 0.35434 | 0.34904 | 0.0051254 | 28.363 | 0.51869 |  |
| clock_domains (N=20000) | icarus | measured | 0.0072782 | 0.0038286 | 0.15509 | 0.15126 | 0.00018548 | 7.3047 | 1.1969 |  |
| clock_domains (N=20000) | verilator | measured | 8.4137 | 0.0018373 | 0.10289 | 0.10105 | 0.00057626 | 3.6953 | 1.7916 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0052536 | 0.0036889 | 0.15219 | 0.1485 | 0.00080258 | 7.5664 | 1.2192 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0070222 | 0.17413 | 0.16711 | 0.0023765 | 33.824 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0057246 | 0.24858 | 0.24286 | 0.0021525 | 28.379 | 0.68807 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0086856 | 0.0038606 | 0.32665 | 0.32279 | 0.0029315 | 7.2852 | 0.51769 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0055705 | 0.0036427 | 0.31354 | 0.3099 | 0.001668 | 7.5352 | 0.53923 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0075753 | 0.24435 | 0.23677 | 0.00054285 | 33.965 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0058239 | 0.54254 | 0.53672 | 0.0057496 | 28.371 | 0.44114 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0077853 | 0.0040723 | 0.62457 | 0.6205 | 0.00080996 | 7.3438 | 0.38158 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0055685 | 0.0040398 | 0.62086 | 0.61682 | 0.0029578 | 7.5664 | 0.38385 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.49657; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.46128; 1/1; fourstate_mix
- **icarus-common**: 0.4514; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.30003; 1/1; fourstate_mix
- **verilator-common**: 29.988; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.45484; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.51927; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.46607; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.38989; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 26.318; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.61346; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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
