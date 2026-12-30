#!/bin/bash
# Rebuild and re-check the confinement files from source, on a machine that has `nix`.
#
#   bash build_and_check.sh SRC OUT [JOBS]
#
# SRC   folder that holds Confine/*.lean        (for example /mnt/project-files/confinement-lean)
# OUT   a new, empty folder on the local disk   (the build goes here, SRC is only read)
#
# Step 1 downloads compiled Lean 4.37.1 and Mathlib 4.37.1 from the public Nix cache
#        (cache.nixos.org, about 1.4 GB, then 10 GB on disk; 86 s on 2026-12-30). Nothing of
#        Mathlib is compiled here. If the public package set has moved to another version, the
#        script says so; the recipe that was used is then the .drv named below.
# Step 2 compiles every file in Confine/ with `lean` in import order.
# Step 3 looks for sorry, axiom, native_decide and other ways round the proof kernel.
# Step 4 replays every compiled file through the kernel alone with `leanchecker`, one at a time
#        (all at once runs out of memory on 15 GB).
# Step 5 prints the axioms behind each headline theorem.
set -u
SRC=$(readlink -f "$1"); OUT=$2; JOBS=${3:-4}
mkdir -p "$OUT"; [ -z "$(ls -A "$OUT")" ] || { echo "OUT is not empty: $OUT"; exit 1; }
OUT=$(readlink -f "$OUT")

echo "== 1. Lean and Mathlib"
WANT=/nix/store/x0c260ppkr7xbdjh6h5w2j3b8c9w0ly4-lean4-mathlib-4.37.1
if [ -d "$WANT" ]; then M=$WANT; else
  nix build nixpkgs#leanPackages.mathlib -o "$OUT/mathlib" || exit 1
  M=$(readlink -f "$OUT/mathlib")
fi
[ "$M" = "$WANT" ] || echo "note: this is another Mathlib than the one first used ($WANT)"
echo "$M"
LP=""; SEEN=" "
add() {  # a package and everything it refers to that holds compiled Lean files
  case "$SEEN" in *" $1 "*) return;; esac; SEEN="$SEEN$1 "
  [ -d "$1/.lake/build/lib/lean" ] && LP="$LP:$1/.lake/build/lib/lean"
}
add "$M"; for d in $(nix-store -q --requisites "$M"); do add "$d"; done
LEAN=$(nix-store -q --requisites "$M" | grep -E -- '-lean4-[0-9.]+$' | head -1)/bin
[ -x "$LEAN/lean" ] || { echo "no lean found next to Mathlib"; exit 1; }
export PATH="$LEAN:$PATH" LEAN_PATH="${LP#:}:$OUT/build"
lean --version

echo "== 2. compile"
cp -r "$SRC/Confine" "$OUT/Confine"; mkdir -p "$OUT/build/Confine"; cd "$OUT" || exit 1
MODS=$(ls Confine/*.lean | sed 's#Confine/##;s#\.lean$##')
{ echo "all: $(for m in $MODS; do printf 'build/Confine/%s.olean ' "$m"; done)"
  for m in $MODS; do
    deps=$(sed -n 's/^import Confine\.\([A-Za-z0-9_]*\).*/build\/Confine\/\1.olean/p' "Confine/$m.lean" | tr '\n' ' ')
    printf 'build/Confine/%s.olean: Confine/%s.lean %s\n' "$m" "$m" "$deps"
    printf '\t@lean -o $@ -i build/Confine/%s.ilean $< > build/%s.log 2>&1 && echo "ok %s" || { echo "FAILED %s"; head -40 build/%s.log; rm -f $@; exit 1; }\n' "$m" "$m" "$m" "$m" "$m"
  done; } > Makefile
T0=$(date +%s); make -k -j "$JOBS" --no-print-directory all; echo "compiled in $(( $(date +%s)-T0 )) s"

echo "== 3. ways round the kernel (comments included)"
grep -n -w -E 'sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|macro|elab|run_cmd|initialize|csimp|debug\.skipKernelTC' Confine/*.lean || echo "none"
grep -l -i sorry build/*.log && echo "a log mentions sorry" || echo "no log mentions sorry"

echo "== 4. kernel replay"
for m in $MODS; do leanchecker "Confine.$m" > "build/$m.replay" 2>&1 && printf 'ok %s  ' "$m" || { echo "REPLAY FAILED $m"; tail -3 "build/$m.replay"; }; done; echo

echo "== 5. axioms"
sed 's/^info: //' build/Main.log | tr '\n' ' ' | sed "s/'Confine/\n'Confine/g"; echo
