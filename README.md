# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-21 JST — 0.56619** (25/25; complete)

[Raw / 生データ](runs/actions-50695428181-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/50695428181/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-50695428181-1` — complete
2026-12-21T01:13:33.265766+00:00 → 2026-12-21T02:26:39.665056+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-50695428181-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/50695428181/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Environment: github-hosted-ubuntu-24.04 / Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz / Linux-7.0.0-1020-azure-x86_64-with-glibc2.39

<details><summary>Measurement settings</summary>

```json
{
  "machine": {
    "os": "Linux-7.0.0-1020-azure-x86_64-with-glibc2.39",
    "cores": 4,
    "cpu": "Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz",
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

- `latest`: `e8ee0347b4b38d35e9a9c2f88a0746426b90f799` — kirimasim 0.7.0 (commit e8ee0347b4b3), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261217-bbb60a4
- `icarus_devel`: `eb2f75a2a2dc3ef110a323b0e32b08f162b05eae` — Icarus Verilog version 14.0 (devel) (eb2f75a)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0061705 | 3.1629 | 3.1567 | 0.0067002 | 35.004 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.007048 | 7.1517 | 7.1446 | 0.039669 | 28.324 | 0.44183 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0060692 | 0.0031486 | 8.66 | 8.6569 | 0.012501 | 7.3633 | 0.36465 |  |
| casez_struct (N=5000000) | verilator | measured | 6.3587 | 0.0014004 | 0.032308 | 0.030907 | 0.00014936 | 3.7422 | 102.14 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0045016 | 0.0030318 | 8.0268 | 8.0238 | 0.038599 | 7.6719 | 0.39342 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0069835 | 6.2185 | 6.2115 | 0.014237 | 35.066 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0066989 | 20.106 | 20.099 | 0.020011 | 28.406 | 0.30905 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0061327 | 0.0031705 | 27.37 | 27.367 | 0.032191 | 7.4062 | 0.22697 |  |
| comb_chain (N=3000000) | verilator | measured | 7.3953 | 0.0014454 | 0.44049 | 0.43904 | 0.00045744 | 3.7852 | 14.148 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0049359 | 0.0028744 | 17.839 | 17.836 | 0.06536 | 7.7109 | 0.34825 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0066202 | 6.5664 | 6.5598 | 0.0063152 | 36.973 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0066737 | 8.2232 | 8.2165 | 0.017981 | 28.094 | 0.79836 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0063456 | 0.0032664 | 14.197 | 14.194 | 0.012798 | 7.4023 | 0.46216 |  |
| dyn_queue (N=4000000) | verilator | measured | 6.5538 | 0.0014366 | 0.14046 | 0.13902 | 0.0005896 | 3.7773 | 47.186 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0049039 | 0.0031582 | 13.202 | 13.199 | 0.015314 | 7.957 | 0.497 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0064232 | 9.9557 | 9.9493 | 0.0033643 | 35.023 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0061842 | 11.034 | 11.028 | 0.0048 | 28.422 | 0.90222 |  |
| fork_join (N=4000000) | icarus | measured | 0.0059007 | 0.0029968 | 12.625 | 12.622 | 0.075412 | 7.3438 | 0.78824 |  |
| fork_join (N=4000000) | verilator | measured | 7.5792 | 0.0014545 | 2.3454 | 2.344 | 0.0034593 | 3.793 | 4.2447 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.00495 | 0.002666 | 9.3144 | 9.3118 | 0.0049438 | 7.7539 | 1.0685 |  |
| func_call (N=1500000) | latest | measured | — | 0.0059723 | 6.8069 | 6.8009 | 0.011271 | 35.113 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0053888 | 10.765 | 10.76 | 0.032142 | 28.277 | 0.63209 |  |
| func_call (N=1500000) | icarus | measured | 0.0054807 | 0.0035868 | 20.952 | 20.949 | 0.023617 | 7.3164 | 0.32465 |  |
| func_call (N=1500000) | verilator | measured | 6.3942 | 0.0014337 | 0.010483 | 0.009049 | 3.8031e-05 | 0.77344 | 751.57 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0043677 | 0.0029297 | 15.411 | 15.408 | 0.028498 | 7.6562 | 0.44139 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0075348 | 6.1708 | 6.1633 | 0.016826 | 37 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.006976 | 10.775 | 10.769 | 0.0064345 | 28.398 | 0.57235 |  |
| gate_udp (N=400000) | icarus | measured | 0.0093757 | 0.0043233 | 6.2699 | 6.2656 | 0.0027144 | 7.4883 | 0.98367 |  |
| gate_udp (N=400000) | verilator | measured | 7.4183 | 0.0014227 | 0.096115 | 0.094692 | 5.6894e-05 | 3.7852 | 65.088 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0060393 | 0.0039297 | 5.8777 | 5.8738 | 0.013228 | 7.8477 | 1.0493 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0087205 | 5.0372 | 5.0285 | 0.001824 | 37.066 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0086454 | 10.858 | 10.85 | 0.043935 | 28.387 | 0.46347 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0050122 | 0.0037281 | 9.1531 | 9.1494 | 0.047488 | 7.4023 | 0.54959 |  |
| mem_rw (N=4000000) | verilator | measured | 7.3938 | 0.0014364 | 1.3088 | 1.3073 | 0.0015584 | 3.793 | 3.8464 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0044484 | 0.0036869 | 6.9746 | 6.9709 | 0.023724 | 7.7852 | 0.72135 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0060331 | 0.11111 | 0.10508 | 0.0015935 | 110.95 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0056861 | 0.2142 | 0.20852 | 0.0020027 | 124.41 | 0.50394 |  |
| nba_burst (N=500000) | icarus | measured | 0.0053339 | 0.0028145 | 0.25529 | 0.25248 | 0.00087715 | 33.828 | 0.4162 |  |
| nba_burst (N=500000) | verilator | measured | 7.397 | 0.0013994 | 0.0023397 | 0.00094032 | 3.9217e-05 | 0.76953 | 111.75 | short incremental time; sensitive to timing noise |
| nba_burst (N=500000) | icarus_devel | measured | 0.0041752 | 0.0025945 | 0.23298 | 0.23038 | 0.00092302 | 34.164 | 0.45611 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0068953 | 16.285 | 16.278 | 0.036695 | 35 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0074318 | 49.067 | 49.06 | 0.33017 | 28.25 | 0.3318 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0061916 | 0.0034825 | 52.183 | 52.179 | 0.018255 | 7.4961 | 0.31196 |  |
| nba_shift (N=1000000) | verilator | measured | 7.7148 | 0.001436 | 0.39161 | 0.39017 | 0.00045709 | 3.793 | 41.72 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.004928 | 0.0035163 | 50.246 | 50.243 | 0.1365 | 7.8047 | 0.32399 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.0095919 | 7.6946 | 7.685 | 0.020624 | 39.012 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0086863 | 14.544 | 14.535 | 0.022716 | 30.188 | 0.52871 |  |
| proc_wait (N=1000000) | icarus | measured | 0.008875 | 0.0044806 | 10.559 | 10.554 | 0.0087708 | 7.8281 | 0.72814 |  |
| proc_wait (N=1000000) | verilator | measured | 9.788 | 0.0015303 | 3.8003 | 3.7988 | 0.0080788 | 3.9219 | 2.023 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0066232 | 0.0042808 | 9.5328 | 9.5285 | 0.002832 | 8.2383 | 0.80653 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0061376 | 4.4201 | 4.4139 | 0.0022772 | 36.996 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0058737 | 8.5248 | 8.5189 | 0.031223 | 28.09 | 0.51813 |  |
| string_fmt (N=500000) | icarus | measured | 0.0059359 | 0.0031278 | 19.918 | 19.915 | 0.10111 | 7.4062 | 0.22164 |  |
| string_fmt (N=500000) | verilator | measured | 6.3907 | 0.0014279 | 0.25415 | 0.25273 | 0.00041491 | 3.8945 | 17.465 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0045126 | 0.0031572 | 16.313 | 16.31 | 0.030622 | 7.7461 | 0.27063 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0061292 | 3.5194 | 3.5132 | 0.0024453 | 34.941 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0060218 | 8.9483 | 8.9423 | 0.034443 | 28.18 | 0.39288 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0054635 | 0.0029901 | 17.856 | 17.853 | 0.051663 | 7.3281 | 0.19679 |  |
| wide_arith (N=1500000) | verilator | measured | 6.4313 | 0.0014221 | 0.15101 | 0.14959 | 0.00095204 | 3.7656 | 23.485 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0043368 | 0.0028088 | 4.1205 | 4.1177 | 0.028254 | 7.6523 | 0.8532 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0066796 | 1.1735 | 1.1669 | 0.010307 | 34.988 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0058273 | 2.5775 | 2.5717 | 0.010984 | 28.375 | 0.45373 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0055036 | 0.0031047 | 4.3427 | 4.3396 | 0.015488 | 7.3594 | 0.26888 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0044414 | 0.0031107 | 3.0979 | 3.0948 | 0.039123 | 7.7188 | 0.37704 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0070702 | 0.5899 | 0.58283 | 0.0048043 | 35.129 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0063414 | 1.1459 | 1.1396 | 0.0035127 | 28.281 | 0.51143 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0054636 | 0.0031274 | 0.79863 | 0.79551 | 0.0043738 | 7.4375 | 0.73265 |  |
| fifo_stream (N=200000) | verilator | measured | 7.3945 | 0.0014023 | 0.094603 | 0.093201 | 0.00023845 | 3.7422 | 6.2535 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0047421 | 0.0027826 | 0.70092 | 0.69813 | 0.0039332 | 7.7539 | 0.83484 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0066528 | 0.61379 | 0.60714 | 0.0069932 | 35.117 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0072928 | 1.0744 | 1.0671 | 0.0016363 | 28.281 | 0.56894 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0066243 | 0.0032364 | 0.50826 | 0.50502 | 0.00069015 | 7.4375 | 1.2022 |  |
| uart_loopback (N=20000) | verilator | measured | 7.4212 | 0.0014095 | 0.10949 | 0.10808 | 0.00038916 | 3.7578 | 5.6173 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0047784 | 0.0032357 | 0.4237 | 0.42047 | 0.0029452 | 7.8086 | 1.444 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0075906 | 1.3054 | 1.2978 | 0.0033133 | 35 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0068849 | 3.1457 | 3.1388 | 0.0044869 | 28.387 | 0.41346 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0060726 | 0.0037255 | 1.0325 | 1.0288 | 0.0014514 | 7.5 | 1.2615 |  |
| bus_fabric (N=150000) | verilator | measured | 7.5384 | 0.0014147 | 0.12017 | 0.11875 | 0.00022331 | 3.7891 | 10.928 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0054166 | 0.0034228 | 0.93262 | 0.9292 | 0.0047367 | 7.8281 | 1.3967 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.014004 | 6.7728 | 6.7588 | 0.038537 | 41.055 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.014905 | 17.304 | 17.289 | 0.0036199 | 36.203 | 0.39092 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.013971 | 0.010987 | 32.377 | 32.366 | 0.018608 | 8.3164 | 0.20883 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 7.4679 | 0.0014645 | 0.053707 | 0.052242 | 5.2868e-05 | 3.7539 | 129.37 |  |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.012055 | 0.010636 | 11.403 | 11.392 | 0.047982 | 8.707 | 0.59329 |  |
| event_fanout (N=50000) | latest | measured | — | 0.016445 | 2.6268 | 2.6103 | 0.0064841 | 41.062 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.016071 | 4.1197 | 4.1036 | 0.0071223 | 42.383 | 0.6361 |  |
| event_fanout (N=50000) | icarus | measured | 0.018341 | 0.0090353 | 4.4572 | 4.4482 | 0.0064207 | 9.082 | 0.58683 |  |
| event_fanout (N=50000) | verilator | measured | 7.9379 | 0.0014589 | 0.077002 | 0.075543 | 0.00012203 | 3.8086 | 34.554 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.013315 | 0.008655 | 3.8137 | 3.805 | 0.0092113 | 9.3477 | 0.68601 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0059577 | 6.4016 | 6.3956 | 0.003681 | 34.98 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0061562 | 13.831 | 13.825 | 0.052594 | 28.191 | 0.46261 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0056577 | 0.0035096 | 30.22 | 30.217 | 0.031239 | 7.3008 | 0.21166 |  |
| word_boundary (N=4000000) | verilator | measured | 6.4591 | 0.0014353 | 0.079171 | 0.077735 | 0.00036745 | 3.7383 | 82.275 |  |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0043058 | 0.0029895 | 12.473 | 12.47 | 0.087094 | 7.6602 | 0.51289 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0064922 | 0.19314 | 0.18665 | 0.0046314 | 35.023 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0059224 | 1.4765 | 1.4706 | 0.005554 | 28.348 | 0.12692 |  |
| wide_divide (N=80000) | icarus | measured | 0.0053071 | 0.002852 | 1.2875 | 1.2847 | 0.0015575 | 7.3477 | 0.14529 |  |
| wide_divide (N=80000) | verilator | measured | 6.3656 | 0.0014047 | 0.011186 | 0.0097814 | 5.558e-05 | 3.7383 | 19.082 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0042634 | 0.0028331 | 0.84084 | 0.838 | 0.00084386 | 7.7031 | 0.22273 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0060705 | 2.472 | 2.466 | 0.0040379 | 35.129 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0061297 | 7.8414 | 7.8352 | 0.005188 | 28.258 | 0.31473 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0063215 | 0.0030447 | 10.824 | 10.82 | 0.038899 | 7.3438 | 0.2279 |  |
| packed_slice (N=1500000) | verilator | measured | 6.3563 | 0.0014209 | 0.10019 | 0.098766 | 0.0002886 | 3.7656 | 24.968 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0042338 | 0.0029953 | 4.7146 | 4.7116 | 0.0018768 | 7.6758 | 0.52338 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.06031 | 3.0571 | 2.9968 | 0.0077309 | 43.039 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.071818 | 7.3379 | 7.2661 | 0.036897 | 42.379 | 0.41243 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0045105 | 0.034289 | 16.492 | 16.457 | 0.021143 | 7.8633 | 0.18209 |  |
| memory_scatter (N=5000000) | verilator | measured | 6.3476 | 0.0015835 | 0.015615 | 0.014031 | 0.00012675 | 3.9023 | 213.58 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0042273 | 0.022183 | 10.436 | 10.414 | 0.0083553 | 8.2227 | 0.28776 |  |
| clock_domains (N=20000) | latest | measured | — | 0.006275 | 0.18313 | 0.17685 | 0.00091941 | 34.91 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0061025 | 0.33311 | 0.32701 | 0.0071252 | 28.324 | 0.54081 |  |
| clock_domains (N=20000) | icarus | measured | 0.0061005 | 0.0031096 | 0.15442 | 0.15131 | 0.0008886 | 7.3789 | 1.1688 |  |
| clock_domains (N=20000) | verilator | measured | 7.5152 | 0.0014387 | 0.098678 | 0.097239 | 0.00044496 | 3.793 | 1.8187 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.004251 | 0.003008 | 0.14853 | 0.14553 | 0.00010889 | 7.7656 | 1.2152 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.007125 | 0.16592 | 0.1588 | 0.0025223 | 35.055 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0062064 | 0.24487 | 0.23867 | 0.00036301 | 28.426 | 0.66536 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0058103 | 0.0035405 | 0.33053 | 0.32699 | 0.0017295 | 7.3086 | 0.48564 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0043228 | 0.0026774 | 0.30517 | 0.30249 | 0.0018344 | 7.668 | 0.52496 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0059903 | 0.22184 | 0.21585 | 0.0005946 | 34.996 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0067767 | 0.50283 | 0.49606 | 0.0029455 | 28.379 | 0.43514 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0058974 | 0.0032084 | 0.66212 | 0.65892 | 0.00059368 | 7.4336 | 0.32759 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0046485 | 0.0032027 | 0.6172 | 0.61399 | 0.0015607 | 7.7695 | 0.35155 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.5082; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.45373; 1/1; fourstate_mix
- **icarus-common**: 0.40886; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.26888; 1/1; fourstate_mix
- **verilator-common**: 27.774; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.45917; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.50835; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.41716; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.34973; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 24.964; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.56619; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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

4 runs; 2026-12-06T02:58:55.157986+00:00 → 2026-12-20T00:41:28.673516+00:00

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

- [actions-50551174471-1](runs/actions-50551174471-1.json): complete — `18b858aad742`
- [actions-50184990713-1](runs/actions-50184990713-1.json): complete — `795504b5c558`
- [actions-49569609664-1](runs/actions-49569609664-1.json): complete — `1980a56b8da3`
- [actions-47594389838-1](runs/actions-47594389838-1.json): complete — `1a5838e35997`
### `8f4839db651e1977`

4 runs; 2026-12-04T00:09:42.214387+00:00 → 2026-12-19T00:41:20.772322+00:00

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

- [actions-50412417997-1](runs/actions-50412417997-1.json): infrastructure_failed — `0390527726db`
- [actions-48004852407-1](runs/actions-48004852407-1.json): complete — `6351c8286d4c`
- [actions-47467595691-1](runs/actions-47467595691-1.json): complete — `81e6e9f21cc4`
- [actions-47197219982-1](runs/actions-47197219982-1.json): complete — `d9d771544d55`
### `d0f825234d648217`

6 runs; 2026-12-02T17:20:20.036833+00:00 → 2026-12-16T11:14:17.264525+00:00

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
