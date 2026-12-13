# Daily and weekly simulation-speed benchmarks

[English](README.md) / [日本語](README.ja.md)

Independent of functional Nightly. GitHub-hosted values are reference measurements; five repetitions do not establish statistical significance.

![Daily overall elapsed ratio: Icarus 14 devel = 1](charts/daily-icarus14.svg)

Equal-weight geometric mean of all 25 daily designs (22 common + 3 four-state). Ratio = kirimasim / Icarus 14.0 devel incremental elapsed. 0.97 means 3% less elapsed time; lower is faster.

Both development heads are resolved once per campaign. A day uses its last formal attempt in JST; one invalid member makes the mean missing. Different environments/definitions are separate curves. Both simulators can affect the trend; fixed-version comparisons are below.

[JSON](headline.json) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Latest overall attempt: **2026-12-13 JST — 0.57728** (25/25; complete)

[Raw / 生データ](runs/actions-49087837401-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/49087837401/attempts/1)

<details><summary>Case results, fixed-version comparisons and earlier series</summary>

## Latest daily attempt

[JSON](latest-daily.json)

**Run:** `actions-49087837401-1` — complete
2026-12-13T10:13:08.482676+00:00 → 2026-12-13T11:09:24.194934+00:00

Ratios = latest kirimasim / peer incremental elapsed; below 1 favors latest.

This is a descriptive reference on this environment. Missing/failed values are not zero.

