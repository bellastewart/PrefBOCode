#!/bin/bash
# notes/68a: diagnose MOPTA08 parallel throughput. All executables and work dirs stay under untrusted_binaries/run_tmp.
set -u
R=/pscratch/sd/i/istewart/prefbo_runs/untrusted_binaries
SHA=2ad78a256980134c2a84debd4ff15a53534c812f48175577f9155cdd22d6ffb5
B=$R/run_tmp/bench_$$; mkdir -p $B/exe
[ "$(sha256sum $R/mopta08_elf64.bin | cut -d' ' -f1)" = "$SHA" ] || { echo CHECKSUM MISMATCH; exit 1; }
for k in $(seq 0 63); do cp $R/mopta08_elf64.bin $B/exe/m$k.bin; chmod 700 $B/exe/m$k.bin; done
for k in $(seq 0 63); do [ "$(sha256sum $B/exe/m$k.bin | cut -d' ' -f1)" = "$SHA" ] || { echo COPY MISMATCH; exit 1; }; done
python3 -c "print('\n'.join(['0.5']*124))" > $B/input.txt
one() { # $1 = index, $2 = number of distinct copies
  d=$(mktemp -d -p $B); cp $B/input.txt $d/; (cd $d && $PRE $B/exe/m$(( $1 % $2 )).bin >/dev/null 2>&1); rm -rf $d; }
export -f one; export B
for V in un no; do for P in 16 32 64; do C=16;
  if [ $V = un ]; then export PRE="unshare -rn"; else export PRE=""; fi; t0=$(date +%s.%N); seq 0 511 | xargs -P $P -I{} bash -c "one {} $C"; t1=$(date +%s.%N)
  echo "V=$V P=$P copies=$C evals_per_s=$(python3 -c "print(round(512/($t1-$t0),1))")"
done; done
rm -rf $B
