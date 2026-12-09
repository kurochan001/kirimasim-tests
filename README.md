# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-09 JST — 0.58012** (25/25; complete)

[Raw / 生データ](runs/actions-48231194945-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/48231194945/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-48231194945-1` — complete
2026-12-09T05:48:17.519946+00:00 → 2026-12-09T06:40:41.549982+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-48231194945-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/48231194945/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `2fc029a533d976659e21723bc151cedffeb0163f` — kirimasim 0.6.1 (commit 2fc029a533d9), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261209-bbb60a4
- `icarus_devel`: `469c53b1e83fe1522a1bef264c57b4b3d0063d65` — Icarus Verilog version 14.0 (devel) (469c53b)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0058912 | 2.507 | 2.5011 | 0.0025817 | 34.465 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0053401 | 5.117 | 5.1117 | 0.063773 | 28.531 | 0.48929 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0046662 | 0.002805 | 5.5023 | 5.4995 | 0.0045553 | 7.3906 | 0.45479 |  |
| casez_struct (N=5000000) | verilator | measured | 5.0057 | 0.0013631 | 0.029738 | 0.028375 | 0.00024829 | 3.8008 | 88.143 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0039788 | 0.0026835 | 4.9764 | 4.9738 | 0.0097886 | 7.6211 | 0.50286 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0059633 | 4.0581 | 4.0521 | 0.015048 | 34.328 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0053116 | 13.554 | 13.549 | 0.052709 | 28.539 | 0.29907 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0042198 | 0.0028255 | 19.562 | 19.56 | 0.024875 | 7.4062 | 0.20717 |  |
| comb_chain (N=3000000) | verilator | measured | 5.7132 | 0.0013291 | 0.32679 | 0.32546 | 0.0018313 | 3.8125 | 12.45 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0039603 | 0.0025601 | 10.796 | 10.793 | 0.0028404 | 7.668 | 0.37543 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.006018 | 4.4048 | 4.3988 | 0.011694 | 36.473 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0047967 | 5.5848 | 5.58 | 0.0041035 | 28.402 | 0.78831 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0037427 | 0.002757 | 10.397 | 10.394 | 0.0040504 | 7.3945 | 0.42318 |  |
| dyn_queue (N=4000000) | verilator | measured | 4.9397 | 0.0013415 | 0.10548 | 0.10413 | 0.00046924 | 3.8164 | 42.241 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.003822 | 0.0026908 | 9.5522 | 9.5495 | 0.019152 | 7.7617 | 0.46063 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0053232 | 5.7579 | 5.7526 | 0.0056796 | 34.414 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0048307 | 7.0381 | 7.0333 | 0.048498 | 28.406 | 0.81791 |  |
| fork_join (N=4000000) | icarus | measured | 0.0043948 | 0.0025784 | 9.044 | 9.0414 | 0.023911 | 7.3867 | 0.63625 |  |
| fork_join (N=4000000) | verilator | measured | 5.7086 | 0.0012979 | 1.7703 | 1.769 | 0.0026544 | 3.8516 | 3.2518 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0036179 | 0.0023186 | 6.675 | 6.6726 | 0.0088709 | 7.5859 | 0.86212 |  |
| func_call (N=1500000) | latest | measured | — | 0.0050832 | 4.4077 | 4.4026 | 0.0046265 | 34.395 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0053418 | 6.7527 | 6.7474 | 0.012739 | 28.387 | 0.65249 |  |
| func_call (N=1500000) | icarus | measured | 0.0040403 | 0.0027277 | 15.279 | 15.276 | 0.023118 | 7.3242 | 0.28821 |  |
| func_call (N=1500000) | verilator | measured | 4.8294 | 0.0013062 | 0.0082611 | 0.0069549 | 0.00022255 | 0.3125 | 633.02 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0036979 | 0.0025239 | 10.76 | 10.758 | 0.016677 | 7.582 | 0.40925 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0089724 | 4.9131 | 4.9041 | 0.0084877 | 36.48 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0059741 | 7.7097 | 7.7037 | 0.0076441 | 28.305 | 0.6366 |  |
| gate_udp (N=400000) | icarus | measured | 0.006412 | 0.0036884 | 4.9432 | 4.9395 | 0.011719 | 7.4609 | 0.99284 |  |
| gate_udp (N=400000) | verilator | measured | 5.5458 | 0.0012991 | 0.063299 | 0.062 | 0.00019408 | 3.8516 | 79.099 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0049321 | 0.0035169 | 4.5498 | 4.5463 | 0.0015426 | 7.7539 | 1.0787 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0076513 | 3.5569 | 3.5492 | 0.0037353 | 36.371 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0067912 | 7.3311 | 7.3243 | 0.014248 | 28.422 | 0.48458 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0038073 | 0.0031867 | 6.1061 | 6.1029 | 0.0086808 | 7.4336 | 0.58157 |  |
| mem_rw (N=4000000) | verilator | measured | 5.5637 | 0.0013421 | 0.98366 | 0.98232 | 0.0014 | 3.8555 | 3.6131 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0038581 | 0.0031289 | 4.1724 | 4.1693 | 0.0017375 | 7.668 | 0.85128 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0056157 | 0.082199 | 0.076584 | 0.00091943 | 110.39 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0047025 | 0.16004 | 0.15534 | 0.0055463 | 124.49 | 0.49302 |  |
| nba_burst (N=500000) | icarus | measured | 0.004353 | 0.0023301 | 0.17083 | 0.1685 | 0.0002081 | 33.855 | 0.4545 |  |
| nba_burst (N=500000) | verilator | measured | 5.5248 | 0.0012923 | 0.0013677 | 7.5401e-05 | 3.765e-05 | 0.31641 | 1015.7 | short incremental time; sensitive to timing noise; incremental time is close to observed dispersion |
| nba_burst (N=500000) | icarus_devel | measured | 0.0034217 | 0.0023053 | 0.16718 | 0.16487 | 0.00033586 | 34.094 | 0.4645 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0070578 | 12.257 | 12.25 | 0.031974 | 36.594 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0055052 | 36.088 | 36.082 | 0.13572 | 28.387 | 0.33951 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0058445 | 0.0030654 | 34.708 | 34.705 | 0.061588 | 7.5 | 0.35298 |  |
| nba_shift (N=1000000) | verilator | measured | 5.7672 | 0.0013328 | 0.28456 | 0.28323 | 0.00087507 | 3.8477 | 43.252 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.004124 | 0.0029976 | 33.901 | 33.898 | 0.023852 | 7.7305 | 0.36138 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.0097512 | 5.6783 | 5.6685 | 0.007977 | 38.492 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0078661 | 10.499 | 10.491 | 0.023669 | 30.332 | 0.54034 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0063962 | 0.0037815 | 8.6761 | 8.6723 | 0.0098988 | 7.8359 | 0.65364 |  |
| proc_wait (N=1000000) | verilator | measured | 7.5189 | 0.0013798 | 2.9529 | 2.9516 | 0.010988 | 3.9648 | 1.9205 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0051425 | 0.0035162 | 8.0954 | 8.0919 | 0.010259 | 8.1562 | 0.70052 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0054207 | 3.3344 | 3.329 | 0.0047511 | 36.336 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0049034 | 5.8719 | 5.867 | 0.0013432 | 28.398 | 0.5674 |  |
| string_fmt (N=500000) | icarus | measured | 0.0037247 | 0.0026472 | 15.109 | 15.106 | 0.036766 | 7.4531 | 0.22037 |  |
| string_fmt (N=500000) | verilator | measured | 4.8848 | 0.0012976 | 0.20101 | 0.19971 | 0.00097745 | 3.9297 | 16.669 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0038812 | 0.0026299 | 11.585 | 11.582 | 0.054003 | 7.6367 | 0.28742 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0058315 | 2.4498 | 2.4439 | 0.0043434 | 34.383 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0049087 | 7.1185 | 7.1136 | 0.010831 | 28.312 | 0.34356 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0038335 | 0.0025735 | 14.595 | 14.593 | 0.01215 | 7.3242 | 0.16748 |  |
| wide_arith (N=1500000) | verilator | measured | 4.8932 | 0.0013074 | 0.11995 | 0.11864 | 0.00076527 | 3.832 | 20.599 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0038259 | 0.0022049 | 2.645 | 2.6428 | 0.00097027 | 7.5586 | 0.92474 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.005837 | 0.85145 | 0.84561 | 0.0016966 | 34.566 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0049724 | 1.7379 | 1.7329 | 0.003191 | 28.531 | 0.48798 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0049996 | 0.0027666 | 3.1793 | 3.1765 | 0.0051475 | 7.3125 | 0.26621 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0038621 | 0.0026252 | 2.2261 | 2.2235 | 0.01187 | 7.6445 | 0.38031 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0069158 | 0.38708 | 0.38017 | 0.0025928 | 34.5 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0050194 | 0.77674 | 0.77172 | 0.00079247 | 28.48 | 0.49262 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0042605 | 0.0026817 | 0.55975 | 0.55707 | 0.0023535 | 7.4336 | 0.68245 |  |
| fifo_stream (N=200000) | verilator | measured | 5.5459 | 0.0012947 | 0.063668 | 0.062373 | 0.000329 | 3.8203 | 6.0951 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0038876 | 0.0025077 | 0.47605 | 0.47354 | 0.0019843 | 7.6836 | 0.80282 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0057873 | 0.37707 | 0.37129 | 0.00064952 | 34.531 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0056407 | 0.70972 | 0.70408 | 0.0046759 | 28.531 | 0.52734 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0050461 | 0.0027642 | 0.3355 | 0.33274 | 0.00079838 | 7.4414 | 1.1159 |  |
| uart_loopback (N=20000) | verilator | measured | 5.5643 | 0.0013255 | 0.073465 | 0.072139 | 0.0005061 | 3.8477 | 5.1468 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.003938 | 0.0027352 | 0.28147 | 0.27873 | 0.00088311 | 7.6719 | 1.3321 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0069194 | 0.86759 | 0.86067 | 0.0016114 | 34.555 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0058012 | 2.1439 | 2.1381 | 0.0036706 | 28.484 | 0.40254 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0045721 | 0.0030161 | 0.72798 | 0.72496 | 0.0038774 | 7.4688 | 1.1872 |  |
| bus_fabric (N=150000) | verilator | measured | 5.5547 | 0.0012816 | 0.081115 | 0.079833 | 0.00012486 | 3.8516 | 10.781 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0043914 | 0.0026502 | 0.62717 | 0.62452 | 0.0013496 | 7.6875 | 1.3781 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.015495 | 4.9472 | 4.9317 | 0.011213 | 42.461 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.010113 | 11.273 | 11.263 | 0.0056342 | 36.32 | 0.43785 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.0094762 | 0.0088076 | 25.896 | 25.887 | 0.025066 | 8.2812 | 0.1905 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 5.6132 | 0.0013049 | 0.026598 | 0.025293 | 0.00011742 | 3.8516 | 194.98 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.0090224 | 0.0083527 | 7.965 | 7.9566 | 0.028429 | 8.5742 | 0.61982 |  |
| event_fanout (N=50000) | latest | measured | — | 0.019038 | 2.4027 | 2.3837 | 0.024868 | 42.48 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.012645 | 2.8861 | 2.8735 | 0.0054144 | 42.527 | 0.82954 |  |
| event_fanout (N=50000) | icarus | measured | 0.012612 | 0.0072546 | 3.4456 | 3.4383 | 0.0020949 | 9.0977 | 0.69326 |  |
| event_fanout (N=50000) | verilator | measured | 5.986 | 0.0013006 | 0.054683 | 0.053382 | 0.00029286 | 3.8711 | 44.653 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.0098983 | 0.0071264 | 3.0245 | 3.0174 | 0.0051247 | 9.3672 | 0.78998 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0050685 | 4.3907 | 4.3857 | 0.016196 | 34.348 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0051298 | 10.223 | 10.217 | 0.014271 | 28.379 | 0.42923 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0036079 | 0.0026357 | 23.976 | 23.973 | 0.049633 | 7.3164 | 0.18294 |  |
| word_boundary (N=4000000) | verilator | measured | 4.8605 | 0.0013389 | 0.038105 | 0.036766 | 3.918e-05 | 3.8359 | 119.29 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0036993 | 0.0025819 | 8.2303 | 8.2278 | 0.021978 | 7.625 | 0.53303 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0061115 | 0.12732 | 0.12121 | 0.00059312 | 34.461 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0047774 | 1.1598 | 1.155 | 0.002103 | 28.461 | 0.10494 |  |
| wide_divide (N=80000) | icarus | measured | 0.0044831 | 0.0024658 | 1.0735 | 1.0711 | 0.0010821 | 7.3242 | 0.11316 |  |
| wide_divide (N=80000) | verilator | measured | 4.8427 | 0.0013128 | 0.0095307 | 0.0082179 | 6.0695e-05 | 0.27734 | 14.749 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0037111 | 0.0022415 | 0.54077 | 0.53853 | 0.0019648 | 7.5742 | 0.22507 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0053869 | 1.737 | 1.7316 | 0.0037547 | 34.414 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0049751 | 6.14 | 6.1351 | 0.021198 | 28.34 | 0.28224 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0040894 | 0.0026611 | 8.9703 | 8.9676 | 0.0044493 | 7.3398 | 0.19309 |  |
| packed_slice (N=1500000) | verilator | measured | 4.8181 | 0.0012769 | 0.093514 | 0.092237 | 8.6735e-05 | 3.8047 | 18.773 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0036844 | 0.0024958 | 3.3283 | 3.3258 | 0.0073245 | 7.5742 | 0.52065 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.041907 | 2.5349 | 2.493 | 0.014694 | 44.414 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.052189 | 5.186 | 5.1338 | 0.011405 | 42.539 | 0.48561 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0039205 | 0.02614 | 12.416 | 12.39 | 0.025608 | 7.8594 | 0.20121 |  |
| memory_scatter (N=5000000) | verilator | measured | 4.7994 | 0.0013716 | 0.0084412 | 0.0070696 | 5.8312e-05 | 0.31641 | 352.64 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0036162 | 0.016917 | 6.982 | 6.9651 | 0.0079 | 8.0938 | 0.35793 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0053877 | 0.12047 | 0.11509 | 0.0012642 | 34.414 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0049566 | 0.21394 | 0.20898 | 0.00089047 | 28.477 | 0.55071 |  |
| clock_domains (N=20000) | icarus | measured | 0.0049281 | 0.0026439 | 0.10938 | 0.10674 | 0.00024907 | 7.4102 | 1.0782 |  |
| clock_domains (N=20000) | verilator | measured | 5.6105 | 0.0013211 | 0.073752 | 0.072431 | 0.00014327 | 3.8555 | 1.5889 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0036645 | 0.0025896 | 0.09911 | 0.096521 | 0.00016819 | 7.6641 | 1.1923 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0058577 | 0.1221 | 0.11624 | 0.0028128 | 34.457 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0049263 | 0.1743 | 0.16938 | 0.0028191 | 28.617 | 0.68631 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0049899 | 0.0025933 | 0.24104 | 0.23844 | 0.00040822 | 7.3398 | 0.48752 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0036335 | 0.0022242 | 0.22372 | 0.2215 | 0.0011126 | 7.6289 | 0.5248 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0054081 | 0.17247 | 0.16706 | 0.0015611 | 34.438 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0058692 | 0.34587 | 0.34 | 0.00027856 | 28.492 | 0.49136 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0046886 | 0.0027946 | 0.4747 | 0.47191 | 0.00069483 | 7.3398 | 0.35401 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0038154 | 0.0028159 | 0.46411 | 0.46129 | 0.00048228 | 7.6719 | 0.36216 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.51334; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.48798; 1/1; fourstate_mix
- **icarus-common**: 0.39912; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.26621; 1/1; fourstate_mix
- **verilator-common**: 31.008; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.46266; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.54799; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.39929; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.35816; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 27.41; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.58012; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
## Latest weekly attempt

[JSON](latest-weekly.json)

**Run:** `actions-47750726809-1` — complete
2026-12-07T05:31:53.148263+00:00 → 2026-12-07T06:08:49.812131+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-47750726809-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/47750726809/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `fe2d808db8f6f63cefe6d3110cae3403909ddc7f` — kirimasim 0.6.1 (commit fe2d808db8f6), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261207-bbb60a4
- `icarus_devel`: `70e06496c7d59d3f87f2ad040d9087922f00cff4` — Icarus Verilog version 14.0 (devel) (70e0649)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| large_hierarchy (N=20000) | latest | measured | — | 0.18917 | 17.93 | 17.741 | 0.16403 | 124.3 | — |  |
| large_hierarchy (N=20000) | baseline | measured | — | 0.12149 | 30.92 | 30.799 | 1.3499 | 108.42 | 0.57604 |  |
| large_hierarchy (N=20000) | icarus | measured | 0.13693 | 0.089147 | 74.879 | 74.79 | 0.16725 | 23.035 | 0.23721 |  |
| large_hierarchy (N=20000) | verilator | measured | 12.529 | 0.0016736 | 0.080737 | 0.079063 | 0.0016985 | 3.8828 | 224.39 |  |
| large_hierarchy (N=20000) | icarus_devel | measured | 0.1453 | 0.084563 | 12.03 | 11.946 | 0.045215 | 23.352 | 1.4851 |  |
| large_memory (N=500000) | latest | measured | — | 0.062879 | 13.971 | 13.908 | 0.035031 | 46.539 | — |  |
| large_memory (N=500000) | baseline | measured | — | 0.11332 | 32.919 | 32.806 | 0.24915 | 44.449 | 0.42395 |  |
| large_memory (N=500000) | icarus | measured | 0.0049072 | 0.17128 | 49.573 | 49.402 | 0.32985 | 11.363 | 0.28153 |  |
| large_memory (N=500000) | verilator | measured | 6.6426 | 0.0024104 | 0.10807 | 0.10566 | 9.0325e-05 | 4.8164 | 131.63 |  |
| large_memory (N=500000) | icarus_devel | measured | 0.0049054 | 0.11866 | 41.016 | 40.898 | 0.23958 | 11.633 | 0.34007 |  |
| stream_pipeline (N=250000) | latest | measured | — | 0.0084832 | 11.742 | 11.733 | 0.068528 | 36.59 | — |  |
| stream_pipeline (N=250000) | baseline | measured | — | 0.006261 | 28.964 | 28.958 | 0.10304 | 28.48 | 0.40518 |  |
| stream_pipeline (N=250000) | icarus | measured | 0.0073902 | 0.0053736 | 67.343 | 67.338 | 0.074976 | 7.5273 | 0.17424 |  |
| stream_pipeline (N=250000) | verilator | measured | 6.4094 | 0.0016916 | 0.099759 | 0.098067 | 0.00012001 | 3.8633 | 119.64 |  |
| stream_pipeline (N=250000) | icarus_devel | measured | 0.0059779 | 0.0053404 | 53.435 | 53.43 | 0.14311 | 7.8398 | 0.2196 |  |

Fixed comparison sets (all members required):

- **weekly-regression**: 0.46253; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-icarus**: 0.22661; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-verilator**: 152.32; 3/3; large_hierarchy, large_memory, stream_pipeline
- **weekly-icarus14-common**: 0.48045; 3/3; large_hierarchy, large_memory, stream_pipeline

## Separate environment / definition series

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

3 runs; 2026-12-02T17:20:20.036833+00:00 → 2026-12-09T05:48:17.519946+00:00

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

**Run:** `actions-47839819205-1` — complete
2026-12-07T15:01:46.980194+00:00 → 2026-12-07T15:09:59.074466+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](holdout/runs/actions-47839819205-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/47839819205/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `f679373a5c88ab5a475bc676d58b9f6dee20eff7` — kirimasim 0.6.1 (commit f679373a5c88), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261207-bbb60a4
- `icarus_devel`: `ec8436c17bf39436bbcf3fd271b0b05820ef2dc6` — Icarus Verilog version 14.0 (devel) (ec8436c)

Definition and measurement identity: `{'config_sha256': '3b1543f8256fb66a689c77e1e8350434b8ff9d645e4d507e1f433d8ade07d16f', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_holdout.py': '422e7ec147459f8dca2f42b91af07e6c2cf05435345a7eb11757a93305c500c2'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| class_pool (N=800000) | latest | measured | — | 0.0066508 | 2.9901 | 2.9834 | 0.0085752 | 38.48 | — |  |
| class_pool (N=800000) | baseline | measured | — | 0.0058049 | 3.5128 | 3.507 | 0.0028902 | 30.539 | 0.85071 |  |
| class_pool (N=800000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog 13.0 calls the base-class method instead of the virtual override for a base-class handle (8.20); 14.0 devel calls the override; declared before execution |
| class_pool (N=800000) | verilator | measured | 5.1485 | 0.0014206 | 0.086068 | 0.084648 | 0.00015141 | 52.879 | 35.245 |  |
| class_pool (N=800000) | icarus_devel | measured | 0.0042652 | 0.0029079 | 3.5831 | 3.5802 | 0.0022698 | 7.7734 | 0.8333 |  |
| dynarray_resize (N=120000) | latest | measured | — | 0.0065854 | 0.90662 | 0.90003 | 0.0012706 | 36.457 | — |  |
| dynarray_resize (N=120000) | baseline | measured | — | 0.0054146 | 1.3428 | 1.3374 | 0.0021055 | 28.453 | 0.67297 |  |
| dynarray_resize (N=120000) | icarus | measured | 0.0042396 | 0.0027506 | 3.1677 | 3.1649 | 0.012182 | 7.4219 | 0.28438 |  |
| dynarray_resize (N=120000) | verilator | measured | 5.1854 | 0.0013588 | 0.032739 | 0.03138 | 7.1563e-05 | 3.8477 | 28.682 | short incremental time; sensitive to timing noise |
| dynarray_resize (N=120000) | icarus_devel | measured | 0.0039896 | 0.0025649 | 2.4832 | 2.4806 | 0.0076549 | 7.7031 | 0.36283 |  |
| intf_modport (N=1000000) | latest | measured | — | 0.0070988 | 1.915 | 1.9079 | 0.0056324 | 34.457 | — |  |
| intf_modport (N=1000000) | baseline | measured | — | 0.0056436 | 3.5596 | 3.5539 | 0.0053763 | 28.418 | 0.53684 |  |
| intf_modport (N=1000000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog 13.0 does not parse modport port declarations; 14.0 devel does; declared before execution |
| intf_modport (N=1000000) | verilator | measured | 5.8287 | 0.0013901 | 0.4865 | 0.48511 | 0.0011138 | 3.8203 | 3.9329 |  |
| intf_modport (N=1000000) | icarus_devel | measured | 0.0040214 | 0.0028341 | 1.9458 | 1.9429 | 0.0043391 | 7.6523 | 0.98197 |  |
| real_filter (N=2000000) | latest | measured | — | 0.0066275 | 1.1723 | 1.1657 | 0.00065937 | 34.457 | — |  |
| real_filter (N=2000000) | baseline | measured | — | 0.0052748 | 1.9976 | 1.9923 | 0.0070236 | 28.543 | 0.58509 |  |
| real_filter (N=2000000) | icarus | measured | 0.0043325 | 0.0025695 | 4.7904 | 4.7878 | 0.0026016 | 7.4102 | 0.24347 |  |
| real_filter (N=2000000) | verilator | measured | 4.9538 | 0.0013048 | 0.019863 | 0.018558 | 7.7537e-05 | 3.8047 | 62.814 | short incremental time; sensitive to timing noise |
| real_filter (N=2000000) | icarus_devel | measured | 0.0039919 | 0.0023336 | 3.2851 | 3.2828 | 0.011964 | 7.6211 | 0.3551 |  |
| force_release (N=1500000) | latest | measured | — | 0.0061381 | 1.7527 | 1.7466 | 0.00039719 | 34.598 | — |  |
| force_release (N=1500000) | baseline | measured | — | 0.0050734 | 2.6265 | 2.6214 | 0.0013173 | 28.449 | 0.66627 |  |
| force_release (N=1500000) | icarus | unsupported | — | — | — | — | — | — | — | Icarus Verilog evaluates the right-hand side of assign and force once (its &quot;sorry: procedural continuous assignments are not yet fully supported&quot;), while 10.6 reevaluates it when an operand changes; declared before execution |
| force_release (N=1500000) | verilator | measured | 5.8211 | 0.0013769 | 0.19663 | 0.19525 | 0.00040324 | 3.8242 | 8.9451 |  |
| force_release (N=1500000) | icarus_devel | unsupported | — | — | — | — | — | — | — | Icarus Verilog evaluates the right-hand side of assign and force once (its &quot;sorry: procedural continuous assignments are not yet fully supported&quot;), while 10.6 reevaluates it when an operand changes; declared before execution |
| delayed_nets (N=400000) | latest | measured | — | 0.0065625 | 1.427 | 1.4205 | 0.0095063 | 34.445 | — |  |
| delayed_nets (N=400000) | baseline | measured | — | 0.0055185 | 2.1494 | 2.1439 | 0.0041748 | 28.531 | 0.66256 |  |
| delayed_nets (N=400000) | icarus | measured | 0.0039883 | 0.0027499 | 2.1758 | 2.1731 | 0.0013672 | 7.4141 | 0.65368 |  |
| delayed_nets (N=400000) | verilator | measured | 5.8206 | 0.0013208 | 0.57081 | 0.56948 | 0.0015053 | 3.832 | 2.4943 |  |
| delayed_nets (N=400000) | icarus_devel | measured | 0.0040018 | 0.0023223 | 1.7456 | 1.7433 | 0.0065243 | 7.7422 | 0.81482 |  |
| specify_paths (N=400000) | latest | measured | — | 0.0058069 | 3.0832 | 3.0774 | 0.0084459 | 34.66 | — |  |
| specify_paths (N=400000) | baseline | measured | — | 0.0055984 | 3.2574 | 3.2518 | 0.014976 | 28.535 | 0.94637 |  |
| specify_paths (N=400000) | icarus | measured | 0.0041626 | 0.0028508 | 2.7388 | 2.7359 | 0.004227 | 7.4453 | 1.1248 |  |
| specify_paths (N=400000) | verilator | unsupported | — | — | — | — | — | — | — | Verilator does not apply module path delays (30.4); its output equals that of zero-delay paths; declared before execution |
| specify_paths (N=400000) | icarus_devel | measured | 0.0037459 | 0.0028166 | 2.2968 | 2.294 | 0.0058095 | 7.7578 | 1.3415 |  |
| file_output (N=1000000) | latest | measured | — | 0.0060857 | 2.1093 | 2.1032 | 0.0084518 | 36.59 | — |  |
| file_output (N=1000000) | baseline | measured | — | 0.0052417 | 2.5171 | 2.5119 | 0.0069224 | 28.453 | 0.83729 |  |
| file_output (N=1000000) | icarus | measured | 0.0040494 | 0.0027891 | 3.8756 | 3.8729 | 0.0088734 | 7.4258 | 0.54306 |  |
| file_output (N=1000000) | verilator | measured | 4.8709 | 0.0014159 | 0.58112 | 0.57971 | 0.0025369 | 3.9414 | 3.628 |  |
| file_output (N=1000000) | icarus_devel | measured | 0.0039274 | 0.002537 | 3.6015 | 3.5989 | 0.017901 | 7.6328 | 0.58439 |  |
| bus_fabric_vcd (N=100000) | latest | measured | — | 0.0065532 | 0.9219 | 0.91534 | 0.0025836 | 34.477 | — |  |
| bus_fabric_vcd (N=100000) | baseline | measured | — | 0.0062183 | 1.7816 | 1.7754 | 0.0029119 | 28.484 | 0.51556 |  |
| bus_fabric_vcd (N=100000) | icarus | measured | 0.0045292 | 0.0034164 | 1.6638 | 1.6604 | 0.0034069 | 7.6641 | 0.55129 |  |
| bus_fabric_vcd (N=100000) | verilator | measured | 6.9305 | 0.001451 | 0.13184 | 0.13039 | 0.00018817 | 4.0586 | 7.0202 |  |
| bus_fabric_vcd (N=100000) | icarus_devel | measured | 0.0044917 | 0.0034791 | 1.554 | 1.5505 | 0.0032097 | 7.9297 | 0.59036 |  |
| bus_fabric_fst (N=100000) | latest | measured | — | 0.0078314 | 1.199 | 1.1912 | 0.010279 | 124.66 | — |  |
| bus_fabric_fst (N=100000) | baseline | measured | — | 0.0064435 | 2.0658 | 2.0593 | 0.0083525 | 122.52 | 0.57842 |  |
| bus_fabric_fst (N=100000) | icarus | measured | 0.0059606 | 0.0037715 | 1.9566 | 1.9529 | 0.0093971 | 140.86 | 0.60995 |  |
| bus_fabric_fst (N=100000) | verilator | measured | 7.9136 | 0.001663 | 0.23528 | 0.23362 | 0.0010345 | 59.148 | 5.0987 |  |
| bus_fabric_fst (N=100000) | icarus_devel | measured | 0.0047102 | 0.0034292 | 1.8771 | 1.8737 | 0.0044191 | 141.05 | 0.63572 |  |

Fixed comparison sets (all members required):

- **holdout-icarus14**: 0.66454; 9/9; class_pool, dynarray_resize, intf_modport, real_filter, delayed_nets, specify_paths, file_output, bus_fabric_vcd, bus_fabric_fst
- **holdout-regression**: 0.67192; 10/10; class_pool, dynarray_resize, intf_modport, real_filter, force_release, delayed_nets, specify_paths, file_output, bus_fabric_vcd, bus_fabric_fst
- **holdout-verilator**: 9.6469; 9/9; class_pool, dynarray_resize, intf_modport, real_filter, force_release, delayed_nets, file_output, bus_fabric_vcd, bus_fabric_fst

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

- [actions-47839819205-1](holdout/runs/actions-47839819205-1.json): complete — `f679373a5c88`
- [actions-46440122698-1](holdout/runs/actions-46440122698-1.json): complete — `11a2d32deccb`
- [actions-45186535033-1](holdout/runs/actions-45186535033-1.json): complete — `3fcc3ee078b3`
- [actions-44895777688-1](holdout/runs/actions-44895777688-1.json): complete — `557aae7ef84f`

<!-- holdout-end -->
</details>