[JSON](runs/actions-49087837401-1.json) · [Actions logs / ログ](https://github.com/kurochan001/kirimasim-tests/actions/runs/49087837401/attempts/1) · [Method / 測定方法](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.md)

Environment: github-hosted-ubuntu-24.04 / Intel(R) Xeon(R) 6973P-C / Linux-7.0.0-1020-azure-x86_64-with-glibc2.39

<details><summary>Measurement settings</summary>

```json
{
  "machine": {
    "os": "Linux-7.0.0-1020-azure-x86_64-with-glibc2.39",
    "cores": 4,
    "cpu": "Intel(R) Xeon(R) 6973P-C",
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

- `latest`: `3bcf0fa07c58baa927711aa625664b961972280a` — kirimasim 0.6.1 (commit 3bcf0fa07c58), built with GNU 13.3.0
- `baseline`: `cfa2ccd75989c1ebb9ed63303271183377364cf0` — kirimasim 0.1.0 (commit cfa2ccd75989), built with GNU 13.3.0
- `icarus`: `dfeee909ed9f20b4870dd93423156c0170c0e1ff` — Icarus Verilog version 13.0 (stable) (dfeee90-dirty)
- `verilator`: `bbb60a403932a9f695cb6ff001ceb73de6ad9234` — Verilator 5.054 2026-11-01 rev vUNKNOWN-built20261213-bbb60a4
- `icarus_devel`: `da458dc92eaf45958d3b48af954665bef8b0fb39` — Icarus Verilog version 14.0 (devel) (da458dc)

Definition and measurement identity: `{'config_sha256': '4006a76543b7c88eed78ba128e7459c54ac2ee82a78efdd401ac2d85643bef9b', 'driver_sha256': '0edb91f5cbc17e8d1eec9e77ab4c87fb7dbcf4b9ff57d233c5e94628770ad077', 'comparison_sha256': '2896f429781d5eaff2d0ecec465726de342f840892056d20304d2df179ad6be0', 'history_sha256': 'bda014f86bbbea0bd769b5458656bfda07cbcaec712624cfad17960b10b5c887', 'setup_sha256': 'aa89dd6c7df5268f361f96049069cfe68b524ff93819afc4351fcb557c91d8f9', 'adapter_sha256': '4811f9d50d4a09d8794710296d644350468c49a9579a794f27af42ac9fb6b5bc', 'benchmark_commit': 'cfa2ccd75989c1ebb9ed63303271183377364cf0', 'reference_sha256': {'bench/reference_expanded.py': 'a1196d79efb88425f61cc69ba1d9ec99542f7f5dc41fac2a07ade82090b00f4a', 'bench/reference_fourstate_mix.py': '586fb643e9ef9df9e304df83e04e711aa1b875e6cb4393e6e3c98cd1707b70e1'}}`

| Case | Tool | State | Build s | T(1) median s | T(N) median s | Incremental s | MAD T(N) s | RSS MiB | latest/peer | Reason / warning |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| casez_struct (N=5000000) | latest | measured | — | 0.0062095 | 2.7147 | 2.7085 | 0.0231 | 34.316 | — |  |
| casez_struct (N=5000000) | baseline | measured | — | 0.0063412 | 5.4006 | 5.3943 | 0.039473 | 28.422 | 0.50211 |  |
| casez_struct (N=5000000) | icarus | measured | 0.0046076 | 0.0031716 | 5.9217 | 5.9185 | 0.023885 | 7.3242 | 0.45763 |  |
| casez_struct (N=5000000) | verilator | measured | 5.1856 | 0.0014632 | 0.032113 | 0.03065 | 0.00010794 | 3.8281 | 88.369 | short incremental time; sensitive to timing noise |
| casez_struct (N=5000000) | icarus_devel | measured | 0.0043634 | 0.0029009 | 5.4186 | 5.4157 | 0.037804 | 7.6797 | 0.50012 |  |
| comb_chain (N=3000000) | latest | measured | — | 0.0065577 | 4.2855 | 4.2789 | 0.0064965 | 34.293 | — |  |
| comb_chain (N=3000000) | baseline | measured | — | 0.00628 | 14.563 | 14.557 | 0.035566 | 28.422 | 0.29394 |  |
| comb_chain (N=3000000) | icarus | measured | 0.0057658 | 0.0030805 | 20.923 | 20.92 | 0.062887 | 7.4023 | 0.20454 |  |
| comb_chain (N=3000000) | verilator | measured | 5.9996 | 0.0014768 | 0.35214 | 0.35066 | 0.0021741 | 3.8438 | 12.202 |  |
| comb_chain (N=3000000) | icarus_devel | measured | 0.0043601 | 0.0028236 | 11.844 | 11.841 | 0.025126 | 7.7383 | 0.36135 |  |
| dyn_queue (N=4000000) | latest | measured | — | 0.0059592 | 4.8659 | 4.8599 | 0.014347 | 36.332 | — |  |
| dyn_queue (N=4000000) | baseline | measured | — | 0.0061613 | 6.0251 | 6.0189 | 0.015886 | 28.344 | 0.80744 |  |
| dyn_queue (N=4000000) | icarus | measured | 0.0066051 | 0.0032114 | 11.21 | 11.207 | 0.019942 | 7.4023 | 0.43367 |  |
| dyn_queue (N=4000000) | verilator | measured | 5.3456 | 0.0014926 | 0.11286 | 0.11137 | 0.0018777 | 3.8477 | 43.64 |  |
| dyn_queue (N=4000000) | icarus_devel | measured | 0.0041436 | 0.0031528 | 10.405 | 10.402 | 0.0068384 | 7.7812 | 0.46722 |  |
| fork_join (N=4000000) | latest | measured | — | 0.0067563 | 6.1406 | 6.1338 | 0.0028864 | 34.352 | — |  |
| fork_join (N=4000000) | baseline | measured | — | 0.0057521 | 7.5571 | 7.5513 | 0.04579 | 28.297 | 0.81228 |  |
| fork_join (N=4000000) | icarus | measured | 0.0052269 | 0.0030437 | 9.6713 | 9.6683 | 0.034973 | 7.3867 | 0.63443 |  |
| fork_join (N=4000000) | verilator | measured | 6.1283 | 0.0014876 | 1.8957 | 1.8943 | 0.016959 | 3.8164 | 3.2381 |  |
| fork_join (N=4000000) | icarus_devel | measured | 0.0042195 | 0.0024908 | 7.1513 | 7.1488 | 0.0049264 | 7.6992 | 0.85802 |  |
| func_call (N=1500000) | latest | measured | — | 0.0063175 | 4.5955 | 4.5892 | 0.049668 | 34.238 | — |  |
| func_call (N=1500000) | baseline | measured | — | 0.0059075 | 7.1353 | 7.1294 | 0.030176 | 28.332 | 0.6437 |  |
| func_call (N=1500000) | icarus | measured | 0.0050659 | 0.0030217 | 16.013 | 16.01 | 0.068028 | 7.3672 | 0.28664 |  |
| func_call (N=1500000) | verilator | measured | 5.1451 | 0.0014667 | 0.0090388 | 0.0075721 | 0.00011925 | 0.57812 | 606.06 | short incremental time; sensitive to timing noise |
| func_call (N=1500000) | icarus_devel | measured | 0.0043623 | 0.0026971 | 11.178 | 11.175 | 0.12787 | 7.6641 | 0.41066 |  |
| gate_udp (N=400000) | latest | measured | — | 0.0080451 | 5.0856 | 5.0775 | 0.023577 | 36.398 | — |  |
| gate_udp (N=400000) | baseline | measured | — | 0.0073517 | 8.0506 | 8.0433 | 0.070576 | 28.238 | 0.63128 |  |
| gate_udp (N=400000) | icarus | measured | 0.0071319 | 0.0038947 | 5.1472 | 5.1433 | 0.026606 | 7.4609 | 0.98721 |  |
| gate_udp (N=400000) | verilator | measured | 5.8915 | 0.0014572 | 0.067342 | 0.065884 | 0.0011404 | 3.8516 | 77.068 |  |
| gate_udp (N=400000) | icarus_devel | measured | 0.0057207 | 0.0034513 | 4.8343 | 4.8308 | 0.019953 | 7.7695 | 1.0511 |  |
| mem_rw (N=4000000) | latest | measured | — | 0.0077966 | 3.6986 | 3.6908 | 0.013577 | 36.227 | — |  |
| mem_rw (N=4000000) | baseline | measured | — | 0.0080828 | 7.7118 | 7.7037 | 0.021996 | 28.32 | 0.4791 |  |
| mem_rw (N=4000000) | icarus | measured | 0.0043731 | 0.0034722 | 6.4462 | 6.4427 | 0.037132 | 7.4023 | 0.57287 |  |
| mem_rw (N=4000000) | verilator | measured | 5.9224 | 0.0014466 | 1.031 | 1.0295 | 0.0043066 | 3.8242 | 3.585 |  |
| mem_rw (N=4000000) | icarus_devel | measured | 0.0042709 | 0.0035011 | 4.4401 | 4.4366 | 0.069068 | 7.7695 | 0.83191 |  |
| nba_burst (N=500000) | latest | measured | — | 0.0064566 | 0.09458 | 0.088123 | 0.0012289 | 110.27 | — |  |
| nba_burst (N=500000) | baseline | measured | — | 0.0058241 | 0.17071 | 0.16489 | 0.0027649 | 124.5 | 0.53444 |  |
| nba_burst (N=500000) | icarus | measured | 0.004754 | 0.0024923 | 0.17928 | 0.17679 | 0.003159 | 33.789 | 0.49846 |  |
| nba_burst (N=500000) | verilator | measured | 5.9134 | 0.0013509 | 0.001383 | 3.204e-05 | 4.2433e-05 | 0.58594 | 2750.4 | short incremental time; sensitive to timing noise; incremental time is close to observed dispersion |
| nba_burst (N=500000) | icarus_devel | measured | 0.004089 | 0.0023802 | 0.17594 | 0.17356 | 9.0129e-05 | 34.141 | 0.50775 |  |
| nba_shift (N=1000000) | latest | measured | — | 0.0069293 | 13.01 | 13.003 | 0.085672 | 34.371 | — |  |
| nba_shift (N=1000000) | baseline | measured | — | 0.0063075 | 37.817 | 37.811 | 0.15673 | 28.531 | 0.34389 |  |
| nba_shift (N=1000000) | icarus | measured | 0.0076697 | 0.0034382 | 37.437 | 37.433 | 0.092395 | 7.5 | 0.34735 |  |
| nba_shift (N=1000000) | verilator | measured | 5.9889 | 0.0014723 | 0.30908 | 0.30761 | 0.0014303 | 3.8555 | 42.27 |  |
| nba_shift (N=1000000) | icarus_devel | measured | 0.0048098 | 0.0033589 | 37.389 | 37.386 | 0.10283 | 7.8047 | 0.34779 |  |
| proc_wait (N=1000000) | latest | measured | — | 0.010955 | 6.1733 | 6.1624 | 0.012295 | 38.328 | — |  |
| proc_wait (N=1000000) | baseline | measured | — | 0.0090909 | 11.356 | 11.347 | 0.023496 | 30.199 | 0.54308 |  |
| proc_wait (N=1000000) | icarus | measured | 0.0072825 | 0.0042372 | 9.3555 | 9.3512 | 0.01016 | 7.832 | 0.65899 |  |
| proc_wait (N=1000000) | verilator | measured | 8.2007 | 0.0015574 | 3.1756 | 3.174 | 0.005996 | 3.9844 | 1.9415 |  |
| proc_wait (N=1000000) | icarus_devel | measured | 0.0062569 | 0.0040324 | 8.8264 | 8.8224 | 0.035155 | 8.1758 | 0.69849 |  |
| string_fmt (N=500000) | latest | measured | — | 0.0058611 | 3.6316 | 3.6258 | 0.0035513 | 36.199 | — |  |
| string_fmt (N=500000) | baseline | measured | — | 0.006181 | 6.3272 | 6.321 | 0.021937 | 28.492 | 0.5736 |  |
| string_fmt (N=500000) | icarus | measured | 0.0063221 | 0.0030677 | 16.468 | 16.465 | 0.16678 | 7.4023 | 0.22021 |  |
| string_fmt (N=500000) | verilator | measured | 5.4289 | 0.0015112 | 0.21714 | 0.21563 | 0.00033751 | 3.9609 | 16.815 |  |
| string_fmt (N=500000) | icarus_devel | measured | 0.0043482 | 0.0031516 | 12.611 | 12.608 | 0.015669 | 7.7656 | 0.28759 |  |
| wide_arith (N=1500000) | latest | measured | — | 0.0066743 | 2.6427 | 2.6361 | 0.024384 | 34.262 | — |  |
| wide_arith (N=1500000) | baseline | measured | — | 0.005863 | 7.7468 | 7.741 | 0.00465 | 28.418 | 0.34053 |  |
| wide_arith (N=1500000) | icarus | measured | 0.0050361 | 0.0029877 | 15.746 | 15.743 | 0.035854 | 7.293 | 0.16744 |  |
| wide_arith (N=1500000) | verilator | measured | 5.4026 | 0.0014445 | 0.13025 | 0.1288 | 0.00055498 | 3.8359 | 20.466 |  |
| wide_arith (N=1500000) | icarus_devel | measured | 0.0045878 | 0.0025624 | 2.8815 | 2.8789 | 0.0063123 | 7.6367 | 0.91563 |  |
| fourstate_mix (N=1000000) | latest | measured | — | 0.0066776 | 0.92049 | 0.91381 | 0.0018054 | 34.301 | — |  |
| fourstate_mix (N=1000000) | baseline | measured | — | 0.0066427 | 1.8906 | 1.884 | 0.0029399 | 28.543 | 0.48505 |  |
| fourstate_mix (N=1000000) | icarus | measured | 0.0054137 | 0.003142 | 3.4793 | 3.4762 | 0.0044018 | 7.3203 | 0.26288 |  |
| fourstate_mix (N=1000000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_mix (N=1000000) | icarus_devel | measured | 0.0044721 | 0.0030944 | 2.4066 | 2.4035 | 0.0020854 | 7.668 | 0.38019 |  |
| fifo_stream (N=200000) | latest | measured | — | 0.0068568 | 0.41629 | 0.40943 | 0.0037646 | 34.395 | — |  |
| fifo_stream (N=200000) | baseline | measured | — | 0.0062303 | 0.84352 | 0.83729 | 0.0018977 | 28.539 | 0.489 |  |
| fifo_stream (N=200000) | icarus | measured | 0.0069908 | 0.0031379 | 0.60389 | 0.60075 | 0.0029777 | 7.4414 | 0.68153 |  |
| fifo_stream (N=200000) | verilator | measured | 6.2182 | 0.0014826 | 0.068599 | 0.067116 | 0.00018601 | 3.8477 | 6.1004 |  |
| fifo_stream (N=200000) | icarus_devel | measured | 0.0049605 | 0.002621 | 0.51296 | 0.51034 | 0.0016559 | 7.7578 | 0.80228 |  |
| uart_loopback (N=20000) | latest | measured | — | 0.0077626 | 0.41023 | 0.40247 | 0.0013931 | 34.266 | — |  |
| uart_loopback (N=20000) | baseline | measured | — | 0.0070885 | 0.77616 | 0.76907 | 0.0038797 | 28.531 | 0.52332 |  |
| uart_loopback (N=20000) | icarus | measured | 0.0066025 | 0.003254 | 0.36141 | 0.35816 | 0.00023033 | 7.4414 | 1.1237 |  |
| uart_loopback (N=20000) | verilator | measured | 6.2743 | 0.0015414 | 0.079834 | 0.078293 | 0.00013958 | 3.832 | 5.1406 |  |
| uart_loopback (N=20000) | icarus_devel | measured | 0.0049564 | 0.0030795 | 0.3055 | 0.30242 | 0.00012707 | 7.7773 | 1.3308 |  |
| bus_fabric (N=150000) | latest | measured | — | 0.0081338 | 0.94358 | 0.93545 | 0.0027312 | 34.367 | — |  |
| bus_fabric (N=150000) | baseline | measured | — | 0.007754 | 2.3388 | 2.3311 | 0.0025802 | 28.422 | 0.40129 |  |
| bus_fabric (N=150000) | icarus | measured | 0.006632 | 0.0034491 | 0.78947 | 0.78602 | 0.0033979 | 7.4648 | 1.1901 |  |
| bus_fabric (N=150000) | verilator | measured | 6.2128 | 0.0014852 | 0.088016 | 0.086531 | 8.9225e-05 | 3.8516 | 10.811 |  |
| bus_fabric (N=150000) | icarus_devel | measured | 0.0053373 | 0.0030559 | 0.69329 | 0.69023 | 0.0011242 | 7.7812 | 1.3553 |  |
| hierarchy_fanout (N=100000) | latest | measured | — | 0.01337 | 5.2843 | 5.2709 | 0.0034167 | 40.34 | — |  |
| hierarchy_fanout (N=100000) | baseline | measured | — | 0.011867 | 12.283 | 12.271 | 0.026351 | 36.324 | 0.42955 |  |
| hierarchy_fanout (N=100000) | icarus | measured | 0.01091 | 0.0099996 | 28.311 | 28.301 | 0.32784 | 8.2773 | 0.18625 |  |
| hierarchy_fanout (N=100000) | verilator | measured | 6.1446 | 0.0014481 | 0.029885 | 0.028437 | 0.00061069 | 3.8477 | 185.35 | short incremental time; sensitive to timing noise |
| hierarchy_fanout (N=100000) | icarus_devel | measured | 0.010335 | 0.0094118 | 8.8467 | 8.8373 | 0.009841 | 8.5977 | 0.59644 |  |
| event_fanout (N=50000) | latest | measured | — | 0.015072 | 2.6049 | 2.5899 | 0.0069576 | 40.301 | — |  |
| event_fanout (N=50000) | baseline | measured | — | 0.017931 | 3.1262 | 3.1083 | 0.013479 | 42.496 | 0.8332 |  |
| event_fanout (N=50000) | icarus | measured | 0.010601 | 0.0079578 | 3.7036 | 3.6956 | 0.05918 | 9.082 | 0.70079 |  |
| event_fanout (N=50000) | verilator | measured | 6.4165 | 0.0015432 | 0.059183 | 0.057639 | 0.0002117 | 3.8711 | 44.932 |  |
| event_fanout (N=50000) | icarus_devel | measured | 0.010953 | 0.0076197 | 3.2363 | 3.2287 | 0.0023374 | 9.4492 | 0.80214 |  |
| word_boundary (N=4000000) | latest | measured | — | 0.006467 | 4.765 | 4.7586 | 0.0076447 | 34.277 | — |  |
| word_boundary (N=4000000) | baseline | measured | — | 0.0064069 | 11.049 | 11.043 | 0.04025 | 28.422 | 0.43091 |  |
| word_boundary (N=4000000) | icarus | measured | 0.0054298 | 0.0031779 | 25.784 | 25.78 | 0.10586 | 7.3008 | 0.18458 |  |
| word_boundary (N=4000000) | verilator | measured | 5.4042 | 0.0014487 | 0.041327 | 0.039878 | 0.000664 | 3.8359 | 119.33 | short incremental time; sensitive to timing noise |
| word_boundary (N=4000000) | icarus_devel | measured | 0.0044843 | 0.0028781 | 8.9219 | 8.9191 | 0.046461 | 7.6172 | 0.53353 |  |
| wide_divide (N=80000) | latest | measured | — | 0.0062858 | 0.14087 | 0.13458 | 0.001852 | 34.281 | — |  |
| wide_divide (N=80000) | baseline | measured | — | 0.0062705 | 1.2538 | 1.2475 | 0.0037938 | 28.406 | 0.10788 |  |
| wide_divide (N=80000) | icarus | measured | 0.0051856 | 0.0026247 | 1.1578 | 1.1552 | 0.0052773 | 7.3438 | 0.1165 |  |
| wide_divide (N=80000) | verilator | measured | 5.3352 | 0.0014729 | 0.010275 | 0.0088025 | 2.6595e-05 | 0.60156 | 15.289 | short incremental time; sensitive to timing noise |
| wide_divide (N=80000) | icarus_devel | measured | 0.0041796 | 0.0024686 | 0.57765 | 0.57518 | 0.001364 | 7.6836 | 0.23398 |  |
| packed_slice (N=1500000) | latest | measured | — | 0.0065608 | 1.8419 | 1.8353 | 0.018504 | 34.199 | — |  |
| packed_slice (N=1500000) | baseline | measured | — | 0.0060546 | 6.4826 | 6.4766 | 0.028046 | 28.316 | 0.28338 |  |
| packed_slice (N=1500000) | icarus | measured | 0.0051411 | 0.0030313 | 9.556 | 9.5529 | 0.023602 | 7.3086 | 0.19212 |  |
| packed_slice (N=1500000) | verilator | measured | 5.3101 | 0.0014408 | 0.10013 | 0.098691 | 0.00029737 | 3.8359 | 18.597 |  |
| packed_slice (N=1500000) | icarus_devel | measured | 0.0044934 | 0.0029492 | 3.61 | 3.607 | 0.0051387 | 7.6523 | 0.50881 |  |
| memory_scatter (N=5000000) | latest | measured | — | 0.047375 | 2.7103 | 2.663 | 0.0086883 | 44.164 | — |  |
| memory_scatter (N=5000000) | baseline | measured | — | 0.053629 | 5.5862 | 5.5325 | 0.013652 | 42.48 | 0.48133 |  |
| memory_scatter (N=5000000) | icarus | measured | 0.0045046 | 0.028121 | 13.288 | 13.26 | 0.061706 | 7.8594 | 0.20083 |  |
| memory_scatter (N=5000000) | verilator | measured | 5.2791 | 0.0015314 | 0.0091648 | 0.0076335 | 6.3225e-05 | 0.57422 | 348.85 | short incremental time; sensitive to timing noise |
| memory_scatter (N=5000000) | icarus_devel | measured | 0.0043754 | 0.018044 | 7.6202 | 7.6022 | 0.019359 | 8.1992 | 0.35029 |  |
| clock_domains (N=20000) | latest | measured | — | 0.0061778 | 0.13102 | 0.12484 | 0.0051695 | 34.281 | — |  |
| clock_domains (N=20000) | baseline | measured | — | 0.0057047 | 0.23225 | 0.22654 | 0.0024017 | 28.48 | 0.55105 |  |
| clock_domains (N=20000) | icarus | measured | 0.0048889 | 0.003092 | 0.11668 | 0.11359 | 0.00058696 | 7.4062 | 1.099 |  |
| clock_domains (N=20000) | verilator | measured | 6.0281 | 0.0014021 | 0.079055 | 0.077653 | 0.0013031 | 3.8203 | 1.6076 |  |
| clock_domains (N=20000) | icarus_devel | measured | 0.0042359 | 0.0029596 | 0.10719 | 0.10423 | 0.0010632 | 7.7266 | 1.1978 |  |
| fourstate_arith (N=100000) | latest | measured | — | 0.0066592 | 0.12881 | 0.12215 | 0.0028942 | 34.273 | — |  |
| fourstate_arith (N=100000) | baseline | measured | — | 0.0061672 | 0.19128 | 0.18512 | 0.00090524 | 28.605 | 0.65984 |  |
| fourstate_arith (N=100000) | icarus | measured | 0.0064302 | 0.0029541 | 0.25909 | 0.25614 | 0.0012011 | 7.3125 | 0.47688 |  |
| fourstate_arith (N=100000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| fourstate_arith (N=100000) | icarus_devel | measured | 0.0044108 | 0.0026403 | 0.2405 | 0.23786 | 0.00018896 | 7.6562 | 0.51352 |  |
| resolved_bus (N=50000) | latest | measured | — | 0.0068485 | 0.18218 | 0.17533 | 0.0053823 | 34.344 | — |  |
| resolved_bus (N=50000) | baseline | measured | — | 0.0061203 | 0.3771 | 0.37098 | 0.0032908 | 28.441 | 0.4726 |  |
| resolved_bus (N=50000) | icarus | measured | 0.0065457 | 0.0031949 | 0.51105 | 0.50786 | 0.0011103 | 7.3711 | 0.34523 |  |
| resolved_bus (N=50000) | verilator | unsupported | — | — | — | — | — | — | — | X/Z observations require four-state semantics; excluded before execution |
| resolved_bus (N=50000) | icarus_devel | measured | 0.0045081 | 0.0032136 | 0.49596 | 0.49275 | 0.0014182 | 7.6914 | 0.35581 |  |

Fixed comparison sets (all members required):

- **regression-common**: 0.51732; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **regression-fourstate**: 0.48505; 1/1; fourstate_mix
- **icarus-common**: 0.40153; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **icarus-fourstate**: 0.26288; 1/1; fourstate_mix
- **verilator-common**: 33.478; 12/12; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith
- **expanded-regression-common**: 0.46451; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-regression-fourstate**: 0.53281; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-icarus-common**: 0.40145; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **expanded-icarus-fourstate**: 0.35109; 3/3; fourstate_mix, fourstate_arith, resolved_bus
- **expanded-verilator-common**: 28.562; 22/22; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains
- **daily-overall-icarus14**: 0.57728; 25/25; casez_struct, comb_chain, dyn_queue, fork_join, func_call, gate_udp, mem_rw, nba_burst, nba_shift, proc_wait, string_fmt, wide_arith, fourstate_mix, fifo_stream, uart_loopback, bus_fabric, hierarchy_fanout, event_fanout, word_boundary, wide_divide, packed_slice, memory_scatter, clock_domains, fourstate_arith, resolved_bus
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

1 runs; 2026-12-10T10:13:22.904264+00:00 → 2026-12-10T10:13:22.904264+00:00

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

5 runs; 2026-12-02T17:20:20.036833+00:00 → 2026-12-12T14:42:49.025921+00:00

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
