# rt-scheduler

INFO-F404 Real-Time Operating Systems project (ULB, 2026). The program reads
a set of periodic tasks and decides whether it is schedulable under
**RM**, **DM** or **EDF**, on one core or on several identical cores with
partitioned scheduling.

## Requirements

- Python **3.10 or later** (the code uses `int | None` and `math.lcm`).
- The program itself and `scripts/run_all.py` use the standard library only.
- `pytest` is needed only for the tests, and `matplotlib` only for the
  `--plot` option (bonus). Install both with:

  ```
  python -m pip install -r requirements.txt
  ```

All commands below are run from the root of the archive: the folder that
contains the `project` launcher, `rtsched/` and this README.

## Running the program

```
./project <task_file> -a edf|rm|dm [-m <#cores>] [-h ff|bf|nf|wf] [-s du|iu] [--plot FILE]
```

On Windows, or if `project` is not executable, use one of these
equivalent forms:

```
python project <task_file> -a rm ...
python -m rtsched <task_file> -a rm ...
```

| Option | Meaning | Default |
|---|---|---|
| `task_file` | task set file (see below) | required |
| `-a edf\|rm\|dm` | scheduling algorithm | required |
| `-m N` | number of identical cores (N ≥ 1) | 1 |
| `-h ff\|bf\|nf\|wf` | partitioning heuristic: first, best, next or worst fit | `ff` |
| `-s du\|iu` | order of the tasks before partitioning: decreasing or increasing utilization | `du` |
| `--plot FILE` | bonus: save a Gantt chart of the schedule as a PNG file | none |
| `--help` | show the help | |

`-h` is the heuristic, as in the statement, so the help is `--help`.
With `-m 1` (the default) no partitioning is done: the whole task set runs
on one core, and `-h` and `-s` have no effect.

### Task set file

One task per line, four integers separated by semicolons:
`offset;wcet;deadline;period`. Empty lines are skipped. Tasks are numbered
from 1 in the order of the file (τ1 is the first line).

```
70;10;50;50
0;20;120;80
0;10;40;100
20;50;200;200
```

### Output and exit code

The program prints the task model, then one line per core with its verdict
and the reason (the theorem used, or the time of the first deadline miss).

```
$ ./project tasksets/custom/system47.txt -a rm
3 tasks, asynchronous implicit, U = 0.963
algorithm rm, 1 core(s), heuristic ff, sort du
core 1 (tau1, tau2, tau3): not schedulable (simulation): tau2 misses its deadline at 16 (job released at 0)

$ ./project tasksets/custom/full-utilization.txt -a edf -m 2 -h wf
2 tasks, synchronous implicit, U = 1.000
algorithm edf, 2 core(s), heuristic wf, sort du
core 1 (tau1): schedulable: implicit deadlines and U <= 1 (Cor. 54)
core 2 (tau2): schedulable: implicit deadlines and U <= 1 (Cor. 54)
```

With several cores, the cores are checked in order and the program stops at
the first core that is not schedulable; its code is the exit code.

| Exit code | Meaning |
|---|---|
| 0 | the system is schedulable |
| 1 | partitioning failed (some task fits on no core) |
| 2 | the task model / algorithm combination is not supported |
| 3 | not schedulable, decided without simulation |
| 4 | not schedulable, decided by simulation (a deadline miss was found) |
| 5 | invalid input: bad arguments or a malformed task file (addition) |

Exit code 5 is an addition to the statement: without it, `argparse` would
report bad arguments with code 2, which here means "unsupported".

The only unsupported combination is RM or DM on an **asynchronous** task
set with **arbitrary** deadlines (D > T for some task): the course gives no
feasibility interval for fixed task priority schedulers in that case. The
task model (synchronous or asynchronous; implicit, constrained or arbitrary
deadlines) is determined per core, after partitioning.

### Gantt chart (bonus)

```
./project tasksets/custom/system30-d14.txt -a rm --plot gantt.png
```

`--plot FILE` saves the schedule of each core to `FILE`, or to
`FILE-core1.png`, `FILE-core2.png`, … with several cores. The chart shows
the feasibility interval, cut to the first 200 time units, with the job
releases (triangles) and the first deadline miss (red cross). It does not
change the verdict or the exit code. Unsupported cores get no chart.

## Tests and task sets

```
python -m pytest -q
```

runs the unit tests (`tests/`).

`tasksets/custom/` holds small task sets built for specific cases (a miss
found only by simulation, an offset that helps, heuristics that disagree,
U > 1, …). `expected.csv` lists the expected exit code for each case:

```
python scripts/run_all.py --check tasksets/custom/expected.csv
```

prints the rows whose exit code differs from the expected one (none if
everything is correct).

```
python scripts/run_all.py <folder> [-m N] [-H ff|bf|nf|wf] [-s du|iu]
```

runs every task file under `<folder>` with RM, DM and EDF and prints the
exit codes, then how many files give each code in each sub-folder. In this
script the heuristic is `-H`.

## Code layout

| Path | Content |
|---|---|
| `project` | launcher (`./project ...`) |
| `rtsched/cli.py` | command line, partitioning, one verdict per core |
| `rtsched/taskset_io.py` | reading and checking the task set file |
| `rtsched/model.py` | `Task` and `TaskSet` (utilization, task model) |
| `rtsched/analysis.py` | hyperperiod, busy period, S_n, response time analysis, Liu–Layland bound |
| `rtsched/feasibility.py` | feasibility interval of each task model / algorithm |
| `rtsched/schedulers/` | RM, DM and EDF priority rules |
| `rtsched/simulator.py` | event-driven simulator, stops at the first deadline miss |
| `rtsched/schedulability.py` | decision order: exit code and reason for one core |
| `rtsched/partitioner.py` | FF, BF, NF and WF partitioning |
| `rtsched/visualization.py` | Gantt chart (bonus) |
| `rtsched/exit_codes.py` | exit codes 0 to 5 |
| `scripts/run_all.py` | batch runs and the expected-results check |
| `tests/` | unit tests (pytest) |
| `tasksets/custom/` | own task sets and `expected.csv` |
