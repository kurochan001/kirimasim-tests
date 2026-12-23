# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-23 JST — 0.57415** (25/25; complete)

[Raw / 生データ](runs/actions-51208604372-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/51208604372/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-51208604372-1` — complete
2026-12-23T03:21:11.743853+00:00 → 2026-12-23T04:04:43.417102+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-51208604372-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/51208604372/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `a1786103c6a7b8c765ad1a50c5146551c07f8acb` — kirimasim 0.7.1 (commit a1786103c6a7), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261223-bbb60a4
- `icarus_devel`: `eb2f75a2a2dc3ef110a323b0e32b08f162b05eae` — Icarus Verilog version 14.0 (devel) (eb2f75a)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.004947 | 2.033 | 2.0281 | 0.0048217 | 35.426 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0047981 | 4.0151 | 4.0103 | 0.045331 | 28.418 | 0.50572 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0046097 | 0.0030785 | 4.6436 | 4.6405 | 0.011327 | 7.3633 | 0.43704 |  |
| casez_struct (N=5000000) | verilator | measured | 4.2628 | 0.001539 | 0.025189 | 0.02365 | 0.00027813 | 3.8047 | 85.756 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0044838 | 0.0028086 | 4.39 | 4.3872 | 0.01304 | 7.668 | 0.46228 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0054144 | 3.2907 | 3.2853 | 0.074293 | 35.367 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0047761 | 10.832 | 10.827 | 0.19917 | 28.449 | 0.30344 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0053603 | 0.00323 | 16.846 | 16.842 | 0.15972 | 7.4023 | 0.19506 |  |
| comb_chain (N=3000000) | verilator | measured | 5.0848 | 0.0015781 | 0.24979 | 0.24821 | 0.0031736 | 3.8398 | 13.236 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0044349 | 0.002829 | 9.6913 | 9.6885 | 0.16625 | 7.7344 | 0.33909 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.005057 | 3.5144 | 3.5094 | 0.010453 | 37.621 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0046032 | 4.3833 | 4.3787 | 0.0018328 | 28.309 | 0.80147 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0079241 | 0.0032704 | 9.3571 | 9.3538 | 0.043701 | 7.3672 | 0.37518 |  |
| dyn_queue (N=4000000) | verilator | measured | 4.4381 | 0.0016566 | 0.091514 | 0.089858 | 0.00061427 | 3.8516 | 39.055 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0043907 | 0.0032885 | 8.5905 | 8.5872 | 0.039745 | 7.957 | 0.40868 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0049942 | 5.2205 | 5.2156 | 0.07407 | 35.457 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0044126 | 6.3379 | 6.3335 | 0.0058029 | 28.266 | 0.82349 |  |
| fork_join (N=4000000) | icarus | measured | 0.0054859 | 0.0031459 | 7.0151 | 7.012 | 0.051942 | 7.3555 | 0.74381 |  |
| fork_join (N=4000000) | verilator | measured | 5.1439 | 0.0016456 | 1.1971 | 1.1955 | 0.0037064 | 3.8164 | 4.3627 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0044205 | 0.0029258 | 5.1664 | 5.1635 | 0.051304 | 7.7109 | 1.0101 |  |
| func_call (N=1500000) | latest | measured | — | 0.0043791 | 3.5214 | 3.5171 | 0.0047988 | 35.375 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0039739 | 5.6649 | 5.6609 | 0.014387 | 28.359 | 0.62129 |  |
| func_call (N=1500000) | icarus | measured | 0.0047351 | 0.0030455 | 12.944 | 12.941 | 0.14142 | 7.3516 | 0.27177 |  |
| func_call (N=1500000) | verilator | measured | 4.1916 | 0.0015132 | 0.0071554 | 0.0056422 | 0.00010676 | 0.47266 | 623.35 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0043375 | 0.002754 | 8.2087 | 8.2059 | 0.031239 | 7.7188 | 0.4286 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0060203 | 3.9313 | 3.9253 | 0.070142 | 37.535 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.004922 | 6.3439 | 6.339 | 0.039604 | 28.305 | 0.61923 |  |
| gate_udp (N=400000) | icarus | measured | 0.0070311 | 0.0036628 | 4.1354 | 4.1317 | 0.0077261 | 7.4609 | 0.95003 |  |
| gate_udp (N=400000) | verilator | measured | 4.809 | 0.0015511 | 0.045137 | 0.043586 | 0.00030632 | 3.8555 | 90.058 | short incremental time; sensitive to timing noise |
| gate_udp (N=400000) | icarus_devel | measured | 0.0053902 | 0.0033896 | 3.8654 | 3.862 | 0.011254 | 7.875 | 1.0164 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0068827 | 2.9566 | 2.9497 | 0.024467 | 37.512 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.006091 | 5.7499 | 5.7438 | 0.030474 | 28.273 | 0.51355 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0045224 | 0.0035135 | 5.3948 | 5.3913 | 0.041026 | 7.4375 | 0.54713 |  |
| mem_rw (N=4000000) | verilator | measured | 4.8771 | 0.0015281 | 0.76068 | 0.75916 | 0.0099463 | 3.8594 | 3.8855 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0042986 | 0.0031927 | 3.7966 | 3.7934 | 0.040292 | 7.7656 | 0.7776 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0047402 | 0.061495 | 0.056755 | 0.00018807 | 111.35 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0039799 | 0.12191 | 0.11793 | 0.00019583 | 124.52 | 0.48124 |  |
| nba_burst (N=500000) | icarus | measured | 0.0054843 | 0.0027079 | 0.13874 | 0.13603 | 0.0023138 | 33.785 | 0.41723 |  |
| nba_burst (N=500000) | verilator | measured | 4.8632 | 0.0013162 | 0.0014326 | 0.00011641 | 7.3141e-05 | 0.35547 | 487.56 | short incremental time; sensitive to timing noise; incremental time is close to observed dispersion |
| nba_burst (N=500000) | icarus_devel | measured | 0.0041424 | 0.0025332 | 0.13225 | 0.12971 | 0.00055524 | 33.758 | 0.43755 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0058494 | 10.075 | 10.069 | 0.015448 | 35.598 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0047272 | 28.912 | 28.908 | 0.27357 | 28.371 | 0.34832 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0056976 | 0.0033554 | 28.04 | 28.037 | 0.32758 | 7.4531 | 0.35914 |  |
| nba_shift (N=1000000) | verilator | measured | 4.9851 | 0.001616 | 0.22785 | 0.22624 | 0.0021635 | 3.8555 | 44.507 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0088163 | 0.0032794 | 26.735 | 26.731 | 0.12943 | 7.8477 | 0.37668 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.008069 | 4.9412 | 4.9331 | 0.028187 | 39.57 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0062872 | 8.9879 | 8.9816 | 0.052092 | 30.336 | 0.54924 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0076871 | 0.0045076 | 7.0632 | 7.0587 | 0.010244 | 7.8359 | 0.69887 |  |
| proc_wait (N=1000000) | verilator | measured | 7.4825 | 0.0017794 | 2.3886 | 2.3868 | 0.011837 | 3.9844 | 2.0668 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0058926 | 0.0043032 | 6.6254 | 6.6211 | 0.090465 | 8.2305 | 0.74506 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0058665 | 2.7751 | 2.7692 | 0.050512 | 37.48 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0043232 | 4.6542 | 4.6499 | 0.07215 | 28.418 | 0.59555 |  |
| string_fmt (N=500000) | icarus | measured | 0.0061215 | 0.0032242 | 12.918 | 12.915 | 0.11831 | 7.4023 | 0.21442 |  |
| string_fmt (N=500000) | verilator | measured | 5.1648 | 0.0016277 | 0.12901 | 0.12738 | 0.00098763 | 3.9531 | 21.74 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.004942 | 0.003139 | 10.223 | 10.22 | 0.030653 | 7.7344 | 0.27096 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0050166 | 1.9025 | 1.8975 | 0.015152 | 35.484 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0041678 | 6.3223 | 6.3181 | 0.068123 | 28.316 | 0.30033 |  |
| wide_arith (N=1500000) | icarus | measured | 0.005258 | 0.0029486 | 12.37 | 12.367 | 0.031416 | 7.3281 | 0.15343 |  |
| wide_arith (N=1500000) | verilator | measured | 4.2648 | 0.0015511 | 0.082118 | 0.080566 | 0.0015215 | 3.8359 | 23.552 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0043636 | 0.0026808 | 2.0769 | 2.0742 | 0.018692 | 7.6797 | 0.91482 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0059739 | 0.73051 | 0.72454 | 0.0090234 | 35.617 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.004178 | 1.4083 | 1.4042 | 0.0074991 | 28.605 | 0.51599 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0053915 | 0.0030929 | 2.6074 | 2.6043 | 0.025629 | 7.3125 | 0.27821 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0043704 | 0.0030844 | 1.7733 | 1.7702 | 0.035821 | 7.7109 | 0.4093 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.006185 | 0.34517 | 0.33899 | 0.0012747 | 35.539 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0043982 | 0.64883 | 0.64443 | 0.011851 | 28.531 | 0.52603 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0051689 | 0.0028508 | 0.45969 | 0.45684 | 0.0024232 | 7.4492 | 0.74203 |  |
| fifo_stream (N=200000) | verilator | measured | 4.9863 | 0.0013606 | 0.053341 | 0.051981 | 0.00059958 | 3.8516 | 6.5214 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0048511 | 0.0027375 | 0.3904 | 0.38766 | 0.0034304 | 7.7656 | 0.87444 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0058449 | 0.37088 | 0.36504 | 0.0050133 | 35.508 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0045902 | 0.61987 | 0.61528 | 0.0091985 | 28.48 | 0.59329 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0053464 | 0.0031712 | 0.28151 | 0.27834 | 0.0036144 | 7.4375 | 1.3115 |  |
| uart_loopback (N=20000) | verilator | measured | 5.1015 | 0.0013316 | 0.064103 | 0.062771 | 0.00060619 | 3.8438 | 5.8154 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0047407 | 0.0030422 | 0.23236 | 0.22932 | 0.0017789 | 7.8242 | 1.5918 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0062268 | 0.82887 | 0.82264 | 0.0096574 | 35.621 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0056306 | 1.8117 | 1.806 | 0.0091511 | 28.48 | 0.4555 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0065066 | 0.0031789 | 0.59502 | 0.59184 | 0.0023505 | 7.5 | 1.39 |  |
| bus_fabric (N=150000) | verilator | measured | 5.1721 | 0.0014431 | 0.066483 | 0.06504 | 0.00060997 | 3.8516 | 12.648 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0055643 | 0.0032353 | 0.51608 | 0.51285 | 0.0023022 | 7.8672 | 1.6041 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.0095031 | 4.0529 | 4.0434 | 0.0099012 | 41.555 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.0091202 | 9.9771 | 9.9679 | 0.11988 | 36.383 | 0.40564 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.012128 | 0.0088136 | 22.831 | 22.823 | 0.12828 | 8.2773 | 0.17717 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 5.3466 | 0.0015851 | 0.02264 | 0.021055 | 8.8303e-05 | 3.8203 | 192.04 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.0096208 | 0.0081199 | 6.3161 | 6.308 | 0.016027 | 8.6641 | 0.641 |  |
| event_fanout (N=50000) | latest | measured | — | 0.011294 | 1.6611 | 1.6498 | 0.0099765 | 43.652 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.010843 | 2.45 | 2.4392 | 0.03124 | 42.422 | 0.67636 |  |
| event_fanout (N=50000) | icarus | measured | 0.0099603 | 0.0070993 | 2.818 | 2.8109 | 0.013651 | 9.1133 | 0.58692 |  |
| event_fanout (N=50000) | verilator | measured | 5.1601 | 0.0015912 | 0.04879 | 0.047199 | 0.00061705 | 3.8398 | 34.954 | short incremental time; sensitive to timing noise |
| event_fanout (N=50000) | icarus_devel | measured | 0.010108 | 0.0068658 | 2.5993 | 2.5924 | 0.020815 | 9.375 | 0.63639 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.0054455 | 3.3137 | 3.3082 | 0.038397 | 35.414 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0040364 | 7.7025 | 7.6985 | 0.01565 | 28.355 | 0.42973 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0048666 | 0.0030749 | 19.537 | 19.534 | 0.13176 | 7.3359 | 0.16936 |  |
| word_boundary (N=4000000) | verilator | measured | 4.2524 | 0.0015747 | 0.03573 | 0.034156 | 0.00054607 | 3.8047 | 96.858 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0041892 | 0.0030619 | 6.4498 | 6.4467 | 0.022436 | 7.6641 | 0.51317 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0049173 | 0.10204 | 0.097121 | 0.0012434 | 35.555 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0047307 | 1.0435 | 1.0388 | 0.0087955 | 28.48 | 0.093493 |  |
| wide_divide (N=80000) | icarus | measured | 0.0043679 | 0.0026314 | 0.85393 | 0.8513 | 0.0056825 | 7.3477 | 0.11409 |  |
| wide_divide (N=80000) | verilator | measured | 4.0605 | 0.0014522 | 0.0073494 | 0.0058972 | 0.00010904 | 0.48047 | 16.469 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0041136 | 0.0025724 | 0.49552 | 0.49295 | 0.0078171 | 7.668 | 0.19702 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0049997 | 1.3505 | 1.3455 | 0.011793 | 35.488 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0042071 | 4.6485 | 4.6443 | 0.0013551 | 28.324 | 0.28971 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0052201 | 0.002991 | 6.6017 | 6.5988 | 0.037117 | 7.3438 | 0.2039 |  |
| packed_slice (N=1500000) | verilator | measured | 4.1139 | 0.001553 | 0.046966 | 0.045413 | 0.00016611 | 3.8047 | 29.629 | short incremental time; sensitive to timing noise |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0040692 | 0.0029755 | 2.7012 | 2.6982 | 0.01149 | 7.7148 | 0.49867 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.033036 | 2.1372 | 2.1042 | 0.019986 | 43.461 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.041997 | 4.0847 | 4.0427 | 0.041415 | 42.535 | 0.52049 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0093227 | 0.023039 | 10.812 | 10.789 | 0.044855 | 7.8398 | 0.19504 |  |
| memory_scatter (N=5000000) | verilator | measured | 4.1845 | 0.0016181 | 0.0084414 | 0.0068233 | 0.00032677 | 0.47656 | 308.38 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0043454 | 0.014377 | 5.9822 | 5.9678 | 0.028893 | 8.1875 | 0.35259 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0046984 | 0.095001 | 0.090303 | 0.0017818 | 35.355 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0040217 | 0.16901 | 0.16499 | 0.0013591 | 28.492 | 0.54732 |  |
| clock_domains (N=20000) | icarus | measured | 0.010151 | 0.0028803 | 0.086029 | 0.083149 | 0.0022144 | 7.4141 | 1.086 |  |
| clock_domains (N=20000) | verilator | measured | 5.0177 | 0.0012057 | 0.0574 | 0.056194 | 0.0014958 | 3.8203 | 1.607 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0043154 | 0.0030035 | 0.082205 | 0.079202 | 0.0012235 | 7.7734 | 1.1402 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0054636 | 0.093108 | 0.087645 | 0.0021026 | 35.613 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0040874 | 0.13108 | 0.127 | 0.00080779 | 28.605 | 0.69013 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0044519 | 0.0024071 | 0.18819 | 0.18579 | 0.00029971 | 7.3477 | 0.47175 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0041047 | 0.0023195 | 0.17464 | 0.17232 | 0.00083052 | 7.6992 | 0.50863 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0051619 | 0.13475 | 0.12959 | 0.0015973 | 35.547 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0045314 | 0.27707 | 0.27254 | 0.0081159 | 28.422 | 0.47548 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0050218 | 0.0030721 | 0.36746 | 0.36439 | 0.0037832 | 7.4258 | 0.35563 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0072698 | 0.002995 | 0.35447 | 0.35147 | 0.0023763 | 7.8008 | 0.3687 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.51265; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.51599; 1/1; fourstate_mix
- **icarus-common**: 0.38783; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.27821; 1/1; fourstate_mix
- **verilator-common**: 31.539; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.46236; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.55323; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.39533; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.36005; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 28.077; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.57415; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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

### `57bedc1a80739d70`

1 runs; 2026-12-23T03:21:11.743853+00:00 → 2026-12-23T03:21:11.743853+00:00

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

7 runs; 2026-12-02T17:20:20.036833+00:00 → 2026-12-22T03:00:38.102220+00:00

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
