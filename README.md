# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-29 JST — 0.68636** (25/25; complete)

[Raw / 生データ](runs/actions-52437185424-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/52437185424/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-52437185424-1` — complete
2026-12-29T05:18:43.197105+00:00 → 2026-12-29T06:08:32.624471+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-52437185424-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/52437185424/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `47050bf6049c1e22fa7669fc91faadc0abec0595` — kirimasim 0.7.5 (commit 47050bf6049c), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261229-bbb60a4
- `icarus_devel`: `3541ac290c4422ad3733cb00a51f1532a874c3ab` — Icarus Verilog version 14.0 (devel) (3541ac2)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.005761 | 2.4136 | 2.4079 | 0.0062128 | 38.043 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0055667 | 5.0395 | 5.0339 | 0.023935 | 28.418 | 0.47833 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0040873 | 0.0027817 | 5.481 | 5.4782 | 0.0058217 | 7.3633 | 0.43953 |  |
| casez_struct (N=5000000) | verilator | measured | 4.7825 | 0.0012997 | 0.029467 | 0.028167 | 0.00010412 | 3.8125 | 85.484 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0037945 | 0.0024789 | 3.5834 | 3.5809 | 0.0096309 | 7.793 | 0.67242 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0062411 | 4.1847 | 4.1784 | 0.013696 | 37.965 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.005447 | 13.421 | 13.415 | 0.017953 | 28.484 | 0.31147 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0045722 | 0.0027346 | 19.388 | 19.385 | 0.058087 | 7.4336 | 0.21555 |  |
| comb_chain (N=3000000) | verilator | measured | 5.4178 | 0.0013063 | 0.32267 | 0.32137 | 0.00016006 | 3.8242 | 13.002 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0037073 | 0.0025226 | 7.9347 | 7.9322 | 0.0047363 | 7.75 | 0.52677 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0053192 | 4.1823 | 4.177 | 0.0018651 | 40.059 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0054367 | 5.5254 | 5.5199 | 0.0019056 | 28.277 | 0.75671 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0045392 | 0.0027722 | 10.325 | 10.323 | 0.018786 | 7.3945 | 0.40464 |  |
| dyn_queue (N=4000000) | verilator | measured | 4.8779 | 0.0013038 | 0.10482 | 0.10351 | 0.00021543 | 3.8438 | 40.352 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0036069 | 0.0026302 | 8.8082 | 8.8056 | 0.0035062 | 7.8711 | 0.47435 |  |
| fork_join (N=4000000) | latest | measured | — | 0.006094 | 6.0982 | 6.0921 | 0.003882 | 37.984 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0049361 | 6.9813 | 6.9763 | 0.0056389 | 28.332 | 0.87326 |  |
| fork_join (N=4000000) | icarus | measured | 0.0037669 | 0.0027185 | 8.9463 | 8.9436 | 0.004271 | 7.3906 | 0.68117 |  |
| fork_join (N=4000000) | verilator | measured | 5.5448 | 0.0013494 | 1.7599 | 1.7585 | 0.0014478 | 3.8516 | 3.4643 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.003473 | 0.002227 | 5.3394 | 5.3372 | 0.0092372 | 7.6992 | 1.1415 |  |
| func_call (N=1500000) | latest | measured | — | 0.0051354 | 2.8202 | 2.8151 | 0.0027426 | 38.07 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.004829 | 6.7047 | 6.6998 | 0.005517 | 28.367 | 0.42017 |  |
| func_call (N=1500000) | icarus | measured | 0.0041187 | 0.002734 | 15.067 | 15.064 | 0.024359 | 7.3555 | 0.18688 |  |
| func_call (N=1500000) | verilator | measured | 4.7633 | 0.0013284 | 0.008274 | 0.0069456 | 0.00029055 | 0.3125 | 405.3 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0036706 | 0.0024481 | 7.5309 | 7.5285 | 0.0050892 | 7.6719 | 0.37392 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0074352 | 5.1451 | 5.1377 | 0.0023038 | 39.781 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0056293 | 7.6294 | 7.6238 | 0.021175 | 28.32 | 0.6739 |  |
| gate_udp (N=400000) | icarus | measured | 0.0048835 | 0.0035129 | 4.8672 | 4.8637 | 0.0015202 | 7.4336 | 1.0563 |  |
| gate_udp (N=400000) | verilator | measured | 5.566 | 0.0013341 | 0.062908 | 0.061573 | 0.00025238 | 3.8438 | 83.44 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0050706 | 0.0034054 | 4.6863 | 4.6829 | 0.0092883 | 7.832 | 1.0971 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0069606 | 3.6531 | 3.6462 | 0.010428 | 39.895 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0074054 | 7.2579 | 7.2505 | 0.021731 | 28.375 | 0.50289 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0045664 | 0.0031813 | 6.0703 | 6.0672 | 0.0052945 | 7.4336 | 0.60097 |  |
| mem_rw (N=4000000) | verilator | measured | 5.5312 | 0.0013654 | 0.97667 | 0.97531 | 0.0005142 | 3.8203 | 3.7385 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0037193 | 0.0031261 | 2.6562 | 2.6531 | 0.0023421 | 7.7305 | 1.3743 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0060689 | 0.080921 | 0.074852 | 0.00029191 | 113.66 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0050782 | 0.15491 | 0.14984 | 0.00014803 | 124.46 | 0.49956 |  |
| nba_burst (N=500000) | icarus | measured | 0.0044801 | 0.002432 | 0.16975 | 0.16732 | 0.00036767 | 33.832 | 0.44736 |  |
| nba_burst (N=500000) | verilator | measured | 5.6229 | 0.0013369 | 0.0013842 | 4.7298e-05 | 6.7689e-05 | 0.31641 | 1582.6 | short incremental time; sensitive to timing noise; incremental time is close to observed dispersion |
| nba_burst (N=500000) | icarus_devel | measured | 0.0037295 | 0.0023615 | 0.12167 | 0.11931 | 6.2175e-05 | 34.09 | 0.62736 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0064573 | 12.657 | 12.65 | 0.031112 | 38.203 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0055161 | 35.732 | 35.726 | 0.24232 | 28.418 | 0.35409 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0043446 | 0.0030632 | 34.507 | 34.504 | 0.01097 | 7.4727 | 0.36662 |  |
| nba_shift (N=1000000) | verilator | measured | 5.818 | 0.00132 | 0.28549 | 0.28417 | 0.00059432 | 3.8555 | 44.517 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0043187 | 0.0030254 | 25.817 | 25.814 | 0.018772 | 7.8008 | 0.49005 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.0090885 | 5.6534 | 5.6443 | 0.054818 | 41.961 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0080978 | 10.412 | 10.404 | 0.020881 | 30.332 | 0.54253 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0052615 | 0.0037226 | 8.6055 | 8.6018 | 0.020867 | 7.832 | 0.65617 |  |
| proc_wait (N=1000000) | verilator | measured | 7.3758 | 0.0013476 | 2.9233 | 2.9219 | 0.0038049 | 3.9844 | 1.9317 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0050465 | 0.0034409 | 8.2775 | 8.274 | 0.01158 | 8.3672 | 0.68217 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0057273 | 3.2381 | 3.2324 | 0.003333 | 40.148 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0052602 | 5.8098 | 5.8046 | 0.0071125 | 28.34 | 0.55686 |  |
| string_fmt (N=500000) | icarus | measured | 0.004899 | 0.0027795 | 14.941 | 14.938 | 0.019252 | 7.3789 | 0.21638 |  |
| string_fmt (N=500000) | verilator | measured | 4.7803 | 0.0012714 | 0.19929 | 0.19802 | 8.0678e-05 | 3.9297 | 16.324 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0037241 | 0.0026056 | 10.246 | 10.243 | 0.011237 | 7.7148 | 0.31555 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0058446 | 2.4062 | 2.4004 | 0.011936 | 37.762 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.005298 | 7.2255 | 7.2202 | 0.10387 | 28.395 | 0.33246 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0043652 | 0.0024594 | 14.591 | 14.589 | 0.018877 | 7.3281 | 0.16454 |  |
| wide_arith (N=1500000) | verilator | measured | 4.7514 | 0.001318 | 0.12044 | 0.11912 | 0.00044586 | 3.8359 | 20.151 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0034776 | 0.0023383 | 2.0836 | 2.0813 | 0.0018021 | 7.6562 | 1.1533 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0047827 | 0.85313 | 0.84835 | 0.0045676 | 38.141 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0050545 | 1.7311 | 1.726 | 0.0018199 | 28.598 | 0.49151 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0039819 | 0.0027293 | 3.2012 | 3.1985 | 0.015858 | 7.3516 | 0.26524 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.003754 | 0.0027499 | 1.8934 | 1.8907 | 0.0040693 | 7.7812 | 0.4487 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0067066 | 0.41139 | 0.40469 | 0.0060108 | 38.27 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0052211 | 0.77325 | 0.76803 | 0.0037609 | 28.48 | 0.52692 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0041044 | 0.0025179 | 0.55228 | 0.54977 | 0.0018635 | 7.4062 | 0.73611 |  |
| fifo_stream (N=200000) | verilator | measured | 5.4429 | 0.0011901 | 0.062883 | 0.061693 | 2.1501e-05 | 3.8477 | 6.5597 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0042482 | 0.0024494 | 0.38379 | 0.38134 | 0.00021233 | 7.8125 | 1.0612 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0057418 | 0.40662 | 0.40088 | 0.00061218 | 38.406 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0053327 | 0.70801 | 0.70267 | 0.0032407 | 28.496 | 0.5705 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0042071 | 0.0028021 | 0.33144 | 0.32864 | 0.00098429 | 7.3945 | 1.2198 |  |
| uart_loopback (N=20000) | verilator | measured | 5.4566 | 0.0012684 | 0.073181 | 0.071913 | 0.00013565 | 3.8516 | 5.5745 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.003935 | 0.0026539 | 0.21644 | 0.21379 | 0.00027937 | 7.8125 | 1.8751 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0082098 | 0.95154 | 0.94333 | 0.0048847 | 37.719 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0057871 | 2.1368 | 2.131 | 0.0061564 | 28.488 | 0.44268 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0044601 | 0.002933 | 0.72624 | 0.72331 | 0.0025732 | 7.4961 | 1.3042 |  |
| bus_fabric (N=150000) | verilator | measured | 5.5949 | 0.0013158 | 0.08103 | 0.079714 | 8.4963e-05 | 3.8555 | 11.834 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0044896 | 0.0028396 | 0.57874 | 0.5759 | 0.00035091 | 7.8125 | 1.638 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.011852 | 5.3741 | 5.3623 | 0.005446 | 43.859 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.01105 | 11.254 | 11.243 | 0.015619 | 36.449 | 0.47695 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.01018 | 0.0088808 | 25.837 | 25.828 | 0.018966 | 8.2812 | 0.20762 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 5.4871 | 0.0013382 | 0.026324 | 0.024985 | 7.8875e-05 | 3.8477 | 214.62 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.0088836 | 0.0085342 | 6.9014 | 6.8929 | 0.012069 | 8.6602 | 0.77795 |  |
| event_fanout (N=50000) | latest | measured | — | 0.012846 | 1.9095 | 1.8966 | 0.0061538 | 44.012 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.012917 | 2.8911 | 2.8781 | 0.010889 | 42.543 | 0.65898 |  |
| event_fanout (N=50000) | icarus | measured | 0.0097016 | 0.0071159 | 3.4375 | 3.4304 | 0.001204 | 9.1172 | 0.55289 |  |
| event_fanout (N=50000) | verilator | measured | 5.8909 | 0.001334 | 0.054815 | 0.053481 | 0.0003901 | 3.8711 | 35.464 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.010105 | 0.0070617 | 2.6049 | 2.5978 | 0.001118 | 9.3281 | 0.73008 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0057357 | 4.2738 | 4.2681 | 0.020445 | 37.746 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0052228 | 10.196 | 10.191 | 0.012621 | 28.363 | 0.41883 |  |
| word_boundary (N=4000000) | icarus | measured | 0.005623 | 0.0026916 | 23.863 | 23.86 | 0.039619 | 7.3945 | 0.17888 |  |
| word_boundary (N=4000000) | verilator | measured | 4.8345 | 0.0013529 | 0.037824 | 0.036471 | 2.7756e-05 | 3.8359 | 117.03 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0037356 | 0.0025062 | 6.3158 | 6.3133 | 0.0053183 | 7.6445 | 0.67605 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0064088 | 0.12626 | 0.11986 | 0.0015282 | 37.84 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.005066 | 1.1553 | 1.1502 | 0.0020819 | 28.48 | 0.1042 |  |
| wide_divide (N=80000) | icarus | measured | 0.0046899 | 0.0023996 | 1.0659 | 1.0635 | 0.00058063 | 7.3438 | 0.1127 |  |
| wide_divide (N=80000) | verilator | measured | 4.813 | 0.0013097 | 0.0094933 | 0.0081836 | 5.6559e-05 | 0.3125 | 14.646 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0035462 | 0.002272 | 0.58264 | 0.58037 | 0.0012058 | 7.6523 | 0.20652 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.005901 | 1.6943 | 1.6884 | 0.010864 | 37.793 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0053114 | 6.0984 | 6.0931 | 0.0065543 | 28.285 | 0.2771 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0040371 | 0.0026986 | 8.8592 | 8.8565 | 0.0073266 | 7.3398 | 0.19064 |  |
| packed_slice (N=1500000) | verilator | measured | 4.8033 | 0.0012986 | 0.092632 | 0.091333 | 0.00010303 | 3.8359 | 18.486 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0035959 | 0.002541 | 2.8191 | 2.8166 | 0.0021258 | 7.7812 | 0.59945 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.037515 | 2.438 | 2.4005 | 0.0040071 | 45.965 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.050281 | 5.146 | 5.0957 | 0.0036007 | 42.535 | 0.47107 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.003966 | 0.02575 | 12.29 | 12.264 | 0.016894 | 7.8164 | 0.19574 |  |
| memory_scatter (N=5000000) | verilator | measured | 4.8089 | 0.001403 | 0.0083707 | 0.0069677 | 3.8609e-05 | 0.32031 | 344.52 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0036205 | 0.013712 | 5.4008 | 5.3871 | 0.0030259 | 8.1719 | 0.4456 |  |
| clock_domains (N=20000) | latest | measured | — | 0.005577 | 0.1228 | 0.11723 | 8.7025e-05 | 37.672 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.004809 | 0.21237 | 0.20757 | 0.0002417 | 28.484 | 0.56477 |  |
| clock_domains (N=20000) | icarus | measured | 0.0050239 | 0.0027343 | 0.10771 | 0.10498 | 0.00036098 | 7.3906 | 1.1167 |  |
| clock_domains (N=20000) | verilator | measured | 5.5431 | 0.0012358 | 0.072949 | 0.071714 | 0.0002706 | 3.8516 | 1.6346 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0034912 | 0.00241 | 0.076353 | 0.073943 | 0.00017836 | 7.7227 | 1.5854 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0058671 | 0.10058 | 0.094708 | 0.0001864 | 38.441 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.004961 | 0.17075 | 0.16579 | 0.00065737 | 28.5 | 0.57124 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0045956 | 0.0025691 | 0.23965 | 0.23708 | 0.00053855 | 7.3438 | 0.39947 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0035702 | 0.0024658 | 0.20159 | 0.19912 | 0.00022749 | 7.7227 | 0.47563 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0055658 | 0.16537 | 0.15981 | 0.0025679 | 38.004 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0055637 | 0.34448 | 0.33892 | 0.0018246 | 28.535 | 0.47152 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0039543 | 0.0028031 | 0.47101 | 0.46821 | 0.00028008 | 7.3438 | 0.34131 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0038138 | 0.0027759 | 0.37853 | 0.37576 | 0.00068874 | 7.75 | 0.42529 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.50083; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.49151; 1/1; fourstate_mix
- **icarus-common**: 0.38863; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.26524; 1/1; fourstate_mix
- **verilator-common**: 31.286; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.45734; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.50966; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.39509; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.33069; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 27.638; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.68636; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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
