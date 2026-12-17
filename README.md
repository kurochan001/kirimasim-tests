# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-17 JST — 0.59666** (25/25; incomplete)

[Raw / 生データ](runs/actions-49950403192-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/49950403192/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-49950403192-1` — incomplete
2026-12-17T02:24:27.932214+00:00 → 2026-12-17T03:22:23.009536+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-49950403192-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/49950403192/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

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

- `latest`: `00e538d1f0302aa57aabc996401124dbfff8221a` — kirimasim 0.6.2 (commit 00e538d1f030), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261217-bbb60a4
- `icarus_devel`: `bf28ba1fc08cfb9dbf51dd9d2ce6502e2b48ebb8` — Icarus Verilog version 14.0 (devel) (bf28ba1)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0051052 | 2.8791 | 2.874 | 0.006222 | 34.848 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0048071 | 5.7846 | 5.7798 | 0.054099 | 28.484 | 0.49725 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0060311 | 0.0033602 | 6.3851 | 6.3818 | 0.061795 | 7.3633 | 0.45034 |  |
| casez_struct (N=5000000) | verilator | measured | 5.3274 | 0.0015951 | 0.025179 | 0.023584 | 3.2191e-05 | 3.8008 | 121.86 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0047459 | 0.0031521 | 6.1538 | 6.1506 | 0.0090355 | 7.6641 | 0.46727 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0053208 | 4.8322 | 4.8269 | 0.069163 | 34.762 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.0047839 | 15.715 | 15.71 | 0.060596 | 28.543 | 0.30724 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0056192 | 0.0033758 | 20.741 | 20.737 | 0.012933 | 7.4375 | 0.23276 |  |
| comb_chain (N=3000000) | verilator | measured | 6.1645 | 0.0016264 | 0.35616 | 0.35453 | 0.00077666 | 3.8477 | 13.615 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.004706 | 0.003078 | 13.249 | 13.246 | 0.037925 | 7.6875 | 0.36441 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0051315 | 5.2131 | 5.2079 | 0.0099058 | 36.812 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0047452 | 6.1562 | 6.1514 | 0.022398 | 28.277 | 0.84662 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0059934 | 0.0033125 | 10.844 | 10.84 | 0.023557 | 7.3672 | 0.48042 |  |
| dyn_queue (N=4000000) | verilator | measured | 5.4108 | 0.001621 | 0.1231 | 0.12148 | 4.2464e-05 | 3.8477 | 42.872 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0045542 | 0.0033952 | 10.57 | 10.566 | 0.039449 | 7.8359 | 0.49289 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0048782 | 6.7994 | 6.7945 | 0.0098079 | 34.816 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0046509 | 8.4038 | 8.3991 | 0.025317 | 28.316 | 0.80896 |  |
| fork_join (N=4000000) | icarus | measured | 0.0058275 | 0.0031617 | 9.7102 | 9.707 | 0.074775 | 7.3906 | 0.69996 |  |
| fork_join (N=4000000) | verilator | measured | 6.2992 | 0.0016236 | 1.7976 | 1.7959 | 0.010095 | 3.8164 | 3.7833 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.004465 | 0.0027734 | 7.1143 | 7.1115 | 0.07784 | 7.668 | 0.95542 |  |
| func_call (N=1500000) | latest | measured | — | 0.0054912 | 5.1114 | 5.1059 | 0.020653 | 34.875 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0048325 | 8.1525 | 8.1477 | 0.024606 | 28.402 | 0.62668 |  |
| func_call (N=1500000) | icarus | measured | 0.0055504 | 0.0033006 | 16.746 | 16.743 | 0.020199 | 7.3516 | 0.30496 |  |
| func_call (N=1500000) | verilator | measured | 5.3276 | 0.0016345 | 0.0091931 | 0.0075586 | 9.6316e-05 | 0.48828 | 675.51 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0044722 | 0.0032094 | 11.959 | 11.956 | 0.0097584 | 7.6797 | 0.42706 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0060965 | 5.2429 | 5.2368 | 0.00754 | 36.785 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0052525 | 8.8226 | 8.8174 | 0.057257 | 28.273 | 0.59392 |  |
| gate_udp (N=400000) | icarus | measured | 0.0068142 | 0.0046129 | 5.2269 | 5.2223 | 0.026396 | 7.4258 | 1.0028 |  |
| gate_udp (N=400000) | verilator | measured | 6.3366 | 0.0016207 | 0.062911 | 0.06129 | 0.00013528 | 3.8164 | 85.443 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0060637 | 0.0044126 | 5.016 | 5.0116 | 0.020664 | 7.8125 | 1.0449 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0072974 | 4.2367 | 4.2294 | 0.0059268 | 36.926 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0064733 | 8.2262 | 8.2197 | 0.013616 | 28.395 | 0.51454 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0056787 | 0.0037726 | 6.8428 | 6.839 | 0.037355 | 7.3906 | 0.61842 |  |
| mem_rw (N=4000000) | verilator | measured | 6.1728 | 0.0016428 | 1.0522 | 1.0505 | 0.0039149 | 3.8164 | 4.0259 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0045808 | 0.0039344 | 5.2611 | 5.2572 | 0.017482 | 7.6992 | 0.80449 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0053071 | 0.089717 | 0.08441 | 0.0019289 | 110.8 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0043028 | 0.16666 | 0.16236 | 0.00081818 | 124.5 | 0.51991 |  |
| nba_burst (N=500000) | icarus | measured | 0.0052938 | 0.002787 | 0.18898 | 0.1862 | 0.00024494 | 33.836 | 0.45334 |  |
| nba_burst (N=500000) | verilator | incomparable | 6.4253 | 0.0016096 | 0.0015514 | — | 6.4015e-05 | 0.55078 | — | non-positive or non-finite incremental elapsed time |
| nba_burst (N=500000) | icarus_devel | measured | 0.0043955 | 0.0027513 | 0.18591 | 0.18316 | 0.00072444 | 34.129 | 0.46086 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0056022 | 15.161 | 15.156 | 0.011953 | 35.004 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0050475 | 40.091 | 40.086 | 0.17125 | 28.418 | 0.37808 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0063552 | 0.0036552 | 37.299 | 37.295 | 0.12095 | 7.457 | 0.40638 |  |
| nba_shift (N=1000000) | verilator | measured | 6.5582 | 0.0016198 | 0.30835 | 0.30673 | 0.00077907 | 3.8125 | 49.411 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0050905 | 0.0037479 | 37.872 | 37.868 | 0.99264 | 7.7773 | 0.40022 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.0067875 | 6.9302 | 6.9235 | 0.012641 | 38.812 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0061174 | 13.022 | 13.016 | 0.1617 | 30.289 | 0.53194 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0064363 | 0.0046689 | 8.1439 | 8.1393 | 0.017912 | 7.8203 | 0.85062 |  |
| proc_wait (N=1000000) | verilator | measured | 8.07 | 0.0016839 | 3.0753 | 3.0736 | 0.023617 | 3.9492 | 2.2525 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0062178 | 0.0044843 | 7.6406 | 7.6362 | 0.019724 | 8.1875 | 0.90667 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0049646 | 3.837 | 3.8321 | 0.0086849 | 36.77 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.0045103 | 7.0118 | 7.0073 | 0.15267 | 28.355 | 0.54686 |  |
| string_fmt (N=500000) | icarus | measured | 0.0050774 | 0.0032706 | 16.807 | 16.804 | 0.062127 | 7.4023 | 0.22804 |  |
| string_fmt (N=500000) | verilator | measured | 5.3171 | 0.0016491 | 0.22021 | 0.21856 | 0.00056122 | 3.9492 | 17.533 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0046089 | 0.0033533 | 13.743 | 13.739 | 0.14135 | 7.7578 | 0.27891 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.005573 | 2.7147 | 2.7091 | 0.023017 | 34.742 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.0042696 | 7.6817 | 7.6774 | 0.033033 | 28.398 | 0.35287 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0058023 | 0.0031985 | 13.258 | 13.255 | 0.065576 | 7.293 | 0.20438 |  |
| wide_arith (N=1500000) | verilator | measured | 5.3852 | 0.0016089 | 0.12278 | 0.12117 | 2.4972e-05 | 3.8359 | 22.358 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0044864 | 0.0026956 | 3.0788 | 3.0761 | 0.016897 | 7.6445 | 0.8807 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0060116 | 0.94958 | 0.94357 | 0.0016406 | 34.875 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0046322 | 2.0358 | 2.0312 | 0.0071124 | 28.602 | 0.46454 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0054263 | 0.0032778 | 3.3066 | 3.3033 | 0.028887 | 7.3164 | 0.28564 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.004651 | 0.0033843 | 2.477 | 2.4737 | 0.016866 | 7.6641 | 0.38145 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.005561 | 0.46011 | 0.45455 | 0.0036987 | 34.84 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0046795 | 0.87457 | 0.86989 | 0.0084847 | 28.496 | 0.52254 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0058035 | 0.0033286 | 0.59368 | 0.59035 | 0.0038634 | 7.4453 | 0.76997 |  |
| fifo_stream (N=200000) | verilator | measured | 6.1698 | 0.0016013 | 0.071449 | 0.069847 | 0.00067065 | 3.8555 | 6.5078 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0052556 | 0.0029378 | 0.54103 | 0.53809 | 0.0018931 | 7.7031 | 0.84475 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0055394 | 0.48683 | 0.48129 | 0.0026446 | 34.941 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0051125 | 0.8349 | 0.82979 | 0.0048711 | 28.48 | 0.58002 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0056457 | 0.0034025 | 0.36597 | 0.36257 | 0.0023181 | 7.4375 | 1.3274 |  |
| uart_loopback (N=20000) | verilator | measured | 6.1809 | 0.0015865 | 0.085988 | 0.084401 | 0.00173 | 3.8555 | 5.7024 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0049388 | 0.0034512 | 0.31419 | 0.31073 | 0.004871 | 7.7539 | 1.5489 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0058346 | 1.0701 | 1.0643 | 0.0091462 | 34.988 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.0055039 | 2.4301 | 2.4246 | 0.0019156 | 28.48 | 0.43895 |  |
| bus_fabric (N=150000) | icarus | measured | 0.0061737 | 0.0037572 | 0.78305 | 0.7793 | 0.0060083 | 7.5 | 1.3657 |  |
| bus_fabric (N=150000) | verilator | measured | 6.1885 | 0.0016394 | 0.093429 | 0.091789 | 0.00026803 | 3.8477 | 11.595 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0054962 | 0.0034967 | 0.72246 | 0.71896 | 0.0032421 | 7.7578 | 1.4803 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.010658 | 5.9808 | 5.9701 | 0.0079157 | 40.816 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.0095574 | 14.653 | 14.643 | 0.063501 | 36.371 | 0.40771 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.012067 | 0.011423 | 25.795 | 25.783 | 0.26573 | 8.2461 | 0.23155 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 6.2125 | 0.0016075 | 0.050445 | 0.048837 | 5.5119e-05 | 3.8164 | 122.25 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.010988 | 0.010891 | 8.9109 | 8.9 | 0.065198 | 8.6367 | 0.6708 |  |
| event_fanout (N=50000) | latest | measured | — | 0.013182 | 2.61 | 2.5969 | 0.013184 | 40.77 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.012731 | 3.894 | 3.8813 | 0.0029319 | 42.48 | 0.66908 |  |
| event_fanout (N=50000) | icarus | measured | 0.012814 | 0.009148 | 3.4994 | 3.4902 | 0.007439 | 9.0859 | 0.74404 |  |
| event_fanout (N=50000) | verilator | measured | 6.6024 | 0.0016243 | 0.059518 | 0.057894 | 0.00026381 | 3.8711 | 44.856 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.011981 | 0.0088376 | 3.148 | 3.1392 | 0.007378 | 9.3359 | 0.82725 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.004719 | 5.0312 | 5.0265 | 0.029206 | 34.766 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.004163 | 10.726 | 10.722 | 0.126 | 28.441 | 0.4688 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0053933 | 0.003257 | 23.255 | 23.252 | 0.024595 | 7.3281 | 0.21618 |  |
| word_boundary (N=4000000) | verilator | measured | 5.3447 | 0.0015989 | 0.038283 | 0.036684 | 2.668e-05 | 3.8359 | 137.02 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0046197 | 0.0032273 | 9.563 | 9.5598 | 0.061057 | 7.625 | 0.52579 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0055379 | 0.13857 | 0.13303 | 0.0023508 | 34.695 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0046539 | 1.2798 | 1.2752 | 0.0016197 | 28.543 | 0.10433 |  |
| wide_divide (N=80000) | icarus | measured | 0.0054874 | 0.0028849 | 1.0255 | 1.0226 | 0.0027471 | 7.3398 | 0.13009 |  |
| wide_divide (N=80000) | verilator | measured | 5.3366 | 0.0015951 | 0.0092791 | 0.0076841 | 0.0001194 | 0.55469 | 17.313 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0045179 | 0.0026627 | 0.59539 | 0.59273 | 0.0012385 | 7.6602 | 0.22444 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0053168 | 1.9233 | 1.918 | 0.023391 | 34.934 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0048156 | 6.0545 | 6.0497 | 0.015911 | 28.391 | 0.31703 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0056024 | 0.003256 | 8.4796 | 8.4764 | 0.079591 | 7.3438 | 0.22627 |  |
| packed_slice (N=1500000) | verilator | measured | 5.3985 | 0.0016152 | 0.085761 | 0.084146 | 0.00074515 | 3.8359 | 22.793 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.004535 | 0.0032621 | 3.6347 | 3.6315 | 0.007579 | 7.6562 | 0.52815 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.044595 | 2.9098 | 2.8652 | 0.0056275 | 42.754 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.063298 | 6.2213 | 6.158 | 0.07041 | 42.48 | 0.46528 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0048633 | 0.026548 | 13.016 | 12.989 | 0.041962 | 7.8594 | 0.22059 |  |
| memory_scatter (N=5000000) | verilator | measured | 5.3019 | 0.0017609 | 0.016297 | 0.014537 | 0.00012999 | 3.9297 | 197.1 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0045069 | 0.018694 | 8.3331 | 8.3144 | 0.071248 | 8.1484 | 0.3446 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0050263 | 0.13713 | 0.13211 | 0.004449 | 34.781 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.004885 | 0.24152 | 0.23664 | 0.0026128 | 28.539 | 0.55827 |  |
| clock_domains (N=20000) | icarus | measured | 0.0054741 | 0.0032341 | 0.11428 | 0.11105 | 0.0013522 | 7.4141 | 1.1896 |  |
| clock_domains (N=20000) | verilator | measured | 6.2006 | 0.0015612 | 0.075259 | 0.073698 | 7.2229e-05 | 3.8477 | 1.7925 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0046509 | 0.0031736 | 0.10735 | 0.10418 | 0.00042073 | 7.7031 | 1.2681 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0052223 | 0.1277 | 0.12248 | 0.0010419 | 34.836 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0048402 | 0.18493 | 0.18009 | 0.00042962 | 28.543 | 0.68011 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0056669 | 0.0032241 | 0.25115 | 0.24793 | 0.0017238 | 7.3438 | 0.49402 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0050898 | 0.0028449 | 0.23897 | 0.23612 | 0.0011324 | 7.6328 | 0.51872 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0051836 | 0.18309 | 0.1779 | 0.005718 | 34.996 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0049599 | 0.39238 | 0.38742 | 0.0012107 | 28.543 | 0.4592 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0059241 | 0.0033951 | 0.48748 | 0.48408 | 0.001698 | 7.3438 | 0.36751 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0049129 | 0.0034118 | 0.49615 | 0.49273 | 0.0028064 | 7.7344 | 0.36106 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.52147; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.46454; 1/1; fourstate_mix
- **icarus-common**: 0.43714; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.28564; 1/1; fourstate_mix
- **verilator-common**: —; 11/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith — fixed comparison set incomplete or campaign invalid
- **expanded-regression-common**: 0.46928; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.52545; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.44627; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.37292; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: —; 21/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains — fixed comparison set incomplete or campaign invalid
- **daily-overall-icarus14**: 0.59666; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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

1 runs; 2026-12-07T05:31:53.148263+00:00 → 2026-12-07T05:31:53.148263+00:00

Definition: `weekly-v2-icarus14`; case count: **3**

![weekly-regression](charts/54b46ceab09c376c332b4a3ae1e26e25469c5b9894211987f3177641cb8065c8/weekly-regression.svg)

![weekly-icarus](charts/54b46ceab09c376c332b4a3ae1e26e25469c5b9894211987f3177641cb8065c8/weekly-icarus.svg)

![weekly-verilator](charts/54b46ceab09c376c332b4a3ae1e26e25469c5b9894211987f3177641cb8065c8/weekly-verilator.svg)

![weekly-icarus14-common](charts/54b46ceab09c376c332b4a3ae1e26e25469c5b9894211987f3177641cb8065c8/weekly-icarus14-common.svg)

Runs, including failures:

- [actions-47750726809-1](runs/actions-47750726809-1.json): complete — `fe2d808db8f6`
### `3d4202a18fc49303`

2 runs; 2026-12-06T02:58:55.157986+00:00 → 2026-12-15T15:53:35.201246+00:00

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

- [actions-49569609664-1](runs/actions-49569609664-1.json): complete — `1980a56b8da3`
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
