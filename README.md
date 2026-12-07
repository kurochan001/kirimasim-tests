# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-07 JST — 0.58043** (25/25; complete)

[Raw / 生データ](runs/actions-47731784068-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/47731784068/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-47731784068-1` — complete
2026-12-07T03:01:03.380331+00:00 → 2026-12-07T03:53:18.709108+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-47731784068-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/47731784068/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `8c789ccfafd0210890850faae8485738b23ac119` — kirimasim 0.6.0 (commit 8c789ccfafd0), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261207-bbb60a4
- `icarus_devel`: `226425ac942273394127294639eb044a83f5ee85` — Icarus Verilog version 14.0 (devel) (226425a)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0063673 | 2.5427 | 2.5363 | 0.0039869 | 34.484 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0057276 | 5.0394 | 5.0336 | 0.018552 | 28.445 | 0.50388 |  |
| casez_struct (N=5000000) | icarus | measured | 0.004248 | 0.0027541 | 5.5504 | 5.5477 | 0.007766 | 7.375 | 0.45719 |  |
| casez_struct (N=5000000) | verilator | measured | 4.7826 | 0.0013231 | 0.029734 | 0.028411 | 0.00015424 | 3.8008 | 89.273 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0037369 | 0.0027029 | 4.9234 | 4.9207 | 0.011003 | 7.5781 | 0.51545 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0059489 | 3.9391 | 3.9331 | 0.024039 | 34.422 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0052415 | 13.569 | 13.564 | 0.068219 | 28.531 | 0.28997 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0041972 | 0.0026703 | 19.422 | 19.419 | 0.013779 | 7.4062 | 0.20254 |  |
| comb_chain (N=3000000) | verilator | measured | 5.5644 | 0.0013417 | 0.32466 | 0.32331 | 0.00071674 | 3.8477 | 12.165 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0038005 | 0.0024151 | 10.895 | 10.893 | 0.012421 | 7.6133 | 0.36107 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0063463 | 4.4027 | 4.3964 | 0.0058493 | 36.48 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0053834 | 5.5702 | 5.5648 | 0.0076125 | 28.328 | 0.79004 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0042261 | 0.0028389 | 10.4 | 10.397 | 0.0097677 | 7.4023 | 0.42286 |  |
| dyn_queue (N=4000000) | verilator | measured | 5.0703 | 0.0013398 | 0.10568 | 0.10434 | 0.00079345 | 3.8242 | 42.135 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0039126 | 0.0027717 | 9.6232 | 9.6204 | 0.023252 | 7.6602 | 0.45698 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0060745 | 5.7429 | 5.7368 | 0.0038431 | 34.473 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0052082 | 6.9774 | 6.9722 | 0.033574 | 28.293 | 0.82282 |  |
| fork_join (N=4000000) | icarus | measured | 0.0054128 | 0.0026414 | 8.9956 | 8.9929 | 0.021732 | 7.3555 | 0.63793 |  |
| fork_join (N=4000000) | verilator | measured | 5.7098 | 0.001314 | 1.7683 | 1.767 | 0.0041836 | 3.8555 | 3.2466 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0035653 | 0.0024215 | 6.6483 | 6.6459 | 0.0079466 | 7.5898 | 0.86321 |  |
| func_call (N=1500000) | latest | measured | — | 0.0058496 | 4.4035 | 4.3976 | 0.0064353 | 34.41 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0051885 | 6.7637 | 6.7586 | 0.014678 | 28.383 | 0.65068 |  |
| func_call (N=1500000) | icarus | measured | 0.0041076 | 0.0027616 | 15.216 | 15.213 | 0.043791 | 7.3672 | 0.28907 |  |
| func_call (N=1500000) | verilator | measured | 4.8809 | 0.0013737 | 0.0084769 | 0.0071032 | 1.6832e-05 | 0.31641 | 619.11 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.003898 | 0.00254 | 10.594 | 10.591 | 0.033778 | 7.5508 | 0.41521 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0083176 | 4.9122 | 4.9039 | 0.0091547 | 36.562 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0063701 | 7.6721 | 7.6657 | 0.012033 | 28.379 | 0.63972 |  |
| gate_udp (N=400000) | icarus | measured | 0.0068347 | 0.0036121 | 4.9277 | 4.9241 | 0.012969 | 7.457 | 0.9959 |  |
| gate_udp (N=400000) | verilator | measured | 5.7262 | 0.001333 | 0.063467 | 0.062134 | 0.00020654 | 3.8164 | 78.925 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0052888 | 0.0033508 | 4.6594 | 4.6561 | 0.0041351 | 7.6875 | 1.0532 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0071287 | 3.5151 | 3.5079 | 0.0082054 | 36.418 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0066048 | 7.315 | 7.3084 | 0.044062 | 28.395 | 0.47999 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0039218 | 0.0031647 | 6.0883 | 6.0851 | 0.011572 | 7.4219 | 0.57648 |  |
| mem_rw (N=4000000) | verilator | measured | 5.7203 | 0.0013621 | 0.98213 | 0.98077 | 0.0023298 | 3.8555 | 3.5767 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0040259 | 0.0032173 | 4.1333 | 4.13 | 0.0059279 | 7.6289 | 0.84937 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0055465 | 0.082888 | 0.077341 | 0.00083834 | 110.48 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0046869 | 0.15425 | 0.14956 | 0.0025198 | 124.45 | 0.51713 |  |
| nba_burst (N=500000) | icarus | measured | 0.0043143 | 0.0023176 | 0.1702 | 0.16788 | 0.00071408 | 33.852 | 0.46068 |  |
| nba_burst (N=500000) | verilator | measured | 5.516 | 0.0012554 | 0.0013484 | 9.3026e-05 | 1.4235e-05 | 0.3125 | 831.39 | short incremental time; sensitive to timing noise; incremental time is close to observed dispersion |
| nba_burst (N=500000) | icarus_devel | measured | 0.0035335 | 0.0023841 | 0.16647 | 0.16408 | 0.00010417 | 34.039 | 0.47135 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.006601 | 12.009 | 12.002 | 0.010514 | 36.457 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0059877 | 35.972 | 35.966 | 0.22378 | 28.215 | 0.33372 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0051951 | 0.002989 | 34.783 | 34.78 | 0.099145 | 7.4922 | 0.3451 |  |
| nba_shift (N=1000000) | verilator | measured | 5.7106 | 0.0013037 | 0.28693 | 0.28563 | 0.00077043 | 3.8125 | 42.022 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0041363 | 0.0029699 | 32.985 | 32.982 | 0.030981 | 7.6953 | 0.36391 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.010161 | 5.6843 | 5.6742 | 0.0035934 | 38.59 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0071068 | 10.486 | 10.479 | 0.024044 | 30.359 | 0.54148 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0054061 | 0.0037975 | 8.6518 | 8.648 | 0.0068337 | 7.832 | 0.65613 |  |
| proc_wait (N=1000000) | verilator | measured | 7.3318 | 0.0014163 | 2.9484 | 2.947 | 0.0082655 | 3.9648 | 1.9254 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0050033 | 0.003551 | 7.8471 | 7.8436 | 0.015588 | 8.1602 | 0.72342 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0053399 | 3.3389 | 3.3335 | 0.0081713 | 36.5 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0047179 | 5.839 | 5.8343 | 0.0093723 | 28.316 | 0.57137 |  |
| string_fmt (N=500000) | icarus | measured | 0.0046085 | 0.0027099 | 15.158 | 15.155 | 0.092261 | 7.4023 | 0.21996 |  |
| string_fmt (N=500000) | verilator | measured | 4.9252 | 0.0013002 | 0.20065 | 0.19935 | 0.00078738 | 3.9258 | 16.722 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0038837 | 0.0026899 | 11.451 | 11.449 | 0.037656 | 7.6445 | 0.29117 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0056932 | 2.4298 | 2.4241 | 0.045739 | 34.449 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0055955 | 7.145 | 7.1394 | 0.01641 | 28.387 | 0.33954 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0049924 | 0.002687 | 14.62 | 14.618 | 0.029313 | 7.3281 | 0.16583 |  |
| wide_arith (N=1500000) | verilator | measured | 4.8391 | 0.0013015 | 0.12105 | 0.11975 | 0.00086578 | 3.8281 | 20.243 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.003682 | 0.0024981 | 2.6891 | 2.6867 | 0.0058275 | 7.5312 | 0.90228 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.006236 | 0.86352 | 0.85728 | 0.0017027 | 34.578 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0053013 | 1.7417 | 1.7364 | 0.0030292 | 28.594 | 0.49371 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0041713 | 0.0028388 | 3.208 | 3.2051 | 0.0068636 | 7.3516 | 0.26747 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0038996 | 0.0027055 | 2.1837 | 2.181 | 0.0064515 | 7.6172 | 0.39307 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0069965 | 0.39066 | 0.38366 | 0.0052507 | 34.562 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0054466 | 0.77669 | 0.77124 | 0.00079962 | 28.461 | 0.49746 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0050351 | 0.0026996 | 0.55753 | 0.55483 | 0.0013677 | 7.4453 | 0.69149 |  |
| fifo_stream (N=200000) | verilator | measured | 5.7698 | 0.0013363 | 0.063722 | 0.062386 | 0.00017284 | 3.8164 | 6.1498 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0042889 | 0.0027024 | 0.47313 | 0.47043 | 0.00022193 | 7.6133 | 0.81555 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.006316 | 0.37686 | 0.37054 | 0.0018998 | 34.523 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0058617 | 0.71001 | 0.70414 | 0.0026627 | 28.543 | 0.52623 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0050136 | 0.002889 | 0.33442 | 0.33153 | 0.00072979 | 7.4414 | 1.1177 |  |
| uart_loopback (N=20000) | verilator | measured | 5.6454 | 0.0013695 | 0.074304 | 0.072935 | 0.00017999 | 3.8516 | 5.0805 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0040604 | 0.0028167 | 0.27984 | 0.27702 | 0.00026096 | 7.6406 | 1.3376 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0072745 | 0.87212 | 0.86484 | 0.00070859 | 34.535 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0059736 | 2.1488 | 2.1428 | 0.003718 | 28.484 | 0.4036 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0055741 | 0.0029842 | 0.73134 | 0.72836 | 0.0031062 | 7.4961 | 1.1874 |  |
| bus_fabric (N=150000) | verilator | measured | 5.5733 | 0.0012982 | 0.081516 | 0.080217 | 8.8046e-05 | 3.8555 | 10.781 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0044561 | 0.0028805 | 0.62669 | 0.62381 | 0.0018031 | 7.7031 | 1.3864 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.014825 | 5.0124 | 4.9976 | 0.0036664 | 42.602 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.010038 | 11.363 | 11.353 | 0.025068 | 36.473 | 0.44021 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.0096018 | 0.009013 | 26.087 | 26.078 | 0.049221 | 8.2539 | 0.19164 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 5.569 | 0.0013148 | 0.02713 | 0.025815 | 0.00011332 | 3.8516 | 193.59 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.0088656 | 0.0084795 | 7.8578 | 7.8494 | 0.0082351 | 8.5508 | 0.63668 |  |
| event_fanout (N=50000) | latest | measured | — | 0.019552 | 2.3992 | 2.3796 | 0.003614 | 42.469 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.012702 | 2.9121 | 2.8994 | 0.0055786 | 42.547 | 0.82074 |  |
| event_fanout (N=50000) | icarus | measured | 0.01047 | 0.0073669 | 3.451 | 3.4436 | 0.0051065 | 9.1172 | 0.69102 |  |
| event_fanout (N=50000) | verilator | measured | 6.0109 | 0.001343 | 0.055215 | 0.053872 | 0.00013157 | 3.875 | 44.172 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.0098298 | 0.0070764 | 3.0818 | 3.0747 | 0.0065898 | 9.3359 | 0.77394 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0056518 | 4.3764 | 4.3708 | 0.030219 | 34.414 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0054744 | 10.262 | 10.257 | 0.036814 | 28.305 | 0.42613 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0041547 | 0.002675 | 23.954 | 23.952 | 0.027946 | 7.3359 | 0.18248 |  |
| word_boundary (N=4000000) | verilator | measured | 5.0337 | 0.0013383 | 0.037944 | 0.036606 | 0.00018899 | 3.8047 | 119.4 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0038437 | 0.0025587 | 8.3308 | 8.3282 | 0.037786 | 7.5625 | 0.52481 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0058346 | 0.12656 | 0.12073 | 0.0017931 | 34.43 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0050827 | 1.1771 | 1.172 | 0.00051266 | 28.48 | 0.10301 |  |
| wide_divide (N=80000) | icarus | measured | 0.0038495 | 0.002371 | 1.0797 | 1.0773 | 0.0010516 | 7.3438 | 0.11206 |  |
| wide_divide (N=80000) | verilator | measured | 4.9701 | 0.0013434 | 0.009526 | 0.0081826 | 2.5921e-05 | 0.31641 | 14.754 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0039145 | 0.0022154 | 0.54007 | 0.53785 | 0.00025498 | 7.5508 | 0.22446 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0054506 | 1.6913 | 1.6858 | 0.0045589 | 34.41 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0049425 | 6.1359 | 6.131 | 0.0081447 | 28.359 | 0.27497 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0050117 | 0.00273 | 8.9414 | 8.9387 | 0.018868 | 7.3398 | 0.1886 |  |
| packed_slice (N=1500000) | verilator | measured | 4.9242 | 0.001306 | 0.09326 | 0.091954 | 0.00014737 | 3.8359 | 18.333 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0037843 | 0.0025934 | 3.3425 | 3.3399 | 0.0021571 | 7.5742 | 0.50475 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.041906 | 2.5204 | 2.4784 | 0.00576 | 44.48 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.048835 | 5.1837 | 5.1348 | 0.0071339 | 42.539 | 0.48268 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.004158 | 0.026013 | 12.382 | 12.356 | 0.024159 | 7.8594 | 0.20059 |  |
| memory_scatter (N=5000000) | verilator | measured | 4.8471 | 0.0014156 | 0.0083809 | 0.0069652 | 2.7905e-05 | 0.31641 | 355.83 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0037414 | 0.016832 | 6.9375 | 6.9207 | 0.0073011 | 8.125 | 0.35812 |  |
| clock_domains (N=20000) | latest | measured | — | 0.005234 | 0.12811 | 0.12287 | 0.0065613 | 34.477 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0051283 | 0.2221 | 0.21698 | 0.0047641 | 28.445 | 0.5663 |  |
| clock_domains (N=20000) | icarus | measured | 0.0044982 | 0.002699 | 0.10889 | 0.10619 | 0.00043084 | 7.3789 | 1.1571 |  |
| clock_domains (N=20000) | verilator | measured | 5.5442 | 0.0012521 | 0.073686 | 0.072434 | 3.1796e-05 | 3.8516 | 1.6963 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0037382 | 0.0025181 | 0.097881 | 0.095363 | 3.9497e-05 | 7.5781 | 1.2885 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0062098 | 0.1182 | 0.11199 | 0.0016032 | 34.586 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0055159 | 0.17127 | 0.16575 | 0.0010893 | 28.543 | 0.67564 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0043248 | 0.0026581 | 0.24076 | 0.2381 | 0.00066642 | 7.293 | 0.47035 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0036621 | 0.0025415 | 0.22535 | 0.22281 | 0.0012179 | 7.5859 | 0.50263 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0063693 | 0.16444 | 0.15807 | 0.00013043 | 34.551 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0060329 | 0.34619 | 0.34016 | 0.002063 | 28.531 | 0.4647 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0042156 | 0.0028101 | 0.47458 | 0.47177 | 0.00014366 | 7.375 | 0.33506 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0038113 | 0.0028545 | 0.46029 | 0.45743 | 0.00048877 | 7.6133 | 0.34556 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.5145; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.49371; 1/1; fourstate_mix
- **icarus-common**: 0.39795; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.26747; 1/1; fourstate_mix
- **verilator-common**: 30.268; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.46271; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.53718; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.39955; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.34802; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 27.088; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.58043; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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

2 runs; 2026-12-02T17:20:20.036833+00:00 → 2026-12-07T03:01:03.380331+00:00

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
