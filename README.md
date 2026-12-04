# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-04 JST — 0.55201** (25/25; complete)

[Raw / 生データ](runs/actions-47197219982-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/47197219982/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-47197219982-1` — complete
2026-12-04T00:09:42.214387+00:00 → 2026-12-04T01:17:56.283664+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-47197219982-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/47197219982/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `d9d771544d5579a976824dc7eb6d4f119ba50a24` — kirimasim 0.4.0 (commit d9d771544d55), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261204-bbb60a4
- `icarus_devel`: `df626f7be8b8629e27a06c2553637243b33671dc` — Icarus Verilog version 14.0 (devel) (df626f7)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.006323 | 3.1569 | 3.1506 | 0.0092452 | 32.18 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.006232 | 6.829 | 6.8228 | 0.0031725 | 28.539 | 0.46177 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0052027 | 0.0032456 | 7.1947 | 7.1915 | 0.016582 | 7.3867 | 0.4381 |  |
| casez_struct (N=5000000) | verilator | measured | 5.8616 | 0.0014962 | 0.0372 | 0.035703 | 0.0001423 | 3.7656 | 88.243 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0045405 | 0.0031874 | 6.5216 | 6.5184 | 0.02317 | 7.5898 | 0.48334 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0072293 | 5.1451 | 5.1379 | 0.018758 | 32.215 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0057084 | 18.125 | 18.119 | 0.082864 | 28.52 | 0.28357 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0059559 | 0.0031882 | 25.446 | 25.443 | 0.055374 | 7.3984 | 0.20194 |  |
| comb_chain (N=3000000) | verilator | measured | 6.7746 | 0.0014066 | 0.48995 | 0.48855 | 0.0027454 | 3.75 | 10.517 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.004754 | 0.0028692 | 14.888 | 14.885 | 0.035803 | 7.6328 | 0.34517 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0064233 | 5.4111 | 5.4046 | 0.0015266 | 34.355 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0061977 | 7.6418 | 7.6356 | 0.0095283 | 28.336 | 0.70782 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0052908 | 0.0032629 | 13.92 | 13.917 | 0.043049 | 7.4102 | 0.38835 |  |
| dyn_queue (N=4000000) | verilator | measured | 6.025 | 0.0014052 | 0.14422 | 0.14282 | 8.8898e-05 | 3.7852 | 37.843 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0044937 | 0.0031251 | 13.084 | 13.081 | 0.010991 | 7.668 | 0.41318 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0069516 | 6.878 | 6.8711 | 0.020845 | 32.387 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0057177 | 9.377 | 9.3713 | 0.057669 | 28.41 | 0.7332 |  |
| fork_join (N=4000000) | icarus | measured | 0.0058253 | 0.0030672 | 11.64 | 11.637 | 0.027399 | 7.3867 | 0.59045 |  |
| fork_join (N=4000000) | verilator | measured | 6.9276 | 0.0014898 | 2.5896 | 2.5881 | 0.0033134 | 3.7539 | 2.6548 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0045435 | 0.0027351 | 8.9458 | 8.9431 | 0.0025706 | 7.6211 | 0.76831 |  |
| func_call (N=1500000) | latest | measured | — | 0.0062409 | 5.8518 | 5.8456 | 0.016346 | 32.234 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0061023 | 9.0717 | 9.0656 | 0.018046 | 28.348 | 0.64481 |  |
| func_call (N=1500000) | icarus | measured | 0.0061539 | 0.003235 | 19.672 | 19.669 | 0.036954 | 7.3398 | 0.2972 |  |
| func_call (N=1500000) | verilator | measured | 5.8434 | 0.0014057 | 0.0096529 | 0.0082473 | 9.8852e-05 | 0.58203 | 708.79 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0047435 | 0.0030113 | 13.764 | 13.761 | 0.0064668 | 7.5781 | 0.4248 |  |
| gate_udp (N=400000) | latest | measured | — | 0.010339 | 6.1585 | 6.1482 | 0.0068432 | 36.234 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0068027 | 10.246 | 10.239 | 0.0034236 | 28.477 | 0.60047 |  |
| gate_udp (N=400000) | icarus | measured | 0.0080366 | 0.0044483 | 6.169 | 6.1645 | 0.0020158 | 7.457 | 0.99735 |  |
| gate_udp (N=400000) | verilator | measured | 6.8424 | 0.0014437 | 0.091451 | 0.090008 | 0.00027425 | 3.7852 | 68.307 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0062281 | 0.0043806 | 5.8077 | 5.8033 | 0.0097226 | 7.6953 | 1.0594 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0086378 | 4.2316 | 4.2229 | 0.005841 | 34.191 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.00855 | 9.7774 | 9.7689 | 0.0073163 | 28.281 | 0.43228 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0055984 | 0.0037673 | 7.9852 | 7.9814 | 0.013516 | 7.4297 | 0.52909 |  |
| mem_rw (N=4000000) | verilator | measured | 6.8304 | 0.0014233 | 1.461 | 1.4596 | 0.013086 | 3.7969 | 2.8932 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0046299 | 0.0037385 | 5.4342 | 5.4305 | 0.008783 | 7.6641 | 0.77763 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0067428 | 0.10266 | 0.095914 | 0.0035477 | 108.09 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0057058 | 0.20313 | 0.19742 | 0.00078763 | 124.55 | 0.48583 |  |
| nba_burst (N=500000) | icarus | measured | 0.0053041 | 0.0026664 | 0.23366 | 0.23099 | 0.0015767 | 33.836 | 0.41522 |  |
| nba_burst (N=500000) | verilator | measured | 6.7492 | 0.0012436 | 0.0014891 | 0.00024557 | 4.0762e-05 | 0.58203 | 390.59 | short incremental time; sensitive to timing noise |
| nba_burst (N=500000) | icarus_devel | measured | 0.0042951 | 0.0026851 | 0.22468 | 0.22199 | 0.00051253 | 34.039 | 0.43206 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0074902 | 15.659 | 15.652 | 0.0071091 | 34.277 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0072788 | 45.475 | 45.467 | 0.076861 | 28.422 | 0.34425 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0073622 | 0.0036205 | 48.811 | 48.807 | 0.077703 | 7.4961 | 0.32069 |  |
| nba_shift (N=1000000) | verilator | measured | 6.9471 | 0.0014546 | 0.4204 | 0.41895 | 0.0036127 | 3.793 | 37.36 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0049175 | 0.0035211 | 45.662 | 45.659 | 0.031356 | 7.7305 | 0.3428 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.011422 | 6.9846 | 6.9732 | 0.010709 | 36.434 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0087281 | 13.542 | 13.533 | 0.043782 | 30.348 | 0.51525 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0081174 | 0.0045772 | 11.042 | 11.037 | 0.012267 | 7.8281 | 0.6318 |  |
| proc_wait (N=1000000) | verilator | measured | 9.0135 | 0.0015223 | 4.0462 | 4.0446 | 0.0051075 | 3.9219 | 1.7241 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0062964 | 0.0044002 | 9.766 | 9.7616 | 0.009115 | 8.0938 | 0.71435 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0059628 | 4.2681 | 4.2622 | 0.013601 | 34.246 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0060938 | 7.8995 | 7.8934 | 0.0038969 | 28.305 | 0.53997 |  |
| string_fmt (N=500000) | icarus | measured | 0.005694 | 0.0031846 | 19.112 | 19.109 | 0.12068 | 7.4023 | 0.22305 |  |
| string_fmt (N=500000) | verilator | measured | 5.874 | 0.0014349 | 0.2649 | 0.26346 | 0.00035107 | 3.8984 | 16.178 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0043216 | 0.0030933 | 15.879 | 15.876 | 0.016596 | 7.6289 | 0.26846 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.00661 | 3.1006 | 3.094 | 0.004638 | 32.059 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0061523 | 8.9191 | 8.913 | 0.051363 | 28.383 | 0.34714 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0055411 | 0.0031584 | 18.66 | 18.657 | 0.024468 | 7.3281 | 0.16584 |  |
| wide_arith (N=1500000) | verilator | measured | 5.886 | 0.0014371 | 0.15652 | 0.15508 | 0.00077862 | 3.7734 | 19.951 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0045694 | 0.0027038 | 3.5299 | 3.5272 | 0.0067263 | 7.5664 | 0.87718 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0067165 | 1.0706 | 1.0638 | 0.0039115 | 32.184 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0065496 | 2.4002 | 2.3937 | 0.0088159 | 28.547 | 0.44444 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0053745 | 0.0031967 | 4.0798 | 4.0766 | 0.0069959 | 7.3516 | 0.26096 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.004664 | 0.0032099 | 2.8425 | 2.8393 | 0.00077909 | 7.5859 | 0.37469 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0076938 | 0.47906 | 0.47137 | 0.0034503 | 32.297 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.006766 | 1.0416 | 1.0348 | 0.0020145 | 28.488 | 0.45552 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0053657 | 0.0031677 | 0.71459 | 0.71143 | 0.00037233 | 7.4023 | 0.66257 |  |
| fifo_stream (N=200000) | verilator | measured | 6.8339 | 0.0014049 | 0.097601 | 0.096196 | 0.00088641 | 3.7891 | 4.9001 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0050755 | 0.0029881 | 0.61519 | 0.6122 | 0.00025527 | 7.707 | 0.76996 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0069038 | 0.47513 | 0.46822 | 0.0053392 | 32.301 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0064548 | 0.9428 | 0.93635 | 0.0016924 | 28.484 | 0.50005 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0072934 | 0.0033349 | 0.46464 | 0.46131 | 0.0013192 | 7.4336 | 1.015 |  |
| uart_loopback (N=20000) | verilator | measured | 6.794 | 0.0013756 | 0.11365 | 0.11227 | 0.00042144 | 3.7891 | 4.1704 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0056348 | 0.0030137 | 0.3753 | 0.37229 | 0.00075216 | 7.6406 | 1.2577 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.008717 | 1.1044 | 1.0957 | 0.0021033 | 32.211 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0068462 | 2.8465 | 2.8396 | 0.0063236 | 28.48 | 0.38585 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0069909 | 0.0034593 | 0.95692 | 0.95347 | 0.0016849 | 7.4883 | 1.1492 |  |
| bus_fabric (N=150000) | verilator | measured | 6.866 | 0.0014278 | 0.12462 | 0.12319 | 0.00024591 | 3.7891 | 8.8941 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0053523 | 0.0036069 | 0.84199 | 0.83839 | 0.002212 | 7.7383 | 1.3069 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.016857 | 6.0927 | 6.0759 | 0.010061 | 40.18 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.012341 | 15.205 | 15.193 | 0.016074 | 36.355 | 0.39991 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.012414 | 0.011913 | 33.935 | 33.923 | 0.049736 | 8.2812 | 0.17911 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 6.7956 | 0.0014645 | 0.034762 | 0.033297 | 0.00030783 | 3.7891 | 182.47 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.011338 | 0.0108 | 10.882 | 10.871 | 0.025109 | 8.5156 | 0.55888 |  |
| event_fanout (N=50000) | latest | measured | — | 0.031584 | 3.1927 | 3.1611 | 0.0084463 | 40.27 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.015356 | 3.76 | 3.7446 | 0.0059069 | 42.422 | 0.84418 |  |
| event_fanout (N=50000) | icarus | measured | 0.013679 | 0.009182 | 4.3615 | 4.3523 | 0.018065 | 9.1133 | 0.7263 |  |
| event_fanout (N=50000) | verilator | measured | 7.3364 | 0.0014488 | 0.079514 | 0.078065 | 0.00040363 | 3.7734 | 40.493 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.012554 | 0.0087827 | 3.9566 | 3.9478 | 0.040837 | 9.3594 | 0.80072 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0069932 | 5.565 | 5.558 | 0.0050125 | 32.02 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0057444 | 12.965 | 12.959 | 0.040217 | 28.422 | 0.42888 |  |
| word_boundary (N=4000000) | icarus | measured | 0.006061 | 0.0031711 | 29.93 | 29.927 | 0.083576 | 7.3008 | 0.18572 |  |
| word_boundary (N=4000000) | verilator | measured | 5.9232 | 0.0014406 | 0.04727 | 0.04583 | 0.00044274 | 3.7695 | 121.28 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0044214 | 0.0028982 | 10.819 | 10.816 | 0.0081474 | 7.5703 | 0.51387 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0065493 | 0.16533 | 0.15878 | 0.0019731 | 32.258 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0059676 | 1.4836 | 1.4776 | 0.0079545 | 28.535 | 0.10746 |  |
| wide_divide (N=80000) | icarus | measured | 0.0060948 | 0.002943 | 1.3236 | 1.3206 | 0.0024063 | 7.3086 | 0.12023 |  |
| wide_divide (N=80000) | verilator | measured | 6.0567 | 0.0014127 | 0.011817 | 0.010404 | 3.5487e-05 | 3.7695 | 15.262 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0047036 | 0.0028831 | 0.695 | 0.69212 | 0.0017002 | 7.5781 | 0.22942 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0063619 | 2.2107 | 2.2044 | 0.0072448 | 32.25 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0062249 | 7.9049 | 7.8986 | 0.00016443 | 28.277 | 0.27908 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0066056 | 0.0031197 | 10.821 | 10.817 | 0.0013105 | 7.3086 | 0.20378 |  |
| packed_slice (N=1500000) | verilator | measured | 5.9394 | 0.0014078 | 0.10246 | 0.10105 | 0.00034675 | 3.7734 | 21.815 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0044067 | 0.002937 | 4.293 | 4.29 | 0.0050864 | 7.582 | 0.51383 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.054785 | 3.0838 | 3.0291 | 0.0023923 | 42.121 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.06367 | 7.1192 | 7.0556 | 0.0086948 | 42.48 | 0.42932 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0048426 | 0.033821 | 15.848 | 15.814 | 0.075555 | 7.8594 | 0.19155 |  |
| memory_scatter (N=5000000) | verilator | measured | 5.8854 | 0.0015288 | 0.015901 | 0.014372 | 1.4682e-05 | 3.8711 | 210.76 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0044995 | 0.022067 | 9.116 | 9.0939 | 0.0097073 | 8.0898 | 0.33309 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0059989 | 0.13691 | 0.13091 | 0.0013213 | 32.336 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0055781 | 0.28859 | 0.28302 | 0.0010954 | 28.48 | 0.46254 |  |
| clock_domains (N=20000) | icarus | measured | 0.0056579 | 0.0031238 | 0.14375 | 0.14063 | 0.00081647 | 7.4102 | 0.93089 |  |
| clock_domains (N=20000) | verilator | measured | 6.8716 | 0.0013162 | 0.10251 | 0.1012 | 0.00029297 | 3.7891 | 1.2936 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.004443 | 0.0027861 | 0.13044 | 0.12766 | 9.2917e-05 | 7.6055 | 1.0255 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0067548 | 0.15423 | 0.14747 | 0.001853 | 32.461 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0057743 | 0.2188 | 0.21303 | 0.00035567 | 28.547 | 0.69227 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0067973 | 0.0030143 | 0.30951 | 0.3065 | 0.0012435 | 7.3672 | 0.48115 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0048491 | 0.0030253 | 0.29286 | 0.28983 | 0.00052829 | 7.582 | 0.50882 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0074351 | 0.2129 | 0.20546 | 0.0029722 | 32.336 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0060064 | 0.4705 | 0.4645 | 0.0022207 | 28.48 | 0.44234 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0068563 | 0.003295 | 0.64121 | 0.63791 | 0.0013989 | 7.375 | 0.32209 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.004785 | 0.003332 | 0.60271 | 0.59938 | 0.00071411 | 7.6094 | 0.3428 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.48829; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.44444; 1/1; fourstate_mix
- **icarus-common**: 0.3828; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.26096; 1/1; fourstate_mix
- **verilator-common**: 26.23; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.43944; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.51437; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.38609; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.34325; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 23.578; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.55201; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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

1 runs; 2026-12-04T00:09:42.214387+00:00 → 2026-12-04T00:09:42.214387+00:00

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
