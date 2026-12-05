#!/bin/bash
# usage: check_cpu.sh JOBID   -- per node: number of runs, CPU affinity of one run, CPU idle %. Must show 0-255 and low idle.
J=$1; N=$(squeue -h -j $J -o %D)
srun --jobid=$J --overlap -N$N -n$N bash -c 'p=$(pgrep -f "pmpbo.run|screen" | head -1); echo "$(hostname) runs=$(pgrep -fc "python.*pmpbo.run") affinity=$(taskset -cp $p 2>&1 | cut -d: -f2) idle=$(top -b -n1 | sed -n 3p | grep -o "[0-9.]* id")"'
