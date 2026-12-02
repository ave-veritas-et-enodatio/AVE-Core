"""Regression tests for manuscript/ave-kb/tools/verify-inbound-cite-shift.py.

Guards the 2026-09-19 ADDRESSING RULE. Before it, the checker collected candidate
citers by basename and then tested every cite against EVERY changed file sharing
that basename -- the path the author wrote was never read. Measured instance: a
13-line insertion into `manuscript/vol_1_foundations/main.tex` reported SHIFTED=4;
one citer spelled out `papers/2026_birefringence_letter/main.tex:60`, three were
bare `main.tex:53` in a ledger about the Letter. Nine tracked files are named
`main.tex`, and none of the four cites addressed vol_1's.

Asserts:
  * the tool's own can-it-fire + negative-control gate holds, driven through the
    real scan() against a throwaway two-tree git repo;
  * the mutation receipt holds -- in particular that the negative control is NOT
    vacuous: under the pre-fix basename-only rule the same fixture DOES fire;
  * the pure addressing functions read the path spellings this corpus actually
    uses (full, manuscript-relative, abbreviated, elided, repo-rooted, sibling
    repo, LaTeX-escaped, truncated by a non-ASCII ellipsis) the way the docstring
    says they do;
  * main()'s exit codes: 1 on a pinned shift, 0 on the replayed false positive,
    0 on a changed file that nobody cites (the honest zero the yield-inferred
    liveness control used to call a broken finder), and 2 on each failure the
    control now tests directly -- an unresolvable rev, an erroring `git grep` or
    `git diff-tree`, a dead self-gate;
  * exit 2, never 1, when no verdict was reached (2026-11-07): a crash in any mode,
    a usage error, and a citer blob, changed-file blob or subtree git cannot read
    (deleted, or cut short mid-stream) -- each reported out of band, each read by
    the pre-fix tool as an absent or shorter file, ending in a clean zero; and a
    run from a subdirectory, which read only that subtree. Plus the fix's own
    edges: an added or deleted file, a gitlink, and git tracing from env or config
    are still not aborts;
  * the citer `git grep` reads every row whole (2026-11-08): under `color.ui` /
    `color.grep = always` (pre-fix: with git's default slot colours, `int()` of a
    colour-wrapped line number raised, exit 2; with only the match slot coloured, set in
    the environment or the scanned repo's own config, each leaf came back wrapped, no cite
    matched, and the run printed a clean exit 0 -- from global or system config the
    self-gate saw it too and the run exited 2), `grep.column` (pre-fix: every text read as
    `<col>:<text>`) and `diff.default.binary` in the environment or the repo's own config
    (pre-fix: every file skipped as binary, exit 0), from a citer
    path holding `:` (exit 2) or a non-ASCII byte (C-quoted, so its link pinned nothing:
    exit 0 where the ASCII control exits 1; and #1079's re-pin of such a citer was never
    recognised), for a changed file named `-...` (git read it as options: exit 2 for
    `-notes.md`, a silent exit 0 for a whole option such as `-q`), past a checked-out
    submodule under `submodule.recurse` (its own files read as citers: a false SHIFTED,
    exit 1), for a citer that gitattributes declare binary (pre-fix: skipped, exit 0)
    and for a tip named by a ref git echoes in another form; a row that does not parse
    aborts (pre-fix: skipped, exit 0); and a user's init.templateDir reaches no fixture;
  * every path is read as its own bytes (2026-11-09): a citer path, a changed path and a
    link that are not UTF-8 never pass for another file's (decoded with 'replace' they
    did: the self-cite skip dropped a cite, a re-pin went unread, a link landed on the
    wrong file); a changed citer named with a carriage return or a newline is read, not
    the file named without it (asked for as `<rev>:<path>`, git read that one: a wrong
    re-pin passed); a file whose name holds a newline, absent at base, aborts nothing; a
    changed citer named in NFD keeps its re-pin on macOS; and the report prints each
    path in one form of its own;
  * each rev is read once, and every line as its own bytes (2026-11-10): a tip named by a
    ref that moves mid-run, or by a name that means two commits on macOS (one recomposed,
    one as typed), never hands the changed list one commit and the diff another (a clean
    exit 0); a changed file whose name is not UTF-8 keeps its re-pins, and a cited line
    holding such a byte compares as its own bytes; a cut-off character counts as one, as
    'replace' counted it (byte by byte, a cite or a link was dropped); a changed file named
    in NFD is looked for as its own bytes on macOS (in NFC, a clean that read none of its
    cites); the report prints every path in ASCII, so paths that look alike print apart;
    and the self-gate's object-store trees hold their files whatever the index config;
  * and their round-7 repairs (2026-11-10): main() reads each rev name once, in the scan
    alone (liveness read it too), and the moving-ref probe notes every call that reads the
    base or the tip by name; a rev git cannot resolve is refused with git's own reason, and a
    run with no changed files names the objects it read; a SHIFTED pair prints a byte that is
    not UTF-8 apart from the text of its escape; a Python older than 3.11 is refused with exit
    2, not the exit 1 of an uncaught exception; a cut-off run counts as 'replace' counted it
    at both bounds, and one that backtracks fails its test instead of hanging it; and the
    object-store fixture refuses a tree that does not hold its files;
  * and their round-8 repairs (2026-11-11): a plain `:/<text>` or `<rev>:<path>` rev is refused
    with what git was asked (read as typed, a subtree would scan as the repository), and a negated
    rev with what git printed; a rev name that
    is not ASCII is read twice, each reading with its own `-c`, and the two-commit name is
    refused with the key in the repo's own config
    and in ~/.gitconfig, through a git that recomposes as each place makes it (and on macOS the
    real git), and both emulations are checked against a table of what git on macOS does; a blob rev is
    refused, and a failed self-gate still names a bad rev; the
    moving-ref probe allows one read of each ref, before the move only; the NFD probes are
    armed by the emulation wherever git never recomposes; the self-gate's cut-off check asks
    about every alternative of BAD_UNIT at each length and the continuation byte just outside
    each second byte's range, exits 2 at once on a group that does not hold at the top level, and
    its verdict -- like the GREP loop's -- fails the self-gate; a pair printed escaped says so;
    the older-Python test refuses an atomic group as 3.10 does, and the timing test fails on one
    that is not atomic instead of hanging; and the ambiguous-prefix test holds whatever
    core.disambiguate says;
  * and their round-9 repairs (2026-11-20): a rev git reads as a path or a message search was
    refused by git's own split, before any reading (with `^{}` appended, `<rev>:x` read a
    directory `x^{}`, and on macOS `:/alpha|beta` and `:/!-zzz` read other commits: as the tip
    a clean, or a false SHIFTED), and a failing rev whose colon sits inside braces gets git's
    reason alone; both bad revs are named, and a commit whose tree git cannot read is not called
    a blob; the cut-off check asks every byte alone and before 80, every lead before each
    continuation edge and each four-byte lead at length three (shapes UTF-8 reads whole left
    out), says when the group misreads e2 80, and asks whether it holds inside a repetition too;
    each probe of the GREP and LOST loops is asked once and prints its own verdict; each rev's
    tree is read once; the emulation tests shut out a system gitconfig and build their twin refs
    where HFS+ cannot fold them; and the pin readers read every boolean as git does;
  * and their round-10 repairs (2026-11-20): a rev name is read as typed and peeled in a call of
    its own (asked with `^{}`, an unclosed reflog date took the suffix in and named another
    commit: a clean), a name git may read as a path must read as a commit, and one git reads
    whole runs (a message search among them); the brace rules of that test are pinned by a table;
    with the self-gate failed, an OSError on one rev is named beside the other's reason; the
    cut-off check asks inside each pattern's own repetition, says when the group reads e2 80 as
    two there, and its 120 bound and CUT_OFF's own rules are pinned; its fault names the
    patterns as well as re; the pin readers take INT_MIN and `0b` as the git that reads them
    does, and the test's reader no longer takes the Kelvin sign for `k`; the emulation rows are
    named by content; and the non-UTF-8 work-tree test skips where HFS+ renames the directory;
  * and their round-11 repairs (2026-12-01): a name holding a `:` anywhere must read as a commit (git
    2.49 and later split a colon after a bare `{`, and a brace counter written to git 2.39's split
    let 2.53's subtree through: a clean), and a path relative to the current directory is
    refused; a reading git gives with a warning -- a reflog date before the log, a name that is
    both a ref and a short ID -- is refused, quoting it (each was scanned as git's guess: a clean);
    a path to a commit git cannot peel gets git's reason; the cut-off check asks one pair, then
    atomicity, then the long run (a `re` both loose and reversed in a repetition hung on the run),
    and its LINK_ALT bound is pinned; and the moving-ref test asks both orders of a ref's two forms;
  * and their round-12 repairs (2026-12-01): only git's guesses are refused -- a reflog date before or across
    a gap in the log, a name that is two refs or a ref and a short ID -- and every other warning
    leaves the reading standing (round 11 refused any warning: a config notice ended every run, and
    in ~/.gitconfig the self-gate itself, at exit 2); a full object ID that also names a ref runs
    as git reads it, the ID; a colon name pins the guess rule too; a `:/<text>` search runs whatever
    its text holds; and a path that reads as a tag of a tree says so;
  * and their round-13 repairs (2026-12-01): git's warnings are read line by line at a newline alone (a ref
    name holding U+2028 split a guess warning in two, and the guess was scanned: a clean); a full
    object ID that also names a ref runs with a suffix too (`<id>~1`, `<id>^{commit}`), while
    `<id>@{1}` of a branch so named stays refused; a reflog with a gap and one with an early end are
    refused, each guess pinned; and a tag of a blob says so;
  * and their round-14 repairs (2026-12-01): a guess warning is known by its head, as git cuts a warning at
    4096 bytes (a ref name of about 4063 bytes lost the tail, and the guess was scanned: a clean); and a
    name that is not hex, or not as long as an object ID, is no full ID: both refused where ambiguous;
  * and their round-15 repairs (2026-12-02): the full-ID rule takes the repository's own ID length (a
    repository of SHA-256 IDs: a 40-hex guess refused, a 64-hex full ID read); the 64-hex row is
    derived from the fixture's object format; and the cut-short test runs on a fixture already reftable;

And the 2026-11-01 rules. Re-pinning stale cites on #1037-#1039 showed the checker
could not confirm a repair: it tested base[new] against tip[new], so a correct
re-pin read SHIFTED with a wrong next number and a wrong one read the same. And
`moved_to` took the first identical line in the file, so a `\\begin{itemize}` at
:717 reported :6 when it had gone to :719. Asserts:
  * a correct re-pin passes, a wrong one still fails, a repeated line maps to
    where it went -- directly, through the gate, and through main()'s exit codes;
  * every row of the tool's own REPINS table holds;
  * the pure functions read hunk headers, zero-length sides and line pairing the
    way the docstring says they do.

And their repairs. A diff that gives no address has not agreed; a blank line asks
the diff; either side of a tie passes; has-line reads a re-pin at both numbers; a
pair needs no rival and a line moved whole is nobody's re-pin; a final newline is
not a line. Two things the REPINS table cannot hold are pinned here: a target with a
NUL byte, and rows alike but for their digits pairing in order.

Run directly (`python tools/tests/test_verify_inbound_cite_shift.py`) or via pytest.
"""

import importlib.util
import re
import subprocess
import sys
import unittest
from pathlib import Path

_TOOL = Path(__file__).resolve().parent.parent / "verify-inbound-cite-shift.py"

#: The nine tracked `main.tex` files of the measured instance.
_MAINS = sorted(
    ["manuscript/vol_%s/main.tex" % v for v in (
        "0_engineering_compendium", "1_foundations", "2_subatomic", "3_macroscopic",
        "4_engineering", "5_biology", "6_periodic_table", "9_vacuum_datasheet")]
    + ["papers/2026_birefringence_letter/main.tex"]
)
_VOL1 = "manuscript/vol_1_foundations/main.tex"
_LETTER = "papers/2026_birefringence_letter/main.tex"


def _load_module():
    spec = importlib.util.spec_from_file_location("verify_inbound_cite_shift", _TOOL)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _candidates(mod, text, same=_MAINS):
    comps, anchored, sibling = mod.cite_comps(text)
    return mod.path_candidates(comps, anchored, sibling, same)


# ------------------------------------------------------------ the fixture gate

def test_gate_can_fire_and_negative_controls_hold():
    mod = _load_module()
    lines = []
    assert mod.run_gate(out=lines.append), "\n".join(lines)
    assert any("can-it-fire" in l for l in lines)
    assert any("negative control" in l for l in lines)
    assert all("[PASS]" in l for l in lines), "\n".join(lines)
    # the damaged-object probes are part of every run's liveness: pin them, so that
    # dropping one (or the loop) is a test failure and not a quieter self-gate
    damaged = ["citer blob (the only match)", "citer blob (beside a match)",
               "changed-file blob (deleted)", "changed-file blob (cut short)",
               "re-pinning citer blob (deleted)", "subtree (deleted)"]
    for name in damaged:
        assert any(l.lstrip().startswith("[PASS] a damaged %s aborts" % name) for l in lines), name
    assert sum(l.lstrip().startswith("[PASS] a damaged ") for l in lines) == len(damaged)
    assert any(l.lstrip().startswith("[PASS] a `-U0` diff that comes back with context lines") for l in lines)
    grep = ["colour config", "column config", "citer path holding a colon", "citer path not ASCII",
            "changed file named -x", "checked-out submodule", "citer declared binary",
            "diff.default.binary config", "binary file naming the leaf",
            "changed file named like a pattern", "line-number config", "citer path not UTF-8",
            "citer line holding a NUL", "changed citer named with a CR", "changed citer not UTF-8",
            "citer link not UTF-8", "changed citer named in NFD", "changed file named not UTF-8",
            "cite gap holding a cut-off character", "link text holding cut-off characters",
            "changed file named in NFD", "tip named by a ref that moves"]
    for name in grep:
        assert any(l.lstrip().startswith("[PASS] a %s: every citer row read whole" % name) for l in lines), name
    assert any(l.lstrip().startswith("[PASS] this Python's re and the gate's patterns read ill-formed bytes "
                                     "as 'replace' did") for l in lines)
    assert any(l.lstrip().startswith("[PASS] a tip named as a path in a tree") for l in lines)
    assert any(l.lstrip().startswith("[PASS] a tip named by an unclosed reflog date") for l in lines)
    assert any(l.lstrip().startswith("[PASS] a tip named by a reflog date before the log") for l in lines)
    # and the whole gate: 10 original probes, one per REPINS row plus #1079's 7 re-pin
    # checks, the damaged objects, the -U0 context-lines probe, the path-rev probe and the two
    # reflog probes, the cut-off check, and the citer-grep cases -- so dropping ANY probe, from any
    # of the merged branches, fails here
    assert len(lines) == 10 + len(mod.REPINS) + 7 + len(damaged) + 1 + 3 + 1 + len(grep), len(lines)
    assert sorted(mod.LOST) == sorted(damaged)
    assert sorted(mod.GREP) == sorted(grep)


def test_mutation_receipt_holds():
    import contextlib
    import io

    mod = _load_module()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        assert mod.mutation_receipt() == 0, buf.getvalue()
    assert not mod.MUTATE, "a mutation leaked out of the receipt"
    # Every row present, under its own number. Merging #1079 interleaved #1081's rows
    # into M6-M39 without a conflict marker; a dropped or renumbered row must fail here.
    rows = re.findall(r"\[(OK|BROKEN)\] M(\d+) ", buf.getvalue())
    assert {int(n) for _, n in rows} == set(range(1, 50 + len(mod.GREP))), sorted({int(n) for _, n in rows})
    assert all(status == "OK" for status, _ in rows)
    # one row per citer-grep case, each with its rule off (grep-config-unpinned drops two flags,
    # one per case it serves; grep-no-z also brings back the pre-fix split)
    for rule in ("grep-config-unpinned", "grep-no-z", "grep-no-e", "grep-recurses", "grep-commit",
                 "grep-binary-config", "grep-binary", "grep-no-F", "grep-no-n", "grep-path-lossy",
                 "grep-text-no-nul", "load-by-name", "paths-lossy", "grep-text-lossy", "diff-precomposed",
                 "blob-lossy", "gap-per-byte", "link-per-byte", "grep-precomposed", "revs-as-typed"):
        assert "(%s): with only that rule off the run must read" % rule in buf.getvalue(), rule
    # ...and by case: two rules serve two cases each, so a receipt that ran one of those cases
    # twice and the other never would pass the rule check. Each case's whole row, once.
    for name, c in mod.GREP.items():
        row = ("read the citer rows of a %s with one rule off (%s): with only that rule off the run must "
               "read %s -- got %s; with it on they must read whole and fire -- got %s"
               % (name, c.rule, c.unpinned, c.unpinned, mod.GREP_WANT))
        assert buf.getvalue().count(row) == 1, name
    # ...and the path-rev row: its rule off, the tip read as the directory, a clean
    assert ("read a tip named as a path as any rev (rev-path-ok): `<tip>:x` must read as the directory "
            "`x`, a clean exit 0, SHIFTED=0 -- got exit 0, SHIFTED=0; named by its ID the tip must "
            "exit 1, SHIFTED=1 -- got exit 1, SHIFTED=1") in buf.getvalue()
    # ...and the reflog row: the suffix asked with the name, the unclosed date read as the base
    assert ("ask for a rev name with `^{}` in one call (rev-suffix): `refs/fixture/log@{2000-01-05` must read "
            "as the base, a clean exit 0, SHIFTED=0 -- got exit 0, SHIFTED=0; `refs/fixture/log@{2000-01-11}` "
            "must name the tip, exit 1, SHIFTED=1 -- got exit 1, SHIFTED=1") in buf.getvalue()
    # ...and the warning row: a reading git warned about taken, the date before the log read as the base
    assert ("take a rev git reads only with a warning (rev-warning-ok): `refs/fixture/log@{1999-12-01}` must "
            "read as the base, a clean exit 0, SHIFTED=0 -- got exit 0, SHIFTED=0; `refs/fixture/log@{2000-01-11}` "
            "must name the tip, exit 1, SHIFTED=1 -- got exit 1, SHIFTED=1") in buf.getvalue()


def test_the_default_fixture_repo_carries_the_hostile_config():
    """Every self-gate verdict is reached under it, not only the GREP probes' (the colour and
    the column probe each set the other's trigger benign, to isolate their own). Read as git
    resolves each key, not from the repo's own file alone: a worktree config copied in from a
    template would outrank that file."""
    mod = _load_module()
    with mod.fixture_repo(["explicit-B"], [mod.B]) as (repo, _, _t):
        got = {key: repo.sh("config", key).strip() for key, _v in mod.HOSTILE}
    assert got == dict(mod.HOSTILE)
    # By name, not read off HOSTILE itself: a dropped entry must fail here, on every platform
    # (core.precomposeUnicode does nothing off macOS;
    # test_git_add_in_a_fixture_keeps_a_non_ascii_name_as_written holds what it does there).
    assert sorted(dict(mod.HOSTILE)) == sorted([
        "color.ui", "color.grep", "color.grep.filename", "color.grep.lineNumber", "color.grep.column",
        "color.grep.separator", "color.grep.match", "grep.column", "grep.lineNumber", "core.quotePath",
        "submodule.recurse", "grep.patternType", "core.precomposeUnicode"])
    assert {"color.ui": "always", "color.grep": "always", "grep.column": "true", "grep.lineNumber": "false",
            "core.quotePath": "true", "submodule.recurse": "true", "grep.patternType": "basic",
            "core.precomposeUnicode": "true"}.items() <= got.items()


def test_explicit_path_to_sibling_does_not_fire_but_a_real_shift_does():
    """The two fixtures the fix exists for, asserted directly rather than via the gate."""
    mod = _load_module()
    pinned, amb, rc, res = mod.fixture_scan(mod.ALL, moved=[mod.B])
    assert "explicit-A" not in pinned and "explicit-A" not in amb      # cite to A, B moved
    assert pinned.get("explicit-B") == "SHIFTED" and rc == 1           # cite to B, B moved
    assert amb.get("bare-ambiguous") == "SHIFTED"                      # advisory, not gating
    assert "bare-ambiguous" not in pinned
    assert res["found"] > res["tested"] > 0 and res["elsewhere"] > 0


def test_pre_fix_rule_reproduces_the_false_positive():
    mod = _load_module()
    mod.MUTATE.add("basename-only")
    try:
        pinned, _, rc, _ = mod.fixture_scan(["explicit-A"], moved=[mod.B])
    finally:
        mod.MUTATE.discard("basename-only")
    assert pinned.get("explicit-A") == "SHIFTED" and rc == 1
    pinned, amb, rc, _ = mod.fixture_scan(["explicit-A"], moved=[mod.B])
    assert not pinned and not amb and rc == 0


# ------------------------------------------------ liveness + main()'s exit codes
#
# Until 2026-09-19 liveness was INFERRED from yield ("changed files but zero cites
# resolved => the finder is broken"), which exited 2 on 15 of the 30 most recent
# merges into main -- every one a branch whose changed files were un-cited or
# newly added. It is now a fixed positive control proven before the scan.

def _main_rc(mod, keys, moved, base=None, repo_cls=None):
    with mod.fixture_repo(keys, moved) as (repo, b, t):
        if repo_cls is not None:
            repo = repo_cls(cwd=repo.cwd, scrub_env=True)
        return mod.main(base or b, t, repo=repo)


def test_main_exit_1_on_a_pinned_shift():
    mod = _load_module()
    assert _main_rc(mod, mod.ALL, [mod.B]) == 1


def test_main_exit_0_on_the_replayed_false_positive():
    mod = _load_module()
    assert _main_rc(mod, ["explicit-A", "bare-ambiguous"], [mod.B]) == 0


def test_main_exit_0_when_nobody_cites_the_changed_file():
    """The honest zero. The pre-fix control called this "the FINDER is broken"."""
    mod = _load_module()
    assert _main_rc(mod, [], [mod.UNIQUE]) == 0


def test_main_exit_2_on_a_rev_that_does_not_resolve():
    mod = _load_module()
    assert _main_rc(mod, mod.ALL, [mod.B], base="no-such-rev") == 2


def test_main_exit_2_when_git_grep_errors():
    mod = _load_module()

    class GrepFails(mod.Repo):
        def raw(self, *a, stdin=None):
            if "grep" in a[:5]:
                return 128, b""
            return super().raw(*a, stdin=stdin)

    # without the return-code check this reads as a clean zero
    assert _main_rc(mod, mod.ALL, [mod.B], repo_cls=GrepFails) == 2

    class GrepKilled(mod.Repo):                     # a signal: subprocess returns it NEGATIVE
        def raw(self, *a, stdin=None):
            if "grep" in a[:5]:
                self.err = ""
                return -9, b""
            return super().raw(*a, stdin=stdin)

    assert _main_rc(mod, mod.ALL, [mod.B], repo_cls=GrepKilled) == 2


def test_main_exit_2_when_the_gate_is_dead():
    mod = _load_module()
    mod.MUTATE.add("address-nothing")
    try:
        assert _main_rc(mod, mod.ALL, [mod.B]) == 2
    finally:
        mod.MUTATE.discard("address-nothing")


def test_main_exit_2_names_the_environment_when_the_fixture_cannot_be_built():
    """The gate runs on every invocation, so a git that will not `init` must not be
    reported as "this build cannot fire" -- still exit 2, but with the true cause."""
    import contextlib
    import io

    mod = _load_module()
    real = mod.Repo.raw

    def no_init(self, *a, stdin=None):
        if a and a[0] == "init":
            self.err = "fatal: cannot mkdir: Read-only file system"
            return 128, b""
        return real(self, *a, stdin=stdin)

    buf = io.StringIO()
    mod.Repo.raw = no_init
    try:
        with contextlib.redirect_stdout(buf):
            rc = mod.main("HEAD", "HEAD", repo=mod.Repo())
    finally:
        mod.Repo.raw = real
    assert rc == 2
    assert "could not be BUILT" in buf.getvalue() and "Read-only file system" in buf.getvalue()
    assert "cannot fire" not in buf.getvalue()


# ------------------------------------- exit 2, never 1, when no verdict was reached
#
# Exit 1 is the verdict "a pinned cite moved". Until 2026-11-07 two routes reached it
# without any verdict: an uncaught exception (Python exits 1 on a traceback) and an
# object git could not read, which every call read as an empty answer -- a citer
# never found, a changed file skipped, "no changed files" -- and the run printed a
# clean zero. Each test below fails at f88f49e9.

def _git_free_env(**extra):
    """os.environ minus GIT_*: a hook exporting GIT_DIR must not aim a test at the real repo."""
    import os
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(extra)
    return env


def _damage(repo, rev, path, how="delete"):
    """Delete the object `rev:path` names (blob or subtree), or cut its loose file to half,
    after the tree is written -- as the solidity ratchet's `unreadable-base` fixture does.
    Independent of the tool's own fixture `damage=`, so these tests fail on the pre-fix
    tool for the behavioural reason, not on a missing helper."""
    import os
    oid = repo.sh("rev-parse", "%s:%s" % (rev, path)).strip()
    loose = os.path.join(repo.cwd, ".git", "objects", oid[:2], oid[2:])
    if how == "delete":
        os.remove(loose)
        return
    with open(loose, "rb") as fh:
        data = fh.read()
    os.chmod(loose, 0o644)
    with open(loose, "wb") as fh:
        fh.write(data[:len(data) // 2])


def _main_out(mod, keys, moved, damage=()):
    import contextlib
    import io

    buf = io.StringIO()
    with mod.fixture_repo(keys, moved) as (repo, b, t):
        for side, path, how in damage:
            _damage(repo, b if side == "base" else t, path, how)
        with contextlib.redirect_stdout(buf):
            rc = mod.main(b, t, repo=repo)
    return rc, buf.getvalue()


def _two_trees(base_files, tip_files, gitlinks=None):
    """A throwaway repo with the given trees; gitlinks = {path: (base oid, tip oid)}."""
    import contextlib

    mod = _load_module()

    @contextlib.contextmanager
    def ctx():
        with mod.fixture_repo([], []) as (repo, _, _t):
            trees = []
            for k, files in enumerate((base_files, tip_files)):
                tree = mod._write_tree(repo, repo.cwd, files)
                if gitlinks:
                    for path, oids in gitlinks.items():
                        repo.raw("update-index", "--add", "--cacheinfo", "160000,%s,%s" % (oids[k], path))
                    tree = repo.sh("write-tree").strip()
                trees.append(tree)
            yield mod, repo, trees[0], trees[1]
    return ctx()


def test_every_mode_exits_2_on_a_re_that_misreads_bad_unit():
    """A `re` that does not read BAD_UNIT as 'replace' did leaves no verdict, as a fixture that
    cannot be built leaves none: --selftest and --mutation-receipt exit 2, as a real run does, each
    naming it. The check cannot tell such a `re` from a pattern of the gate's own edited to misread
    (here PAT_TMPL's gap bound raised to four), so it names both and clears neither: 4d0bd75ff
    called the edited pattern "an environment fault, not a verdict about the gate". On such a
    `re` (BAD_UNIT's group made non-atomic, as the cut-off tests make it) 903cbf151's --selftest
    exited 1, "the gate is broken", and its --mutation-receipt exited 0,
    "MUTATION RECEIPT OK": M5 and M33, which switch a rule off and want the gate dead, read a gate
    that was dead before anything was switched off. So the receipt now also wants the self-gate
    to pass unmutated before those rows hold: with run_gate() stubbed to fail, M5 and the three
    M33 rows break. Fails at 903cbf151, and at 4d0bd75ff (its message)."""
    import contextlib
    import io

    child = ("import importlib.util, re, sys\n"
             "spec = importlib.util.spec_from_file_location('gate', sys.argv[1])\n"
             "mod = importlib.util.module_from_spec(spec)\n"
             "spec.loader.exec_module(mod)\n"
             "loose = mod.BAD_UNIT.replace('(?>', '(?:', 1)\n"
             "mod.PAT_TMPL = mod.PAT_TMPL.replace(mod.BAD_UNIT, loose)\n"
             "mod.LINK_TAIL = re.compile(mod.LINK_TAIL.pattern.replace(mod.BAD_UNIT, loose))\n"
             "mod.BAD_UNIT = loose\n"
             "sys.exit(mod.main(sys.argv[3], sys.argv[3]) if sys.argv[2] == 'main' else getattr(mod, sys.argv[2])())\n")
    mod = _load_module()
    with mod.fixture_repo([], []) as (repo, base, _t):
        for mode in ("selftest", "mutation_receipt", "main"):
            r = subprocess.run([sys.executable, "-c", child, str(_TOOL), mode, base], capture_output=True,
                               timeout=300, cwd=repo.cwd, env=_git_free_env())
            assert r.returncode == 2 and b"-- no verdict: a fault in re, or a defect in BAD_UNIT" in r.stdout, (
                mode, r.returncode, r.stdout[-600:], r.stderr[-400:])
        # a pattern edited to misread looks the same to the check: it must not clear the gate
        edited = "\n".join(line for line in child.split("\n") if "loose" not in line).replace(
            "spec.loader.exec_module(mod)\n", "spec.loader.exec_module(mod)\n"
            "mod.PAT_TMPL = mod.PAT_TMPL.replace('){0,3}:', '){0,4}:')\n")
        r = subprocess.run([sys.executable, "-c", edited, str(_TOOL), "selftest", base], capture_output=True,
                           timeout=300, cwd=repo.cwd, env=_git_free_env())
        assert r.returncode == 2 and b"or this build's own patterns" in r.stdout, (r.returncode, r.stdout[-600:])
        assert b"not a verdict about the gate" not in r.stdout and b"a cite gap of 4 x" in r.stdout, r.stdout[-600:]
    mod.run_gate = lambda out=print: False
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = mod.mutation_receipt()
    out = buf.getvalue()
    assert rc == 1 and "[BROKEN] M5 " in out and out.count("[BROKEN] M33 ") == 3, out[-2000:]
    assert out.count("[BROKEN]") == 4, out[-2000:]


def test_a_fork_failure_in_the_self_gate_is_named_not_a_crash():
    """liveness() reports an OSError in the self-gate -- git cannot fork: a full process table,
    too many open files -- as an environment fault, exit 2, naming it. With the self-gate failed,
    main() then names a bad rev, and 903cbf151 let that git call's OSError out of main(): a
    traceback, and "the gate crashed" in place of the fault liveness named. main() now names it
    on the rev it was reading, as it names any bad rev. Fails at 903cbf151."""
    import contextlib
    import io

    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        real = mod.Repo.raw

        def no_fork(self, *a, stdin=None):
            raise BlockingIOError(35, "Resource temporarily unavailable")

        def gate(out=print):
            mod.Repo.raw = no_fork
            raise BlockingIOError(35, "Resource temporarily unavailable")

        mod.run_gate = gate
        out, err = io.StringIO(), io.StringIO()
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                rc = mod.main(b, t, repo=repo)
        finally:
            mod.Repo.raw = real
    assert rc == 2 and "the self-gate could not be BUILT" in out.getvalue(), (rc, out.getvalue(), err.getvalue())
    assert "the gate crashed" not in out.getvalue() and "Traceback" not in err.getvalue(), (out.getvalue(), err.getvalue())


def test_a_failed_self_gate_names_an_os_error_on_one_rev_and_the_other_rev_s_reason():
    """With the self-gate failed, main() names a bad rev; 4d0bd75ff dropped an OSError raised while
    reading one rev (an argument list too long, a fork that failed) as a fault liveness had named
    -- it had not -- and with it the other rev's reason. Each rev is named now: a blob base for
    what it is, and the tip by the OSError git could not run on. The self-gate is stubbed to fail.
    Fails at 4d0bd75ff."""
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        rc, blob = repo.raw("hash-object", "-w", "--stdin", stdin=b"a blob, not a tree\n")
        assert rc == 0, repo.err
        blob = blob.decode().strip()
        tip = "refs/fixture/too-long"
        real = mod.Repo.raw

        def raw(self, *a, stdin=None):
            if tip in a:
                raise OSError(7, "Argument list too long")
            return real(self, *a, stdin=stdin)

        mod.Repo.raw = raw
        try:
            mod.run_gate = lambda out=print: out("  [FAIL] a stubbed probe") and False
            rc, out, _ = _run_seeing_texts(mod, repo, blob, tip)
        finally:
            mod.Repo.raw = real
    assert rc == 2 and "base rev `%s` names neither a commit nor a tree" % blob in out, out
    assert "tip rev `%s` could not be read -- git could not run: [Errno 7] Argument list too long" % tip in out, out
    assert "self-gate FAILED" in out and "the gate crashed" not in out, out


def test_main_exit_2_on_a_crash_inside_scan():
    """A ValueError -- the type the colour-config crash raises -- in the REAL scan; the
    self-gate's fixture scans run untouched first."""
    import contextlib
    import io

    mod = _load_module()
    real = mod.scan
    with mod.fixture_repo(["explicit-B"], [mod.B]) as (repo, b, t):
        def crash(r, *a, **k):
            if r is repo:
                raise ValueError("forced crash inside scan()")
            return real(r, *a, **k)

        buf = io.StringIO()
        mod.scan = crash
        try:
            with contextlib.redirect_stdout(buf):
                rc = mod.main(b, t, repo=repo)
        finally:
            mod.scan = real
    assert rc == 2, buf.getvalue()
    assert "the gate crashed (ValueError: forced crash inside scan())" in buf.getvalue()


def test_cli_exit_2_on_a_crash():
    """The process exit code, through the tool's own __main__: `git diff` raises in the
    repo under test only (the self-gate's fixtures are other directories)."""
    driver = (
        "import os, runpy, subprocess, sys\n"
        "real = subprocess.run\n"
        "target = os.path.realpath(os.environ['CRASH_IN'])\n"
        "def fake(args, *a, **kw):\n"
        "    if args[1:2] == ('diff',) and os.path.realpath(kw.get('cwd') or '') == target:\n"
        "        raise ValueError('forced crash inside scan()')\n"
        "    return real(args, *a, **kw)\n"
        "subprocess.run = fake\n"
        "sys.argv = sys.argv[1:]\n"
        "runpy.run_path(sys.argv[0], run_name='__main__')\n"
    )
    mod = _load_module()
    with _two_trees({"docs/c.md": ["x"]}, {"docs/c.md": ["y"]}) as (_, repo, b, t):
        r = subprocess.run([sys.executable, "-c", driver, str(_TOOL), b, t], capture_output=True,
                           text=True, cwd=repo.cwd, env=_git_free_env(CRASH_IN=repo.cwd))
    assert r.returncode == 2, r.stdout + r.stderr
    assert "the gate crashed (ValueError" in r.stdout


def test_cli_usage_exits_2():
    """An empty `$(git merge-base ...)` in the Makefile leaves ONE argument."""
    r = subprocess.run([sys.executable, str(_TOOL), "HEAD"], capture_output=True, text=True)
    assert r.returncode == 2, r.stdout + r.stderr
    assert "usage:" in r.stderr


def test_cli_from_a_subdirectory_reads_the_whole_repo():
    """From a subdirectory git grep searches only that subtree: the pre-fix run, started
    in docs/, found the shifted cite's citer nowhere and exited 0."""
    mod = _load_module()
    with mod.fixture_repo(["explicit-B"], [mod.B]) as (repo, b, t):
        rcs = [subprocess.run([sys.executable, str(_TOOL), b, t], capture_output=True, text=True,
                              cwd=cwd, env=_git_free_env()).returncode
               for cwd in (repo.cwd, repo.cwd + "/manuscript")]
    assert rcs == [1, 1], rcs


def test_cli_without_a_work_tree_and_with_odd_paths():
    """Moving to the top level is for a work tree only. A bare repo and a cwd inside .git/
    have no subtree to miss and no top level to move to; a relative GIT_DIR/GIT_WORK_TREE
    must survive the move; a top level whose name ends in a space must too. Each exits 1,
    like the run at the root."""
    import shutil
    import tempfile

    mod = _load_module()
    env = _git_free_env()

    def rc(cwd, **extra):
        return subprocess.run([sys.executable, str(_TOOL), b, t], capture_output=True, text=True,
                              cwd=cwd, env=dict(env, **extra)).returncode

    scratch = tempfile.mkdtemp(prefix="inbound-cite-odd-")
    try:
        with mod.fixture_repo(["explicit-B"], [mod.B]) as (repo, b, t):
            bare = scratch + "/bare.git"
            subprocess.run(["git", "init", "-q", "--bare", bare], env=env, check=True)
            shutil.rmtree(bare + "/objects")
            shutil.copytree(repo.cwd + "/.git/objects", bare + "/objects")
            spaced = scratch + "/repo "
            shutil.copytree(repo.cwd, spaced, symlinks=True)
            got = {"root": rc(repo.cwd), "bare repo": rc(bare), "cwd inside .git": rc(repo.cwd + "/.git"),
                   "relative GIT_DIR from docs/": rc(repo.cwd + "/docs", GIT_DIR="../.git", GIT_WORK_TREE=".."),
                   "top level ending in a space": rc(spaced + "/docs")}
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    assert got == {k: 1 for k in got}, got


def test_cli_outside_a_repo_cannot_start():
    import shutil
    import tempfile

    cwd = tempfile.mkdtemp(prefix="inbound-cite-norepo-")
    try:
        r = subprocess.run([sys.executable, str(_TOOL), "HEAD~1", "HEAD"], capture_output=True,
                           text=True, cwd=cwd, env=_git_free_env(GIT_CEILING_DIRECTORIES=cwd))
    finally:
        shutil.rmtree(cwd, ignore_errors=True)
    assert r.returncode == 2, r.stdout + r.stderr
    assert "cannot start" in r.stdout and "crashed" not in r.stdout


def test_selftest_and_receipt_exit_2_when_the_fixture_cannot_be_built():
    """Exit 1 from these modes means "the gate is broken"; an environment that cannot
    build the throwaway repo has proved nothing about the gate either way."""
    mod = _load_module()
    real = mod.Repo.raw

    def no_init(self, *a, stdin=None):
        if a and a[0] == "init":
            self.err = "fatal: cannot mkdir: Read-only file system"
            return 128, b""
        return real(self, *a, stdin=stdin)

    mod.Repo.raw = no_init
    try:
        assert mod.selftest() == 2
        assert mod.mutation_receipt() == 2
    finally:
        mod.Repo.raw = real
    assert not mod.MUTATE, "a mutation leaked out of the receipt"


def test_main_exit_2_when_a_citer_blob_cannot_be_read():
    """git grep reports the lost blob only on stderr -- and its exit code says nothing:
    1 ("no match") when the lost file was the only match, 0 beside any other match."""
    mod = _load_module()
    for keys in (["explicit-B"], ["explicit-B", "beside-B-bare"]):
        assert _main_out(mod, keys, [mod.B])[0] == 1                 # the control: it fires
        rc, out = _main_out(mod, keys, [mod.B], damage=[("tip", mod.CITERS, "delete")])
        assert rc == 2, (keys, out)
        assert "unable to read" in out and mod.CITERS in out and "clean —" not in out


def test_main_exit_2_when_a_changed_files_blob_cannot_be_read():
    """`cat-file --batch` answers `missing` for it, exactly as for a path not in the tree."""
    mod = _load_module()
    rc, out = _main_out(mod, ["explicit-B"], [mod.B], damage=[("base", mod.B, "delete")])
    assert rc == 2, out
    assert "is a blob in that tree" in out and mod.B in out and "clean —" not in out


def test_main_exit_2_when_a_changed_files_blob_is_cut_short():
    """A blob big enough to stream: cat-file prints its full-size header, part of the body,
    then exits 128. The pre-fix run kept the part, read the cited line as never valid at
    base, and printed a clean."""
    import contextlib
    import io

    rows = ["row %d of a long table" % i for i in range(1, 301)]
    cite = {"docs/c.md": ["see `big.txt:290`"]}
    for cut in (False, True):
        with _two_trees(dict(cite, **{"big.txt": rows}),
                        dict(cite, **{"big.txt": ["new"] + rows})) as (mod, repo, b, t):
            if cut:
                _damage(repo, b, "big.txt", "truncate")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = mod.main(b, t, repo=repo)
        assert rc == (2 if cut else 1), buf.getvalue()
    assert "clean —" not in buf.getvalue()


def _fake_catfile(mod, rc, reply):
    """A Repo whose `cat-file --batch` answers `reply` with exit `rc`, and whose tree
    lists `f.txt` as a blob (with the object ID load() asks for it by)."""
    class Fake(mod.Repo):
        def raw(self, *a, stdin=None):
            if a[:1] == ("cat-file",):
                self.err = "fatal: unable to stream" if rc else ""
                return rc, reply
            return 0, b""

        def tree(self, rev):
            self._oids[rev] = {"f.txt": "a" * 40}
            return {"f.txt": "blob"}
    return Fake(cwd="/nonexistent")


def test_load_rejects_each_kind_of_short_read_on_its_own():
    """The exit-code check and the body-length check each stand alone: a git that sent
    the whole body and still failed, or exited 0 with the body cut short, is not read."""
    mod = _load_module()
    body = b"line 1\nline 2\n"
    whole = b"%s blob %d\n%s\n" % (b"a" * 40, len(body), body)
    assert _fake_catfile(mod, 0, whole).blob("t", "f.txt") == ["line 1", "line 2", ""]   # control
    for rc, reply in ((128, whole), (0, whole[:-6]), (0, whole[:whole.index(b"\n") + 1])):
        try:
            got = _fake_catfile(mod, rc, reply).blob("t", "f.txt")
        except mod.GateError:
            continue
        raise AssertionError("rc=%d reply=%r was read as %r" % (rc, reply, got))


def test_each_damaged_object_fixture_gives_its_verdict_whole():
    """The control under every LOST row, pinned as literals: the fixture must reach this
    verdict with every object present, or the abort it shows when damaged proves
    nothing. The re-pin row's control is a PASS: its false verdict, with the rule off,
    is a false SHIFTED."""
    mod = _load_module()
    want = {"citer blob (the only match)": "exit 1", "citer blob (beside a match)": "exit 1",
            "changed-file blob (deleted)": "exit 1", "changed-file blob (cut short)": "exit 1",
            "re-pinning citer blob (deleted)": "exit 0", "subtree (deleted)": "exit 1"}
    got = {name: mod.lost_object_verdict(name, damaged=False).split(",")[0] for name in mod.LOST}
    assert got == want, got


def test_an_abort_that_does_not_name_the_damaged_object_proves_nothing():
    """The self-gate's damaged-object probes count an abort only when it names the
    damaged `<tree>:<path>` or object id. Not the bare path: `manuscript` (the subtree
    probe) is a substring of every fixture file beneath it."""
    mod = _load_module()
    real = mod.scan

    def unrelated(*a, **k):
        raise mod.GateError("an unrelated fault while reading manuscript/vol_2_subatomic/main.tex")

    mod.scan = unrelated
    try:
        got = {name: mod.lost_object_verdict(name) for name in mod.LOST}
    finally:
        mod.scan = real
    assert all(v.startswith("ABORT, but not naming it") for v in got.values()), got


def test_main_exit_2_when_a_subtree_cannot_be_read():
    """`git diff` exits 128 with an empty stdout -- read naively, "no changed files"."""
    mod = _load_module()
    rc, out = _main_out(mod, ["explicit-B"], [mod.B], damage=[("tip", "manuscript", "delete")])
    assert rc == 2, out
    assert "exited 128" in out and "no changed files" not in out


# The fix must not turn ordinary absence into an abort. These pass on the pre-fix tool
# too; they guard the fix's own edges.

def test_a_file_the_tree_does_not_hold_is_absent_not_unreadable():
    """Added and deleted files answer `missing` from cat-file -- and are really absent."""
    old = ["old %d" % i for i in range(1, 9)]
    base = {"docs/gone.md": old, "a/same.md": old, "docs/cites.md": ["see `gone.md:3` and `same.md:2`"]}
    tip = {"a/same.md": ["new"] + old, "b/same.md": old, "docs/cites.md": base["docs/cites.md"]}
    with _two_trees(base, tip) as (mod, repo, b, t):
        res = mod.scan(repo, b, t)
        assert mod.main(b, t, repo=repo) == 0
    assert not res["grep_errors"]
    # gone.md has no tip and b/same.md no base: neither is "found"; a/same.md is, and the
    # bare name it shares with the added b/same.md makes it advisory
    assert res["found"] == 1 and [f.target for f in res["ambiguous"]] == ["a/same.md"]


def test_a_gitlink_is_absent_not_unreadable():
    """A submodule pointer is `commit` in the tree; its object is never in this repo."""
    one, two = "1" * 40, "2" * 40
    files = {"docs/cites.md": ["the pin is at `vendor/sub:3`"]}
    with _two_trees(files, files, gitlinks={"vendor/sub": (one, two)}) as (mod, repo, b, t):
        assert "vendor/sub" in repo.sh("diff", "--name-only", b, t)
        assert mod.main(b, t, repo=repo) == 0


def test_git_tracing_does_not_abort_a_run():
    """Tracing writes to stderr, which is now read as a grep error. GIT_TRACE* is env-only
    and scrubbed; trace2 can come from git CONFIG too -- `~/.gitconfig` reaches the
    self-gate's fixtures as well as the real run -- and is switched off by env."""
    import os
    import tempfile

    mod = _load_module()
    saved = dict(os.environ)
    home = tempfile.mkdtemp(prefix="inbound-cite-home-")
    try:
        with open(os.path.join(home, ".gitconfig"), "w") as fh:
            fh.write("[trace2]\n\tnormalTarget = 2\n\tperfTarget = 2\n")
        with mod.fixture_repo(["explicit-B"], [mod.B]) as (fixture, b, t):
            env = _git_free_env(HOME=home, GIT_TRACE="1", GIT_TRACE2="1", GIT_TRACE_PERFORMANCE="1")
            env.pop("XDG_CONFIG_HOME", None)
            os.environ.clear()                                 # built BEFORE the clear: PATH kept
            os.environ.update(env)
            repo = mod.Repo(cwd=fixture.cwd)                   # the real-run constructor
            assert mod.main(b, t, repo=repo) == 1
    finally:
        os.environ.clear()
        os.environ.update(saved)
        import shutil
        shutil.rmtree(home, ignore_errors=True)


def test_git_diff_opts_does_not_reach_the_real_run():
    """GIT_DIFF_OPTS=--unified=N overrides even plumbing's -U0. Through #1079's re-pin
    check, a hunk widened by context lines let a WRONG re-pin "land on the row that
    replaced it" and the run exited 0. The real run scrubs the variable."""
    import os

    mod = _load_module()
    saved = dict(os.environ)
    with mod.two_trees(*mod._context_trees()) as (fixture, b, t):
        try:
            env = _git_free_env(GIT_DIFF_OPTS="--unified=3")
            os.environ.clear()
            os.environ.update(env)
            repo = mod.Repo(cwd=fixture.cwd)                   # the real-run constructor
        finally:
            os.environ.clear()
            os.environ.update(saved)
        assert "GIT_DIFF_OPTS" not in repo.env
        assert mod.main(b, t, repo=repo) == 1


def test_a_diff_with_context_lines_voids_the_run():
    """The belt behind the scrub: a -U0 diff that comes back with context lines, from
    any source, is a `git diff-tree` error, not a smaller set of changes."""
    mod = _load_module()
    assert mod.diff_context_verdict(inject=False) == "exit 1"         # the wrong re-pin fails
    assert mod.diff_context_verdict() == "ABORT"
    mod.MUTATE.add("diff-context-ok")
    try:
        assert mod.diff_context_verdict() == "exit 0"                   # what the belt prevents
        # ...and an abort for another reason (a stray grep error) is not the belt firing
        real = mod.Repo.raw

        def stray(self, *a, stdin=None):
            rc, out = real(self, *a, stdin=stdin)
            if "grep" in a[:5]:
                self.err = "error: something unrelated"
            return rc, out

        mod.Repo.raw = stray
        try:
            assert mod.diff_context_verdict().startswith("ABORT, but not on docs/t.md")
        finally:
            mod.Repo.raw = real
    finally:
        mod.MUTATE.discard("diff-context-ok")


def test_the_self_gate_runs_its_object_probes_rather_than_printing_them():
    """A probe's [PASS] line is only worth the probe behind it: if a damaged-object probe, the
    context-lines probe, the path-rev probe or either reflog probe stops aborting, a GREP probe
    stops firing, or the cut-off check finds this Python's `re` misreading BAD_UNIT, run_gate()
    must fail, not print the same line. (6a236a5d4 passed with the cut-off check's verdict ignored, and with the GREP
    loop's.) Each probe of a loop must be asked, once, and print its own verdict: a loop that ran
    one probe and printed [PASS] for the rest passed a check for any [FAIL] at all, and one that
    ran one probe and repeated its verdict for the rest passed 903cbf151's check for a [FAIL]
    per label. So each stubbed verdict names the probe it was asked about."""
    mod = _load_module()
    for name, bad, labels in (
            ("lost_object_verdict", "exit 0, cites-found=0", ["a damaged %s aborts the run" % n for n in mod.LOST]),
            ("diff_context_verdict", "exit 0, cites-found=0", ["a `-U0` diff that comes back with context lines"]),
            ("path_rev_verdict", "exit 0, SHIFTED=0", ["a tip named as a path in a tree"]),
            ("reflog_rev_verdict", "exit 0, SHIFTED=0", ["a tip named by an unclosed reflog date",
                                                          "a tip named by a reflog date before the log"]),
            ("bad_unit_verdict", "a cite gap of 3 x 80 dropped",
             ["this Python's re and the gate's patterns read ill-formed bytes"]),
            ("grep_case_verdict", "exit 0, SHIFTED=0, AMBIGUOUS=0", ["a %s: every citer row read whole" % n for n in mod.GREP])):
        real, asked = getattr(mod, name), []

        def stub(*a, bad=bad, asked=asked, **k):
            asked.append(a[0] if a else None)
            return "%s [asked about %s]" % (bad, a[0] if a else None)

        setattr(mod, name, stub)
        try:
            lines = []
            assert not mod.run_gate(out=lines.append), name
            failed = [l.strip() for l in lines if "[FAIL]" in l]
            probes = list(mod.LOST) if name == "lost_object_verdict" else list(mod.GREP) if (
                name == "grep_case_verdict") else [mod.REFLOG_TYPO, mod.REFLOG_EARLY] if (
                name == "reflog_rev_verdict") else [None]
            assert asked == probes, (name, asked)          # each probe of a loop asked, once
            for label, probe in zip(labels, probes):       # ...and each printing its own verdict
                assert any(l.startswith("[FAIL] " + label) and l.endswith(": %s [asked about %s]" % (bad, probe))
                           for l in failed), (name, label)
        finally:
            setattr(mod, name, real)


def test_a_file_without_a_final_newline_is_no_context_line():
    """`\\ No newline at end of file` is part of healthy -U0 output; only a line that starts
    with a space is context. A cited last line rewritten in a file with no final newline
    reads EDITED-IN-PLACE (advisory, exit 0), never a diff error."""
    import os

    mod = _load_module()
    with mod.two_trees({}, {}) as (repo, _, _t):
        trees = []
        for last in (b"row 5", b"row 5, rewritten"):
            os.makedirs(os.path.join(repo.cwd, "docs"), exist_ok=True)
            with open(os.path.join(repo.cwd, "docs", "t.md"), "wb") as fh:
                fh.write(b"row 1\nrow 2\nrow 3\nrow 4\n" + last)       # no final newline
            with open(os.path.join(repo.cwd, "docs", "c.md"), "wb") as fh:
                fh.write(b"see `docs/t.md:5`\n")
            repo.raw("add", "-A", "-f", ".")
            trees.append(repo.sh("write-tree").strip())
        b, t = trees
        diff = repo.sh("diff-tree", "-p", "-U0", b, t, "--", "docs/t.md")
        assert "No newline at end of file" in diff                     # the case is real
        res = mod.scan(repo, b, t)
    assert not res["diff_errors"], res["diff_errors"]
    assert not mod.scan_errors(res)
    assert [f.kind for f in res["pinned"]] == ["EDITED-IN-PLACE"]       # advisory: exit 0


def test_main_exit_2_when_git_diff_tree_errors():
    mod = _load_module()

    class DiffFails(mod.Repo):
        def raw(self, *a, stdin=None):
            if "diff-tree" in a:
                return 128, b""
            return super().raw(*a, stdin=stdin)

    # without the return-code check every re-pin quietly loses its base number
    assert _main_rc(mod, mod.ALL, [mod.B], repo_cls=DiffFails) == 2


# ------------------------------------------- the citer `git grep` reads every row whole
#
# Each test below fails, for the behavioural reason, on a gate without the fix it guards:
# #1081's head 7f71bc71d, unless its docstring names a later commit or a platform. Most
# build their own trees and config. Some use this gate's own tables or helpers and so cannot
# run on a gate older than those, where they fail for want of the helper: each of those names
# the commit that brought the helper in and the first where it fails for its own reason.

_VOL = ["vol line %d" % i for i in range(1, 15)]
_LONG_MAIN = ["letter line %d" % i for i in range(1, 41)]


def _shifted(files, path):
    out = dict(files)
    out[path] = ["inserted 1", "inserted 2", "inserted 3"] + files[path]
    return out


def _git_says_true(value):
    """True when git_config_bool() reads `value` as true; False when it reads it as false, or
    refuses it (git then exits on its own). Where gits differ -- INT_MIN, which git 2.53 reads and
    2.39 refuses; a `0b` prefix, which a git on glibc 2.38 or later can read and macOS's refuse --
    the reading of the git that reads it. Written apart from the gate's _git_bool()."""
    low = value.lower()
    if low in ("true", "yes", "on"):
        return True
    if low in ("false", "no", "off", ""):
        return False
    s = value.lstrip(" \t\n\v\f\r")
    negative = s[:1] == "-"
    s = s[1:] if s[:1] in ("+", "-") else s
    unit = {"k": 1 << 10, "m": 1 << 20, "g": 1 << 30}.get(s[-1:].lower(), 1) if s and s[-1:].isascii() else 1
    s = s[:-1] if unit > 1 else s
    if s[:2] in ("0x", "0X") and len(s) > 2 and all(c in "0123456789abcdefABCDEF" for c in s[2:]):
        n = int(s[2:], 16)
    elif s[:2] in ("0b", "0B") and len(s) > 2 and all(c in "01" for c in s[2:]):
        n = int(s[2:], 2)
    elif s[:1] == "0" and all(c in "01234567" for c in s):
        n = int(s, 8)
    elif s and s[0] in "123456789" and all(c in "0123456789" for c in s):
        n = int(s)
    else:
        return False
    return n != 0 and n * unit <= 2 ** 31 - (0 if negative else 1)


def _recomposing(mod, repo, placement="global"):
    """`repo` as git on macOS runs it with core.precomposeUnicode set: each command's arguments
    recomposed -- NFC, but a character NFC would change on its own (U+212B, say) kept, as git
    keeps it: a model, checked against git in
    test_the_recomposing_emulations_read_a_name_as_git_on_macos_does -- unless the call's own
    `-c` options turn the key off (the key in any case, the value as git reads a boolean
    (_git_says_true()), the last one winning); an argument that is not UTF-8, and stdin, left as
    they are. `placement` is where the key is set: "global" (~/.gitconfig), which every command
    reads before its arguments; or "repo" (the repo's own config, macOS's default), which
    rev-parse reads only after them, so there only a `-c` that turns the key on recomposes
    rev-parse's arguments. git compiles the recomposition only for macOS, so a test of a name in
    NFD run through this is armed on every platform, Linux CI included. Independent of the
    tool's own Recomposing, so such a test fails on a tool without a pin for the behavioural
    reason."""
    import unicodedata

    def composed(arg):
        parts, run = [], ""
        for c in arg:
            if unicodedata.normalize("NFC", c) == c:
                run += c
            else:
                parts += [unicodedata.normalize("NFC", run), c]
                run = ""
        return "".join(parts) + unicodedata.normalize("NFC", run)

    class Recomposing(mod.Repo):
        def raw(self, *a, stdin=None):
            pin, k = None, 0
            while k < len(a) and isinstance(a[k], str) and a[k].startswith("-"):
                if a[k] in ("-c", "-C"):
                    if a[k] == "-c":
                        key, eq, value = a[k + 1].partition("=")
                        if key.lower() == "core.precomposeunicode":
                            pin = not eq or _git_says_true(value)
                    k += 2
                else:
                    k += 1
            if pin if pin is not None else (placement == "global" or a[k:k + 1] != ("rev-parse",)):
                a = a[:k] + tuple(composed(x) if isinstance(x, str) and not re.search("[\udc80-\udcff]", x)
                                  else x for x in a[k:])
            return super().raw(*a, stdin=stdin)

    recomposing = Recomposing(cwd=repo.cwd, scrub_env=True)
    recomposing.env = dict(repo.env)
    return recomposing


def _packed_refs(repo, refs):
    """Store `refs` ({name: oid}) so that each name exists as its own bytes: straight into
    packed-refs with the files backend -- update-ref writes a loose ref file first, passing the
    name through the filesystem, and HFS+ stores that name in NFD, so two twins became one -- or
    by update-ref under reftable, which keeps no ref name in a file. The test is skipped where
    the names still do not each exist."""
    import os

    gitdir = repo.sh("rev-parse", "--absolute-git-dir").strip()
    if os.path.isdir(os.path.join(gitdir, "reftable")):
        for name, oid in refs.items():
            assert repo.raw("-c", "core.precomposeUnicode=false", "-c", "core.hooksPath=/dev/null",
                            "update-ref", name, oid)[0] == 0, repo.err
    else:
        packed = os.path.join(gitdir, "packed-refs")
        assert not os.path.exists(packed), "the fixture packed refs of its own"
        rows = sorted((name.encode(), oid.encode()) for name, oid in refs.items())
        with open(packed, "wb") as fh:
            fh.write(b"# pack-refs with: peeled fully-peeled sorted \n"
                     + b"".join(b"%s %s\n" % (oid, name) for name, oid in rows))
    rc, out = repo.raw("-c", "core.precomposeUnicode=false", "for-each-ref", "--format=%(refname)")
    assert rc == 0, repo.err
    missing = [ascii(n) for n in refs if n.encode() not in out.split(b"\n")]
    if missing:
        raise unittest.SkipTest("this ref store keeps no ref named %s as its own bytes" % ", ".join(missing))


def _no_system_config(home):
    """git env entries that shut out the system gitconfig, and a planted one that would turn
    core.precomposeUnicode on if they did not: set there, the key recomposes rev-parse's
    arguments too, and a test of the key in the repo's own config alone tests something else."""
    import os

    planted = os.path.join(home, "system-gitconfig")
    with open(planted, "w") as fh:
        fh.write("[core]\n\tprecomposeUnicode = true\n")
    return dict(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_SYSTEM=planted)


def _run_seeing_texts(mod, repo, b, t):
    """main()'s exit code and stdout, plus every (citer, text) the scan of `repo` -- not the
    self-gate's fixture scans before it -- read a cite from."""
    import contextlib
    import io

    seen, real_scan, real_addr = [], mod.scan, mod.addressees

    def spy(m, leaf, src, text, *a):
        seen.append((src, text))
        return real_addr(m, leaf, src, text, *a)

    def scan(r, *a, **k):
        if r is not repo:
            return real_scan(r, *a, **k)
        mod.addressees = spy
        try:
            return real_scan(r, *a, **k)
        finally:
            mod.addressees = real_addr

    buf = io.StringIO()
    mod.scan = scan
    try:
        with contextlib.redirect_stdout(buf):
            rc = mod.main(b, t, repo=repo)
    finally:
        mod.scan = real_scan
    return rc, buf.getvalue(), seen


def _bare_minimum_config(repo):
    """Rewrite the repo's own config to what git needs to read the repo -- its format
    version and extensions (a SHA-256 repo cannot lose `objectformat`) -- and return what
    `config --list` shows then."""
    import os

    version = repo.sh("config", "--local", "core.repositoryformatversion").strip() or "0"
    ext = [l.split(" ", 1) for l in repo.sh("config", "--local", "--get-regexp", r"^extensions\.").splitlines()]
    text = "[core]\n\trepositoryformatversion = %s\n\tbare = false\n" % version
    keep = ["core.repositoryformatversion=" + version, "core.bare=false"]
    for key, value in ext:
        text += "[extensions]\n\t%s = %s\n" % (key.split(".", 1)[1], value)
        keep.append("%s=%s" % (key, value))
    with open(os.path.join(repo.cwd, ".git", "config"), "w") as fh:
        fh.write(text)
    return keep


def test_citer_grep_reads_through_hostile_grep_and_colour_config():
    """One key at a time, as the ONLY config git sees: an empty HOME, no system config, and a
    repo config rewritten to the bare minimum (so `color.ui` is not outranked by a
    `color.grep` from anywhere). Pre-fix: colour wrapped the line number in ANSI codes and
    `int()` raised (exit 2); `grep.column` prefixed every text with `<col>:`; and
    `diff.default.binary` made -I skip every file, the citer too (exit 0)."""
    import shutil
    import tempfile

    line = "vol frontmatter, `docs/vol/main.tex:5`"
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": [line]}
    home = tempfile.mkdtemp(prefix="inbound-cite-home-")
    try:
        # (`grep.lineNumber = false` is git's own default: as the only config it changes nothing.
        # HOSTILE's entry is pinned by test_every_grep_rule_holds_under_a_hostile_global_config.)
        for key, value in (("color.ui", "always"), ("color.grep", "always"), ("grep.column", "true"),
                           ("diff.default.binary", "true")):
            with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
                repo.env.update(HOME=home, XDG_CONFIG_HOME=home, GIT_CONFIG_NOSYSTEM="1")
                keep = _bare_minimum_config(repo)
                assert repo.raw("config", key, value)[0] == 0
                assert repo.sh("config", "--list").split() == keep + ["%s=%s" % (key.lower(), value)]
                rc, out, seen = _run_seeing_texts(mod, repo, b, t)
            assert rc == 1, (key, out)
            assert seen == [("docs/citers.md", line)], (key, seen)
    finally:
        shutil.rmtree(home, ignore_errors=True)


def test_citer_grep_under_hostile_global_config():
    """Pre-fix, `color.ui = always` in ~/.gitconfig broke both the gate and --selftest (exit 2);
    in GIT_CONFIG_* env alone it broke the gate run while --selftest passed, because the
    fixtures scrub every GIT_* variable. The repo under test keeps only its format version
    (and extensions), so ~/.gitconfig or the env is all git sees. The self-gate's fixtures now carry
    HOSTILE in their own config, which outranks ~/.gitconfig -- what --selftest shows here is
    that it runs at all; the column and colour READING is test_..._hostile_grep_and_colour_config."""
    import os
    import shutil
    import tempfile

    line = "vol frontmatter, `docs/vol/main.tex:5`"
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": [line]}
    home = tempfile.mkdtemp(prefix="inbound-cite-home-")
    try:
        # (no `grep.lineNumber = false`: it is git's own default, and HOSTILE's entry is pinned by
        # test_every_grep_rule_holds_under_a_hostile_global_config)
        with open(os.path.join(home, ".gitconfig"), "w") as fh:
            fh.write("[color]\n\tui = always\n[grep]\n\tcolumn = true\n")
        env = _git_free_env(HOME=home, XDG_CONFIG_HOME=home, GIT_CONFIG_NOSYSTEM="1")
        selftest = subprocess.run([sys.executable, str(_TOOL), "--selftest"], capture_output=True,
                                  text=True, env=env)
        with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
            _bare_minimum_config(repo)
            run = subprocess.run([sys.executable, str(_TOOL), b, t], capture_output=True, text=True,
                                 cwd=repo.cwd, env=env)
            env_cfg = subprocess.run(
                [sys.executable, str(_TOOL), b, t], capture_output=True, text=True, cwd=repo.cwd,
                env=_git_free_env(HOME=home + "/none", XDG_CONFIG_HOME=home + "/none",
                                  GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_COUNT="1",
                                  GIT_CONFIG_KEY_0="color.ui", GIT_CONFIG_VALUE_0="always"))
    finally:
        shutil.rmtree(home, ignore_errors=True)
    assert selftest.returncode == 0, selftest.stdout + selftest.stderr
    assert run.returncode == 1 and "[SHIFTED]" in run.stdout, run.stdout + run.stderr
    assert env_cfg.returncode == 1 and "[SHIFTED]" in env_cfg.stdout, env_cfg.stdout + env_cfg.stderr


def test_citer_path_holding_a_colon_is_read():
    """Pre-fix: `split(':', 3)` cut `docs/a:b.md` at its colon and `int('b.md')` raised."""
    line = "see `docs/vol/main.tex:5`"
    for citer, want in (("docs/ab.md", 1), ("docs/a:b.md", 1)):
        files = {"docs/vol/main.tex": _VOL, citer: [line]}
        with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
            rc, out, seen = _run_seeing_texts(mod, repo, b, t)
        assert rc == want and seen == [(citer, line)], (citer, rc, seen, out)


def test_non_ascii_citer_path_keeps_its_link_pin():
    """A link resolves against the CITING file's directory. Pre-fix the non-ASCII citer came
    back C-quoted (`"docs/vol/not\\303\\251s.md"`), the link resolved to no file, and the cite
    fell to an ambiguous bare name: exit 0 where the ASCII control exits 1."""
    link = "frontmatter: [the abstract](main.tex):11"
    for citer in ("docs/vol/notes.md", "docs/vol/not\u00e9s.md"):
        files = {"docs/vol/main.tex": _VOL, "papers/main.tex": _LONG_MAIN, citer: [link]}
        with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
            assert repo.raw("config", "core.quotePath", "true")[0] == 0     # git's default
            rc, out, seen = _run_seeing_texts(mod, repo, b, t)
        assert rc == 1 and "pinned by: link target" in out, (citer, out)
        assert seen == [(citer, link)], seen


def test_changed_file_whose_name_starts_with_a_dash():
    """Pre-fix `git grep -nIF -notes.md` read the leaf as options: exit 129, gate exit 2. (A leaf
    that is a whole option, such as `-q`, was worse: git took it as --quiet and printed
    nothing, a clean exit 0.)"""
    rows = ["row %d" % i for i in range(1, 15)]
    for leaf in ("notes.md", "-notes.md", "-q"):
        files = {"docs/" + leaf: rows, "docs/c.md": ["see `docs/%s:5`" % leaf]}
        with _two_trees(files, _shifted(files, "docs/" + leaf)) as (mod, repo, b, t):
            rc, out, _ = _run_seeing_texts(mod, repo, b, t)
        assert rc == 1 and "[SHIFTED]" in out, (leaf, out)


def test_a_checked_out_submodule_is_not_read_as_citers():
    """`submodule.recurse = true` sends git grep into a checked-out submodule; pre-fix its own
    notes.md, citing its own `docs/vol/main.tex:5`, read as a citer HERE: a false SHIFTED,
    exit 1, though no file of this repo cites the changed file. Built with commit-tree under a
    fixed identity, unsigned -- no `git commit`, no `git submodule add`."""
    import os

    files = {"docs/vol/main.tex": _VOL, "README.md": ["readme"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        sub = mod.Repo(cwd=os.path.join(repo.cwd, "sibling"), scrub_env=True)
        sub.env.update(GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@invalid", GIT_COMMITTER_NAME="t",
                       GIT_COMMITTER_EMAIL="t@invalid")
        os.makedirs(sub.cwd)
        with open(os.path.join(sub.cwd, "notes.md"), "w") as fh:
            fh.write("its own `docs/vol/main.tex:5` says so\n")
        modules = '[submodule "sibling"]\n\tpath = sibling\n\turl = ./sibling\n'
        with open(os.path.join(repo.cwd, ".gitmodules"), "w") as fh:
            fh.write(modules)
        assert sub.raw("init", "-q", "--template=")[0] == 0 and sub.raw("add", "-A", "-f")[0] == 0
        commit = sub.sh("commit-tree", "--no-gpg-sign", "-m", "s", sub.sh("write-tree").strip()).strip()
        blob = repo.raw("hash-object", "-w", "--stdin", stdin=modules.encode())[1].decode().strip()
        for args in (("config", "submodule.sibling.url", "./sibling"), ("config", "submodule.sibling.active", "true"),
                     ("config", "submodule.recurse", "true"),
                     ("read-tree", "--no-recurse-submodules", t),
                     ("update-index", "--add", "--cacheinfo", "100644,%s,.gitmodules" % blob,
                      "--cacheinfo", "160000,%s,sibling" % commit)):
            assert repo.raw(*args)[0] == 0, (args, repo.err)
        tip = repo.sh("write-tree").strip()
        assert "sibling/notes.md" in repo.sh("grep", "--recurse-submodules", "-F", "-e", "main.tex", tip, "--")
        rc, out, seen = _run_seeing_texts(mod, repo, b, tip)
    assert rc == 0 and not seen and "sibling/notes.md" not in out, (rc, seen, out)


def test_tip_named_by_a_ref_git_echoes_in_another_form():
    """git grep prefixes each row with the rev as it ECHOES it, and on macOS
    (core.precomposeUnicode) a ref typed in NFD comes back in NFC: b6417a9db's prefix check
    (c8c63be19 before the rebase) then aborted (exit 2) where 7f71bc71d exits 1 -- this guards
    that regression, so with the files ref backend it passes at 7f71bc71d and fails at b6417a9db
    on macOS. Rows are now read against the tip's tree ID, and every git call is handed the one
    object resolve() reads the name as, so no call reads the name again. Where git echoes the
    name as typed (Linux), this passes either way. Under reftable with core.precomposeUnicode
    set in ~/.gitconfig, 28d2a1ad8, 239a44a74 and 7f71bc71d aborted here (exit 2): one call read
    the NFD name as typed (28d2a1ad8: the pinned `git diff-tree`; 239a44a74 and 7f71bc71d: the
    cat-file request), and no ref holds it so. Skipped if the name resolves neither recomposed
    nor as typed."""
    nfd = "cafe\u0301"
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        assert repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", "refs/tags/" + nfd, t)[0] == 0, repo.err
        if all(repo.raw("-c", "core.precomposeUnicode=" + v, "rev-parse", "--verify", "--quiet",
                        nfd + "^{tree}")[0] != 0 for v in ("true", "false")):
            raise unittest.SkipTest("the NFD ref name resolves neither way here")
        rc, out, _ = _run_seeing_texts(mod, repo, b, nfd)
    assert rc == 1 and "[SHIFTED]" in out, out


def test_a_tip_name_that_means_two_commits_is_refused():
    """Two refs whose names differ only in normalization, one in NFC and one in NFD, can coexist
    packed, and on macOS a tip typed in NFD then means one commit to the git calls that
    recompose it and the other to those that do not -- which calls, depending on where
    core.precomposeUnicode is set: in the repo's own config (macOS's default) rev-parse reads
    the name as typed and every other command recomposes it; in ~/.gitconfig every command
    recomposes it. On real macOS 28d2a1ad8 read the changed list from one and the citer grep
    from the other: in the default config a clean exit 0 where the NFC tip exits 1. The name is
    read both ways and refused, exit 2, with the key in either place. A name typed in NFD for a
    packed ref stored in NFC alone means that ref, and the run reaches its verdict, where
    28d2a1ad8 aborted (exit 2): its liveness read the name as typed, or its pinned `git
    diff-tree` did. Each arm runs through a git that recomposes as macOS does with the key in
    that place (_recomposing), so it is armed on every platform -- a resolve() whose recomposed
    reading leans on the config instead of its own `-c` passes the ~/.gitconfig arm and fails
    the repo-config arm -- and on macOS through the real git too (one linked against macOS's own
    libiconv, as Apple's git and GitHub Desktop's are: git recomposes through its UTF-8-MAC, and a
    git built against another libiconv may recompose otherwise; no such git has been tried). The
    self-gate is stubbed.
    Fails at 28d2a1ad8 and 239a44a74, which with the key in the repo's config read the changed
    list (`git diff`) and the tree listing (`ls-tree`) from the NFC twin and the citer grep's tree
    (`rev-parse <tip>^{tree}`) from the NFD ref, and on that mutant of this head, which reads the
    name as the NFD ref alone: each prints a clean exit 0. The twins go straight into packed-refs
    (_packed_refs(): on HFS+ a loose ref is stored in NFD, and they were one), and the system
    gitconfig is shut out (_no_system_config(): one that set the key turned the repo arm into the
    ~/.gitconfig arm, and the mutant passed)."""
    import os
    import shutil
    import tempfile

    nfc, nfd = "refs/tags/rel-caf\u00e9", "refs/tags/rel-cafe\u0301"
    plain = {"docs/vol/main.tex": _VOL}
    files = dict(plain, **{"docs/citers.md": ["see `docs/vol/main.tex:5`"]})
    gits = [("emulated", _recomposing)]
    if sys.platform == "darwin":
        gits.append(("real", lambda mod, repo, placement: repo))
    home = tempfile.mkdtemp(prefix="inbound-cite-home-")
    saved = dict(os.environ)
    try:
        for config, placement in (("", "repo"), ("[core]\n\tprecomposeUnicode = true\n", "global")):
            with open(os.path.join(home, ".gitconfig"), "w") as fh:
                fh.write(config)
            os.environ.update(HOME=home, XDG_CONFIG_HOME=home)
            for how, git in gits:
                arm = (how, placement)
                with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
                    repo.env.update(_no_system_config(home))
                    mod.run_gate = lambda out=print: True
                    other = mod._write_tree(repo, repo.cwd, plain)    # no citer: its grep finds nothing
                    _packed_refs(repo, {nfc: t, nfd: other})
                    rc, out, _ = _run_seeing_texts(mod, git(mod, repo, placement), b, nfd)
                    assert rc == 2 and "tip rev `%s` names two objects" % mod._shown(nfd) in out, (arm, rc, out)
                    rc, out, _ = _run_seeing_texts(mod, git(mod, repo, placement), b, nfc)
                    assert rc == 1 and "[SHIFTED]" in out, (arm, rc, out)
                with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
                    repo.env.update(_no_system_config(home))
                    mod.run_gate = lambda out=print: True
                    _packed_refs(repo, {nfc: t})
                    rc, out, _ = _run_seeing_texts(mod, git(mod, repo, placement), b, nfd)
                    assert rc == 1 and "[SHIFTED]" in out, (arm, rc, out)
    finally:
        os.environ.clear()
        os.environ.update(saved)
        shutil.rmtree(home, ignore_errors=True)


def test_a_name_whose_two_readings_peel_to_one_object_runs():
    """resolve() compares a name's two readings once each is peeled. Here a tag in NFC is an
    annotated tag of the tip, and its NFD twin names the tip itself: read recomposed and as typed,
    the tip typed in NFD is two objects that peel to one, and the run reaches its verdict. Compared
    before peeling, it would be refused as naming two objects -- a run 4d0bd75ff, which peeled in
    the same call, let through. Run through a git that recomposes as macOS does (_recomposing),
    so armed on every platform; the self-gate is stubbed."""
    nfc, nfd = "refs/tags/rel-caf\u00e9", "refs/tags/rel-cafe\u0301"
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        repo.env.update(mod.FIXTURE_IDENTITY)
        rc, out = repo.raw("-c", "core.hooksPath=/dev/null", "tag", "--no-sign", "-a", "-m", "the tip", "annotated", t)
        assert rc == 0, repo.err
        tag = repo.sh("rev-parse", "--verify", "refs/tags/annotated").strip()
        assert tag != t and repo.sh("cat-file", "-t", tag).strip() == "tag", tag
        _packed_refs(repo, {nfc: tag, nfd: t})
        mod.run_gate = lambda out=print: True
        rc, out, _ = _run_seeing_texts(mod, _recomposing(mod, repo, "global"), b, nfd)
    assert rc == 1 and "[SHIFTED]" in out and "names two objects" not in out, out


def test_the_recomposing_emulations_read_a_name_as_git_on_macos_does():
    """Both emulations of git's argument recomposition -- the gate's Recomposing, which the GREP
    probes run through, and this file's _recomposing -- against what git 2.39.5 and 2.53.0 on
    macOS do (and on macOS, the real git as well, which these rows take to be linked against
    macOS's own libiconv, as Apple's git and GitHub Desktop's are: git recomposes through its
    UTF-8-MAC, and a git built against another may not): a pin read as git reads it (the key in any
    case, `no`, the last `-c` winning); each character git keeps though NFC would change it
    (U+212B, U+2126, U+212A, U+F900, U+0958); Hangul jamo composed; and rev-parse's arguments
    recomposed with the key in ~/.gitconfig but not with it in the repo's own config alone. Each
    row reads a packed ref by another spelling: found when the call recomposed it. Rows are named
    here by what they hold, not by number. 6a236a5d4's gate emulation missed the `=false` pin
    written `core.precomposeunicode`, the `=no` pin, and the kept characters U+212B, U+2126,
    U+212A, U+F900 and U+0958; this file's missed those and the key in the repo's config with no
    pin as well. The gate's models ~/.gitconfig, so it skips that last row. The refs go straight
    into packed-refs, which HFS+ cannot fold, and the system gitconfig is shut out: one that set
    the key recomposed rev-parse's arguments in that row (both through _packed_refs() and
    _no_system_config(); with a system gitconfig setting the key, 903cbf151 failed that row). A
    letter with two marks is left out: git does not recompose it as NFC does, and both models do
    (_composed()'s docstring)."""
    import os
    import shutil
    import tempfile

    q, e_acute, e_nfd = "refs/t/q", chr(0xE9), "e" + chr(0x301)
    rows = [  # stored, typed, the call's own -c, the key's place, found
        (q + e_acute, q + e_nfd, ("-c", "core.precomposeUnicode=false"), "repo", False),
        (q + e_acute, q + e_nfd, ("-c", "core.precomposeunicode=false"), "repo", False),
        (q + e_acute, q + e_nfd, ("-c", "core.precomposeUnicode=no"), "repo", False),
        (q + e_acute, q + e_nfd, ("-c", "core.precomposeUnicode=false", "-c", "core.precomposeUnicode=true"), "repo", True),
        (q + chr(0xC5), q + chr(0x212B), ("-c", "core.precomposeUnicode=true"), "repo", False),
        (q + chr(0x3A9), q + chr(0x2126), ("-c", "core.precomposeUnicode=true"), "repo", False),
        (q + "K", q + chr(0x212A), ("-c", "core.precomposeUnicode=true"), "repo", False),
        (q + chr(0x8C48), q + chr(0xF900), ("-c", "core.precomposeUnicode=true"), "repo", False),
        (q + chr(0x915) + chr(0x93C), q + chr(0x958), ("-c", "core.precomposeUnicode=true"), "repo", False),
        (q + chr(0xAC00), q + chr(0x1100) + chr(0x1161), ("-c", "core.precomposeUnicode=true"), "repo", True),
        (q + e_acute, q + e_nfd, (), "global", True),
        (q + e_acute, q + e_nfd, (), "repo", False),
    ]
    home = tempfile.mkdtemp(prefix="inbound-cite-home-")
    try:
        with _two_trees({"docs/a.md": ["a"]}, {"docs/a.md": ["b"]}) as (mod, repo, b, t):
            _packed_refs(repo, {stored: t for stored, *_ in rows})
            for k, (stored, typed, pins, placement, found) in enumerate(rows, 1):
                with open(os.path.join(home, ".gitconfig"), "w") as fh:
                    fh.write("[core]\n\tprecomposeUnicode = true\n" if placement == "global" else "")
                gits = [("this file's", _recomposing(mod, repo, placement))]
                if placement == "global" or pins:
                    gits.append(("the gate's", mod.Recomposing.over(repo)))
                if sys.platform == "darwin":
                    gits.append(("the real git", repo))
                for how, git in gits:
                    git.env.update(HOME=home, XDG_CONFIG_HOME=home, **_no_system_config(home))
                    got = git.raw(*pins, "rev-parse", "--verify", "--quiet", typed)[0] == 0
                    assert got == found, (k, how, ascii(typed), pins, placement)
    finally:
        shutil.rmtree(home, ignore_errors=True)


def test_the_pin_readers_read_a_boolean_as_git_does():
    """_recomposing() and the gate's Recomposing read a call's own `-c core.precomposeUnicode=<v>`
    to know whether git recomposes its arguments. Both read <v> as git_config_bool() does --
    git's text booleans, and integers as strtoimax() reads them (`0x1F`, `1k`, `1g`, `+1`, ` 1`,
    `\v1`, `010`, `017777777777`), within an int -- and a value git refuses as not on, without
    raising: 903cbf151's readers took `0x1` and `1k` as not on, and raised ValueError on `--1` and
    `\u00b2`. Each value is checked against this git's own reading of a boolean (`git config
    --type=bool`, through a key of the test's own, which no pin of core.precomposeUnicode can
    change), on every platform; and a `-c` with no `=` is on. Where gits differ the readers take
    the reading of the git that reads the value (the other exits), checked against this git only
    where it reads it: INT_MIN (`-2147483648`, `-2g`, `-0x80000000`), which git 2.53 reads as
    true and 2.39 refuses, and a `0b` prefix, which a git built on glibc 2.38 or later can read
    (C23's strtoimax()) and macOS's gits refuse. Fails at 903cbf151; at 4d0bd75ff on the INT_MIN
    and `0b` readings, and on `1\u212a` (the test's own reader took the Kelvin sign for `k`)."""
    mod = _load_module()
    values = ["true", "TRUE", "yes", "On", "false", "no", "off", "", "0", "1", "-1", "0x1", "0x0", "1k", "0k",
              "+1", " 1", "\t1", "\n1", "\v1", "\f1", "\r1", "1 ", "--1", "\u00b2", "2147483647", "2147483648",
              "0x80000000", "0x1F", "0XAB", "1g", "2g", "010", "017777777777", "020000000000", "08", "0x", "k",
              "abc", "1K", "1\u212a", "1m", "00", "0X1f", "-2147483647", "-2097153k", "0b", "0b2"]
    split = {"-2147483648": True, "-2097152k": True, "-2g": True, "-0x80000000": True,
             "0b1": True, "0B1": True, "0b1k": True, "0b0": False}
    readings = []
    with mod.fixture_repo([], []) as (repo, _, _t):
        for v in values + list(split):
            rc, out = repo.raw("-c", "inbound.flag=" + v, "config", "--type=bool", "--get", "inbound.flag")
            assert rc == 0 and out.strip() in (b"true", b"false") or rc != 0 and not out.strip(), (ascii(v), rc, out)
            readings.append((v, rc, rc == 0 and out.strip() == b"true"))
    for v, rc, on in readings:
        if v in split:
            assert rc != 0 or on == split[v], (ascii(v), "this git reads it otherwise")
            on, rc = split[v], 0
        assert _git_says_true(v) == on, (ascii(v), rc)
        assert mod._pinned(("-c", "core.precomposeUnicode=" + v, "rev-parse"))[0] == on, ascii(v)
        assert mod._git_bool(v) == (on if rc == 0 else None), (ascii(v), rc, mod._git_bool(v))
    assert mod._pinned(("-c", "core.precomposeUnicode", "rev-parse"))[0] is True


def test_main_reads_each_rev_name_once():
    """main() reads each rev name once -- in scan()'s resolve(), one reading for an ASCII name,
    the name as typed, its ID then peeled in a call that names the ID -- and hands every other git
    call the object it read. e6f690dd7 also resolved both names in
    liveness(), with the self-gate (15-25 s) between that read and the scan's: a ref that moved
    in between was vouched for as one object and scanned as another. The self-gate is stubbed
    here, both revs are named by refs, and every git call of the run that names either is
    recorded. Fails at e6f690dd7 (four readings of each name: two in liveness(), two in scan()),
    and on a scan that reads the base name a second time (6a236a5d4's version recorded the tip
    alone). And each rev's tree is read once, scan()'s check of the tip's feeding the citer grep:
    fails at 6a236a5d4, whose grep_rev() read the tip's tree again (that mutant of this head takes
    1164 git processes per self-gate, where the head takes 1123)."""
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    refs = ("refs/fixture/counted-base", "refs/fixture/counted-tip")
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        for ref, oid in zip(refs, (b, t)):
            assert repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", ref, oid)[0] == 0, repo.err
        named, trees = [], []

        class Recording(mod.Repo):
            def raw(self, *a, stdin=None):
                if any(any(isinstance(x, str) and r in x for x in a) or r.encode() in (stdin or b"") for r in refs):
                    named.append(a)
                trees.extend(x for x in a if isinstance(x, str) and x.endswith("^{tree}"))
                return super().raw(*a, stdin=stdin)

        recording = Recording(cwd=repo.cwd, scrub_env=True)
        recording.env = dict(repo.env)
        mod.run_gate = lambda out=print: True
        rc, out, _ = _run_seeing_texts(mod, recording, *refs)
    assert rc == 1 and "[SHIFTED]" in out, out
    assert named == [("-c", "core.precomposeUnicode=false", "-c", "core.warnAmbiguousRefs=true", "rev-parse",
                      "--verify", "--end-of-options", ref)
                     for ref in refs], named
    assert trees == [b + "^{tree}", t + "^{tree}"], trees


def test_a_rev_name_that_is_not_ascii_is_read_recomposed_and_as_typed():
    """resolve() reads a name that is not ASCII twice, each reading carrying its own `-c`: with
    core.precomposeUnicode=true, recomposed, and with =false, as typed. A recomposed reading that
    leaned on the config instead would read the name as typed wherever the key sits in the
    repo's own config -- macOS's default, which rev-parse reads only after its arguments -- and
    a name meaning two objects would pass as one. Every git call of the run that names the ref is
    recorded, the self-gate stubbed. Fails at e6f690dd7 (four readings: liveness's two as well),
    and on a resolve() whose recomposed reading carries no `-c`."""
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    ref = "refs/fixture/cafe\u0301"
    off = ("-c", "core.precomposeUnicode=false", "-c", "core.hooksPath=/dev/null")
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        for args in (("update-ref", ref, t), ("pack-refs", "--all")):
            assert repo.raw(*off, *args)[0] == 0, (args, repo.err)
        named = []

        class Recording(mod.Repo):
            def raw(self, *a, stdin=None):
                if any(isinstance(x, str) and ref in x for x in a) or ref.encode() in (stdin or b""):
                    named.append(a)
                return super().raw(*a, stdin=stdin)

        recording = Recording(cwd=repo.cwd, scrub_env=True)
        recording.env = dict(repo.env)
        mod.run_gate = lambda out=print: True
        rc, out, _ = _run_seeing_texts(mod, recording, b, ref)
    assert rc == 1 and "[SHIFTED]" in out, out
    assert named == [("-c", "core.precomposeUnicode=" + v, "-c", "core.warnAmbiguousRefs=true", "rev-parse",
                      "--verify", "--end-of-options", ref)
                     for v in ("true", "false")], named


def test_a_rev_git_reads_as_a_path_must_read_as_a_commit():
    """git reads a name whole first and, only where it cannot, takes the text after a `:` as a
    path in a tree or the index -- where it splits is git's own, and changed in 2.49. Any name
    holding a `:` must read as a commit: a directory (`<rev>:<dir>`, as tip and as base), a file or
    an index entry (`:<path>`, `:0:<path>`) is refused, saying what git read; a name git reads whole
    as a commit runs as that commit -- a message search, `:/<text>`, and searches from one rev whose
    text holds a `}` before a `:` (`<rev>^{/ti(p|})?:?}`, which 4d0bd75ff refused by its syntax) or
    braces of its own (`<rev>^{/b{1}eta: the}`). With a ref named `}` or `x}y`, legal names, `}:x`
    and `x}y:x` are paths to the directory `x`, refused. And with a ref named `foo{bar`,
    `foo{bar:docs` is the directory `docs` to git 2.49 and later, which open a brace only at `@{`
    and `^{` -- refused, naming the tree -- and no name git 2.39 can read (refused, with git's
    reason): 568cd4e90, whose brace counter followed 2.39's split, scanned the directory as the tip
    on git 2.53, a clean exit 0. Asked with `^{}`, as resolve() asked until 4d0bd75ff, `<rev>:x`
    named a directory `x^{}` (round 9), and on macOS `:/alpha|beta` named the newest commit
    matching `alpha` alone; as typed, git reads both searches here as the beta commit. A failing
    name whose colon sits inside braces gets git's reason alone. A describe-shaped `x:y-g<hex>`,
    which git 2.39 reads whole and 2.53 does not, is left out. The self-gate is stubbed. Fails at
    4d0bd75ff (the searches and `<rev>^{/ti(p|})?:?}` are refused there; `<rev>^{/b{1}eta: the}`
    runs) and, on git 2.49 and later, at 568cd4e90 (`foo{bar:docs`, a clean)."""
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    tip_files = dict(_shifted(files, "docs/vol/main.tex"), **{"x/note.md": ["a file of its own"]})
    with _two_trees(files, tip_files) as (mod, repo, b, t):
        ident = ("-c", "user.name=fixture", "-c", "user.email=fixture@invalid", "-c", "core.hooksPath=/dev/null")

        def commit(message, tree, day, *parents):
            when = "2026-01-%02dT00:00:00Z" % day
            repo.env.update(GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when)
            rc, out = repo.raw(*ident, "commit-tree", "--no-gpg-sign", *[x for p in parents for x in ("-p", p)],
                               "-m", message, tree)
            assert rc == 0, repo.err
            return out.decode().strip()

        alpha = commit("alpha: the base", b, 1)
        beta = commit("beta: the tip", t, 2, alpha)
        gamma = commit("gamma zzz", b, 3, alpha)
        _packed_refs(repo, {"refs/fixture/beta": beta, "refs/fixture/gamma": gamma, "refs/heads/}": beta,
                            "refs/heads/x}y": beta, "refs/heads/foo{bar": beta})
        for search in (":/alpha|beta", ":/!-zzz"):                  # git's own reading: beta
            assert repo.sh("rev-parse", "--verify", search).strip() == beta, search
        mod.run_gate = lambda out=print: True
        for which, name, kind in (("tip", t + ":x", "tree"), ("tip", beta + ":docs", "tree"),
                                  ("tip", ":docs/citers.md", "blob"), ("tip", ":0:docs/citers.md", "blob"),
                                  ("tip", "}:x", "tree"), ("tip", "x}y:x", "tree"),
                                  ("base", alpha + ":docs", "tree"), ("base", "}:x", "tree")):
            rc, out, _ = _run_seeing_texts(mod, repo, *((name, beta) if which == "base" else (alpha, name)))
            assert rc == 2 and "%s rev `%s` names a %s, not a commit" % (which, name, kind) in out, (name, rc, out)
        for tip in (":/alpha|beta", ":/!-zzz", ":/beta: the tip", beta + "^{/ti(p|})?:?}", beta + "^{/b{1}eta: the}"):
            rc, out, _ = _run_seeing_texts(mod, repo, alpha, tip)
            assert rc == 1 and "[SHIFTED]" in out, (tip, rc, out)
        rc, out, _ = _run_seeing_texts(mod, repo, ":/alpha|beta", beta)
        assert rc == 0 and "no changed files" in out, out
        rc, out, _ = _run_seeing_texts(mod, repo, alpha, beta + "^{/no such: text}")
        assert rc == 2 and "does not name one object" in out and "not a commit" not in out, out
        # `foo{bar:docs`: the directory to git 2.49 and later, no name to git 2.39; refused by both
        rc, out = repo.raw("rev-parse", "--verify", "--quiet", "foo{bar:docs")
        assert rc != 0 or out.decode().strip() == repo.sh("rev-parse", beta + ":docs").strip(), (rc, out)
        rc, out, _ = _run_seeing_texts(mod, repo, alpha, "foo{bar:docs")
        assert rc == 2 and ("tip rev `foo{bar:docs` names a tree, not a commit" in out
                            or "tip rev `foo{bar:docs` does not name one object git can read" in out), out


def test_the_path_rule_flags_every_name_holding_a_colon():
    """_path_or_search() asks for a commit wherever git may read a name as a path or a search: any
    name holding a `:`, since no ref name can hold one. 568cd4e90 counted braces as git 2.39 splits
    a name -- every `{`, and a `}` only inside one -- but git 2.49 and later count only the braces
    of `@{` and `^{`, so `foo{bar:docs`, a path to them, was no path to the counter, and its subtree
    was scanned. A table, git-free, so that a rule tied to either git's brace syntax fails here on
    every platform: `foo{bar:docs`, `}:x` and every colon inside braces are flagged; a name with no
    colon is not. And _relative_path() refuses a `:` followed by `./` or `../`, and nothing else --
    save in a `:/<text>` search, which git reads as a search whatever its text holds (9b15eb208
    refused `:/path:./configure`). Fails at 568cd4e90 (`foo{bar:docs` and the colons inside braces),
    and at 9b15eb208 (the searches)."""
    mod = _load_module()
    rows = {"foo{bar:docs": True, "}:x": True, "x}y:x": True, "HEAD^{/a{2}}:x": True, ":/x": True, "HEAD:x": True,
            ":0:x": True, "HEAD^{/fix{1}: two}": True, "HEAD^{/fix: two}": True, "HEAD@{2026-01-01 10:00}": True,
            "HEAD@{1:2": True, "HEAD": False, "a/b-c": False, "HEAD@{1": False, "foo{bar": False,
            "HEAD~2^{/x}": False}
    got = {name: mod._path_or_search(name) for name in rows}
    assert got == rows, {name: v for name, v in got.items() if v != rows[name]}
    relative = {"HEAD:./x": True, ":./x": True, ":0:../x": True, "HEAD:../a/b": True, "HEAD^{/a:./b}": True,
                "HEAD:.x": False, ":/./x": False, "HEAD:x/./y": False, "HEAD:.": False, "./x": False, "HEAD": False,
                ":/path:./configure": False, ":/a:../b": False}
    got = {name: mod._relative_path(name) for name in relative}
    assert got == relative, {name: v for name, v in got.items() if v != relative[name]}


def test_a_path_relative_to_the_current_directory_is_refused():
    """git reads `<rev>:./<path>` and `:./<path>` from the directory it runs in, and this gate runs
    git at the top of the work tree. Run from a subdirectory `d`, `<rev>:./sub` named `d/sub` to the
    user and the top's `sub` to the gate; where both are submodule commits this repository holds,
    568cd4e90 scanned the top's -- here the base itself: `no changed files`, a clean exit 0, where
    `d/sub`, the tip, fires. Such a name is refused now, before any reading, from the subdirectory
    and from the top alike. The gate runs in a child from `d`, as a user would run it, with the
    self-gate stubbed. Fails at 568cd4e90."""
    import os

    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        ident = ("-c", "user.name=fixture", "-c", "user.email=fixture@invalid", "-c", "core.hooksPath=/dev/null")

        def commit(tree):
            rc, out = repo.raw(*ident, "commit-tree", "--no-gpg-sign", "-m", "fixture", tree)
            assert rc == 0, repo.err
            return out.decode().strip()

        c0, c1 = commit(b), commit(t)
        for oid, path in ((c0, "sub"), (c1, "d/sub")):
            assert repo.raw("update-index", "--add", "--cacheinfo", "160000,%s,%s" % (oid, path))[0] == 0, repo.err
        held = commit(repo.sh("write-tree").strip())
        os.makedirs(os.path.join(repo.cwd, "d"), exist_ok=True)
        for name in (held + ":./sub", ":./sub"):          # git's own reading from d: d/sub, the tip's commit
            assert repo.sh("-C", "d", "rev-parse", "--verify", name).strip() == c1, name
            assert repo.sh("rev-parse", "--verify", name).strip() == c0, name      # ...and from the top: sub
        child = ("import importlib.util, sys\n"
                 "spec = importlib.util.spec_from_file_location('gate', sys.argv[1])\n"
                 "mod = importlib.util.module_from_spec(spec)\n"
                 "spec.loader.exec_module(mod)\n"
                 "mod.run_gate = lambda out=print: True\n"
                 "sys.exit(mod.main(sys.argv[2], sys.argv[3]))\n")
        for name in (held + ":./sub", ":./sub"):
            r = subprocess.run([sys.executable, "-c", child, str(_TOOL), c0, name], capture_output=True,
                               timeout=300, cwd=os.path.join(repo.cwd, "d"), env=_git_free_env())
            assert r.returncode == 2 and b"names a path relative to the current directory" in r.stdout, (
                name, r.returncode, r.stdout[-600:], r.stderr[-400:])
        mod.run_gate = lambda out=print: True
        rc, out, _ = _run_seeing_texts(mod, repo, c0, held + ":./sub")
        assert rc == 2 and "tip rev `%s:./sub` names a path relative to the current directory" % held in out, out


def test_a_message_search_holding_a_relative_path_runs():
    """git reads a name that starts with `:/` as a message search before any path rule
    (get_oid_with_context_1()), whatever its text holds: `:/path:./configure` is the newest commit
    whose message matches `path:./configure`. 9b15eb208 refused it as a path relative to the current
    directory, exit 2. It runs now, as git reads it. A search from one rev whose text holds `:./`
    (`<rev>^{/path:./configure}`) is still refused -- telling it from a relative path needs git's own
    brace split, which changed in git 2.49 -- and its refusal says it may be a search. The self-gate is
    stubbed. Fails at 9b15eb208."""
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        ident = ("-c", "user.name=fixture", "-c", "user.email=fixture@invalid", "-c", "core.hooksPath=/dev/null")
        rc, out = repo.raw(*ident, "commit-tree", "--no-gpg-sign", "-m", "alpha", b)
        assert rc == 0, repo.err
        alpha = out.decode().strip()
        rc, out = repo.raw(*ident, "commit-tree", "--no-gpg-sign", "-p", alpha, "-m",
                           "build: run configure as path:./configure", t)
        assert rc == 0, repo.err
        beta = out.decode().strip()
        assert repo.raw(*ident, "update-ref", "refs/heads/main", beta)[0] == 0, repo.err
        assert repo.sh("rev-parse", "--verify", ":/path:./configure").strip() == beta
        mod.run_gate = lambda out=print: True
        rc, out, _ = _run_seeing_texts(mod, repo, alpha, ":/path:./configure")
        assert rc == 1 and "[SHIFTED]" in out, out
        name = beta + "^{/path:./configure}"
        assert repo.sh("rev-parse", "--verify", name).strip() == beta
        rc, out, _ = _run_seeing_texts(mod, repo, alpha, name)
        assert rc == 2 and ("tip rev `%s` names a path relative to the current directory, which git reads from "
                            "where it runs and this gate from the top of the work tree, or is a search whose "
                            "text holds `:./` or `:../`" % name) in out, out


def test_a_rev_git_reads_only_with_a_warning_is_refused():
    """Where git can only guess at a name it still exits 0 with an object ID, and warns: a reflog
    date before the ref's log (`log for '<ref>' only goes back to ...`), then the log's oldest
    entry, which the ref need not have held at that date; and a name that is both a ref and a
    short object ID, or both a branch and a tag (`refname '<x>' is ambiguous.`), then the first ref.
    resolve() kept the ID and dropped the warning: here each guess is the base -- the date a month
    before the log, spelled with and without a time (with one, a colon name, read on resolve()'s
    path branch), the tip's short ID, also a tag of the base, and a name that is two refs, a tag at
    the base and a remote-tracking ref at the tip -- so as the tip each was a clean exit 0 of a tree
    nobody named. Each is
    refused now, as tip and as base, quoting git's warning. The fixture repo sets
    core.warnAmbiguousRefs off, as a user's config may, and resolve()'s readings pin it on: without
    the pin git reads the short ID as the tag and says nothing. And a warning that is no guess leaves
    the reading standing, where 9b15eb208 refused any: a config notice git prints on every command
    (an unknown core.fsync component, in the repo's config), a full object ID that also names a ref
    (git reads the ID), and a dangling `refs/remotes/<x>/HEAD` beside a ref `<x>` (git reads the
    ref; here a tag, as the fixture's objects are trees, which no branch may hold). A ref name may
    hold U+2028 (or U+0085, U+2029), which Python's splitlines() takes for a line break: f377d1524
    read a guess warning for such a name as two lines, matched neither, and scanned the guess -- here
    the same two guesses for `refs/fixture/lo<U+2028>g` and `du<U+2028>al`, refused. And a full
    object ID that names a ref is the ID to git with a suffix too (`<id>~1`, `<id>^`, `<id>^0`,
    `<id>~0`, `<id>^{commit}`), each run as git reads it, where f377d1524 refused all five; but
    `<id>@{1}` of a branch named so reads the branch's log, with the same warning, and stays refused;
    so do a name that is not hex but as long as an ID, and one of 64 hex digits in this repository of
    40-hex IDs, each a tag and a remote-tracking ref: b7554923b's hex check was held by no test, and its
    length check only against removal (the short-ID row), not against a length fixed at 40 or 64. The
    self-gate is stubbed. Fails at 568cd4e90 (since e6f690dd7), at 9b15eb208 (the warnings that
    are no guess), and at f377d1524 (the U+2028 names, a clean; the five suffixed IDs)."""
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    ref = "refs/fixture/log"
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        for to, when in ((b, "2000-01-01T00:00:00Z"), (t, "2000-01-10T00:00:00Z")):
            repo.env.update(mod.FIXTURE_IDENTITY, GIT_COMMITTER_DATE=when)
            assert repo.raw("-c", "core.logAllRefUpdates=always", "-c", "core.hooksPath=/dev/null",
                            "update-ref", ref, to)[0] == 0, repo.err
        short = t[:10]
        assert repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", "refs/tags/" + short, b)[0] == 0, repo.err
        assert repo.raw("config", "core.warnAmbiguousRefs", "false")[0] == 0, repo.err
        assert repo.sh("rev-parse", "--verify", short).strip() == b and not repo.err, repo.err   # silent, unpinned
        mod.run_gate = lambda out=print: True
        assert repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", "refs/remotes/dual", t)[0] == 0, repo.err
        assert repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", "refs/tags/dual", b)[0] == 0, repo.err
        sep = "refs/fixture/lo\u2028g"                     # U+2028: a line break to splitlines(), not to git
        for to, when in ((b, "2000-01-01T00:00:00Z"), (t, "2000-01-10T00:00:00Z")):
            repo.env.update(GIT_COMMITTER_DATE=when)
            assert repo.raw("-c", "core.logAllRefUpdates=always", "-c", "core.hooksPath=/dev/null",
                            "update-ref", sep, to)[0] == 0, repo.err
        assert repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", "refs/remotes/du\u2028al", t)[0] == 0, repo.err
        assert repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", "refs/tags/du\u2028al", b)[0] == 0, repo.err
        unhex = "z" * len(t)                                # no full ID: as long as one, not hex
        long_hex = "ab" * (32 if len(t) == 40 else 20)      # ...and hex, of the other object format's length
        for two in (unhex, long_hex):
            assert repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", "refs/remotes/" + two, t)[0] == 0, repo.err
            assert repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", "refs/tags/" + two, b)[0] == 0, repo.err
        for name, warning in ((ref + "@{1999-12-01}", "warning: log for '%s' only goes back to" % ref),
                              (ref + "@{1999-12-01 10:00}", "warning: log for '%s' only goes back to" % ref),
                              (short, "warning: refname '%s' is ambiguous." % short),
                              ("dual", "warning: refname 'dual' is ambiguous."),
                              (sep + "@{1999-12-01}", "warning: log for '%s' only goes back to" % sep),
                              ("du\u2028al", "warning: refname 'du\u2028al' is ambiguous."),
                              (unhex, "warning: refname '%s' is ambiguous." % unhex),
                              (long_hex, "warning: refname '%s' is ambiguous." % long_hex)):
            rc, out = repo.raw("-c", "core.warnAmbiguousRefs=true", "rev-parse", "--verify", name)
            assert rc == 0 and out.decode().strip() == b and repo.err.startswith(warning), (name, rc, repo.err)
            for base, tip, which in ((b, name, "tip"), (name, t, "base")):
                rc, out, _ = _run_seeing_texts(mod, repo, base, tip)
                assert rc == 2 and ("%s rev `%s` is read by git only with a warning, as a guess (git: %s"
                                    % (which, mod._shown(name), mod._shown(warning))) in out, (name, which, rc, out)
        # warnings that are no guess: the reading stands, and the run reaches its verdict
        assert repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", "refs/tags/" + t, b)[0] == 0, repo.err
        assert repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", "refs/tags/up", t)[0] == 0, repo.err
        assert repo.raw("symbolic-ref", "refs/remotes/up/HEAD", "refs/remotes/up/master")[0] == 0, repo.err
        for name, warning in ((t, "warning: refname '%s' is ambiguous." % t),
                              ("up", "warning: ignoring dangling symref refs/remotes/up/HEAD")):
            rc, out = repo.raw("-c", "core.warnAmbiguousRefs=true", "rev-parse", "--verify", name)
            assert rc == 0 and out.decode().strip() == t and warning in repo.err, (name, rc, repo.err)
            rc, out, _ = _run_seeing_texts(mod, repo, b, name)
            assert rc == 1 and "[SHIFTED]" in out, (name, out)
        assert repo.raw("config", "core.fsync", "objects,everythin")[0] == 0, repo.err
        rc, out = repo.raw("rev-parse", "--verify", t)
        assert rc == 0 and "warning: ignoring unknown core.fsync component 'everythin'" in repo.err, repo.err
        rc, out, _ = _run_seeing_texts(mod, repo, b, t)
        assert rc == 1 and "[SHIFTED]" in out, out
        assert repo.raw("config", "--unset", "core.fsync")[0] == 0, repo.err
        # a full object ID that names a ref, with a suffix: the ID to git, so it runs
        ident = ("-c", "user.name=fixture", "-c", "user.email=fixture@invalid", "-c", "core.hooksPath=/dev/null")
        alpha = repo.sh(*ident, "commit-tree", "--no-gpg-sign", "-m", "alpha", b).strip()
        beta = repo.sh(*ident, "commit-tree", "--no-gpg-sign", "-p", alpha, "-m", "beta", t).strip()
        gamma = repo.sh(*ident, "commit-tree", "--no-gpg-sign", "-m", "gamma", t).strip()
        assert repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", "refs/tags/" + beta, gamma)[0] == 0, repo.err
        for name, read, base_side in ((beta + "~1", alpha, True), (beta + "^", alpha, True), (beta + "^0", beta, False),
                                      (beta + "~0", beta, False), (beta + "^{commit}", beta, False)):
            rc, out = repo.raw("-c", "core.warnAmbiguousRefs=true", "rev-parse", "--verify", name)
            assert rc == 0 and out.decode().strip() == read, (name, rc, repo.err)
            assert repo.err.startswith("warning: refname '%s' is ambiguous." % beta), (name, repo.err)
            rc, out, _ = _run_seeing_texts(mod, repo, *((name, t) if base_side else (b, name)))
            assert rc == 1 and "[SHIFTED]" in out, (name, rc, out)
        # ...but a branch so named, read by its log: the same warning, refused
        for to, when in ((beta, "2000-01-01T00:00:00Z"), (gamma, "2000-01-10T00:00:00Z")):
            repo.env.update(GIT_COMMITTER_DATE=when)
            assert repo.raw("-c", "core.logAllRefUpdates=always", "-c", "core.hooksPath=/dev/null",
                            "update-ref", "refs/heads/" + alpha, to)[0] == 0, repo.err
        name, warning = alpha + "@{1}", "warning: refname '%s' is ambiguous." % alpha
        rc, out = repo.raw("-c", "core.warnAmbiguousRefs=true", "rev-parse", "--verify", name)
        assert rc == 0 and out.decode().strip() == beta and repo.err.startswith(warning), (rc, repo.err)
        rc, out, _ = _run_seeing_texts(mod, repo, b, name)
        assert rc == 2 and ("tip rev `%s` is read by git only with a warning, as a guess (git: %s" % (name, warning)
                            ) in out, (rc, out)


def test_a_guess_warning_git_cut_short_is_refused():
    """git's vreportf() cuts a warning at 4096 bytes, so for a ref name of about 4063 bytes or more a
    guess warning loses its tail (`' is ambiguous.`, `only goes back to ...`): f377d1524 and b7554923b
    matched GUESSES on the whole text, matched nothing, and scanned the guess -- a clean. GUESSES now
    knows each guess by its head. Git-free, on every platform: cut-off guesses match, and the warnings
    that are no guess do not. And through git, where it can move the fixture repo to reftable (`git
    refs migrate`, git 2.46 and later), or finds it reftable already (as a user's init.defaultRefFormat may
    make it), with a block size that takes such a name: a name of 4220 bytes,
    a tag at the base and a remote-tracking ref at the tip, which git reads as the base with its
    warning cut short, is refused as the tip. (The files backend on macOS cannot resolve a name so
    long.) The self-gate is stubbed. Fails at b7554923b."""
    long = "/".join(["a" * 200] * 21)
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        for line in ("warning: refname '%s" % long[:4078], "warning: log for 'refs/x/%s" % long[:4070],
                     "warning: log for ref refs/x/%s" % long[:4060]):
            assert mod.GUESSES.match(line), line[:48]
        for line in ("warning: ignoring dangling symref refs/remotes/up/HEAD",
                     "warning: core.fsyncObjectFiles is deprecated; use core.fsync instead",
                     "warning: ignoring unknown core.fsync component 'everythin'", "warning: ignoring broken ref x"):
            assert not mod.GUESSES.match(line), line
        rc, fmt = repo.raw("rev-parse", "--show-ref-format")
        fmt = fmt.decode().strip() if rc == 0 else ""
        if fmt not in ("files", "reftable"):                 # git before 2.45 echoes the option back
            raise unittest.SkipTest("this git has no reftable backend (no `rev-parse --show-ref-format`)")
        if fmt == "files" and repo.raw("refs", "migrate", "--ref-format=reftable")[0] != 0:
            raise unittest.SkipTest("this git cannot move the fixture repo to reftable: %s" % repo.err[:120])
        assert repo.raw("config", "reftable.blockSize", "65536")[0] == 0, repo.err
        for ref, to in (("refs/tags/" + long, b), ("refs/remotes/" + long, t)):
            if repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", ref, to)[0] != 0:
                raise unittest.SkipTest("this git refuses a ref name of %d bytes: %s" % (len(long), repo.err[:120]))
        rc, out = repo.raw("-c", "core.warnAmbiguousRefs=true", "rev-parse", "--verify", long)
        assert rc == 0 and out.decode().strip() == b, (rc, repo.err[:200])
        assert repo.err.startswith("warning: refname '") and "is ambiguous" not in repo.err, repo.err[-120:]
        mod.run_gate = lambda out=print: True
        rc, out, _ = _run_seeing_texts(mod, repo, b, long)
    assert rc == 2 and "is read by git only with a warning, as a guess" in out, (rc, out[-400:])


def test_the_full_id_rule_takes_the_repository_s_own_id_length():
    """_full_id_warning() takes an ambiguous name for the object only where it is hex as long as this
    repository's IDs. In a repository of SHA-256 IDs: a 40-hex name that is a tag and a remote-tracking
    ref is git's guess (it reads the tag), refused; and a full 64-hex ID that also names a ref is the
    object to git, read. A length fixed at 40, or at 40 or 64, passes the warning test's 40-hex fixture;
    here it fails one way or the other. resolve() is called directly. Skipped where git cannot make a
    repository of SHA-256 IDs. Round 15."""
    import shutil
    import tempfile

    mod = _load_module()
    tmp = tempfile.mkdtemp(prefix="cite-shift-sha256-")
    try:
        repo = mod.Repo(cwd=tmp, scrub_env=True)
        if repo.raw("init", "-q", "--template=", "--object-format=sha256")[0] != 0:
            raise unittest.SkipTest("this git cannot make a repository of SHA-256 IDs: %s" % repo.err[:120])
        ident = ("-c", "user.name=fixture", "-c", "user.email=fixture@invalid", "-c", "core.hooksPath=/dev/null")
        rc, tree = repo.raw("mktree", stdin=b"")
        assert rc == 0, repo.err
        tree = tree.decode().strip()
        a = repo.sh(*ident, "commit-tree", "--no-gpg-sign", "-m", "a", tree).strip()
        b = repo.sh(*ident, "commit-tree", "--no-gpg-sign", "-p", a, "-m", "b", tree).strip()
        assert len(a) == len(b) == 64, (a, b)
        forty = "ab" * 20
        for ref, to in (("refs/tags/" + forty, a), ("refs/remotes/" + forty, b), ("refs/tags/" + b, a)):
            assert repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", ref, to)[0] == 0, repo.err
        rc, out = repo.raw("-c", "core.warnAmbiguousRefs=true", "rev-parse", "--verify", forty)
        assert rc == 0 and out.decode().strip() == a, (rc, repo.err)
        assert repo.err.startswith("warning: refname '%s' is ambiguous." % forty), repo.err
        try:
            got = mod.resolve(repo, forty, "tip")
        except mod.GateError as exc:
            assert "is read by git only with a warning, as a guess" in str(exc), str(exc)
        else:
            raise AssertionError("a 40-hex guess in a repository of 64-hex IDs was read, as %s" % got)
        rc, out = repo.raw("-c", "core.warnAmbiguousRefs=true", "rev-parse", "--verify", b)
        assert rc == 0 and out.decode().strip() == b, (rc, repo.err)
        assert repo.err.startswith("warning: refname '%s' is ambiguous." % b), repo.err
        assert mod.resolve(repo, b, "tip") == b
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_a_reflog_with_a_gap_or_an_early_end_is_refused():
    """git guesses, with a warning, where a ref's log does not hold together: an entry whose old ID
    is not the entry before's new ID (`log for ref <ref> has gap after <date>`), or a log whose last
    new ID is not what the ref holds (`log for ref <ref> unexpectedly ended on <date>`). Each such
    reading is refused, as tip and as base, quoting git; nothing pinned either text before (a
    GUESSES without it passed every test). The logs are written straight into the files backend's
    log files (skipped where the fixture repo is reftable, as a user's init.defaultRefFormat may
    make it). The dates are whole days, so no time zone moves them; the date form, as git 2.39
    warns of a gap on `@{N}` not at all. The self-gate is stubbed. Fails on a GUESSES without
    either text."""
    import os
    import unittest

    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    zero, d1, d10 = "0" * 40, 946684800, 946684800 + 9 * 86400          # 2000-01-01 and 2000-01-10, UTC
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        if os.path.isdir(os.path.join(repo.cwd, ".git", "reftable")):
            raise unittest.SkipTest("the fixture repo is reftable: its reflogs cannot be written as files")
        other = mod._write_tree(repo, repo.cwd, {"x.md": ["other"]})
        mod.run_gate = lambda out=print: True

        def log(ref, entries):
            assert repo.raw("-c", "core.hooksPath=/dev/null", "update-ref", ref, t)[0] == 0, repo.err
            path = os.path.join(repo.cwd, ".git", "logs", *ref.split("/"))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w") as fh:
                fh.writelines("%s %s fixture <fixture@invalid> %d +0000\tupdate\n" % e for e in entries)

        log("refs/fixture/gap", [(zero, b, d1), (other, t, d10)])         # b -> other was never logged
        log("refs/fixture/ended", [(zero, b, d1)])                       # the ref moved to t unlogged
        for ref, said in (("refs/fixture/gap", "has gap after"), ("refs/fixture/ended", "unexpectedly ended on")):
            name, warning = ref + "@{2000-01-05}", "warning: log for ref %s %s" % (ref, said)
            rc, out = repo.raw("-c", "core.warnAmbiguousRefs=true", "rev-parse", "--verify", name)
            assert rc == 0 and out.decode().strip() in (b, t) and repo.err.startswith(warning), (name, rc, repo.err)
            for base, tip, which in ((b, name, "tip"), (name, t, "base")):
                rc, out, _ = _run_seeing_texts(mod, repo, base, tip)
                assert rc == 2 and ("%s rev `%s` is read by git only with a warning, as a guess (git: %s"
                                    % (which, name, warning)) in out, (name, which, rc, out)


def test_a_config_notice_on_every_git_call_leaves_the_self_gate_alive():
    """git prints some config notices on every command -- `core.fsyncObjectFiles is deprecated;
    use core.fsync instead`, from a key once documented and still common in old dotfiles. With it
    in ~/.gitconfig 9b15eb208 refused every reading in every self-gate fixture, and the self-gate's
    GateError ended --selftest at exit 2, "the gate crashed". The notice is no guess of git's, and
    --selftest now passes. Run in a child with HOME and XDG_CONFIG_HOME at a directory of the test's
    own. Fails at 9b15eb208."""
    import os
    import shutil
    import tempfile

    home = tempfile.mkdtemp(prefix="cite-shift-home-")
    try:
        with open(os.path.join(home, ".gitconfig"), "w") as fh:
            fh.write("[core]\n\tfsyncObjectFiles = true\n")
        env = dict(_git_free_env(), HOME=home, XDG_CONFIG_HOME=home)
        subprocess.run(["git", "init", "-q", "--template=", os.path.join(home, "r")], check=True, env=env)
        probe = subprocess.run(["git", "rev-parse", "--git-dir"], capture_output=True, cwd=os.path.join(home, "r"),
                               env=env)
        assert b"core.fsyncObjectFiles is deprecated" in probe.stderr, probe.stderr      # the notice is live
        r = subprocess.run([sys.executable, str(_TOOL), "--selftest"], capture_output=True, timeout=600,
                           cwd=home, env=env)
    finally:
        shutil.rmtree(home, ignore_errors=True)
    assert r.returncode == 0 and b"SELF-TEST OK" in r.stdout, (r.returncode, r.stdout[-800:], r.stderr[-400:])


def test_a_path_to_a_commit_git_cannot_peel_says_why():
    """A path that git reads as a submodule's commit this repository holds but cannot parse is
    refused, exit 2, with git's own reason: 568cd4e90 said it `names a commit, not a commit`. The
    self-gate is stubbed. Fails at 568cd4e90 (its message)."""
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        rc, out = repo.raw("hash-object", "-t", "commit", "--literally", "-w", "--stdin", stdin=b"garbage\n")
        assert rc == 0, repo.err
        bad = out.decode().strip()
        assert repo.raw("update-index", "--add", "--cacheinfo", "160000,%s,sub" % bad)[0] == 0, repo.err
        rc, out = repo.raw("-c", "user.name=fixture", "-c", "user.email=fixture@invalid", "commit-tree",
                           "--no-gpg-sign", "-m", "fixture", repo.sh("write-tree").strip())
        assert rc == 0, repo.err
        name = out.decode().strip() + ":sub"
        mod.run_gate = lambda out=print: True
        rc, out, _ = _run_seeing_texts(mod, repo, b, name)
    assert rc == 2 and ("tip rev `%s` reads as %s, which git cannot peel (git: error: bogus commit object %s)"
                        % (name, bad, bad)) in out, out
    assert "not a commit" not in out, out


def test_a_path_that_reads_as_a_tag_of_a_tree_says_so():
    """A colon name git reads as an annotated tag of a tree -- a reflog date, with a time, on a tag
    ref whose entry is a tag of a tree -- is refused, exit 2, as a tag of a tree: 9b15eb208 said git
    could not peel it, but git peels it, to the tree; and a tag of a blob as one. The tag refs'
    reflogs hold the tags from 2000-01-03. The self-gate is stubbed. Fails at 9b15eb208 (its message),
    and on a gate that calls every such tag a tag of a tree."""
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        repo.env.update(mod.FIXTURE_IDENTITY, GIT_COMMITTER_DATE="2000-01-03T00:00:00Z")
        assert repo.raw("-c", "core.logAllRefUpdates=always", "-c", "core.hooksPath=/dev/null", "-c",
                        "tag.gpgSign=false", "tag", "-a", "-m", "a tag of a tree", "ttree", t)[0] == 0, repo.err
        tag = repo.sh("rev-parse", "--verify", "refs/tags/ttree").strip()
        name = "ttree@{2000-01-05 10:00}"
        assert repo.sh("rev-parse", "--verify", name).strip() == tag and repo.sh("cat-file", "-t", tag).strip() == "tag"
        rc, out = repo.raw("hash-object", "-w", "--stdin", stdin=b"a blob, not a tree\n")
        assert rc == 0, repo.err
        assert repo.raw("-c", "core.logAllRefUpdates=always", "-c", "core.hooksPath=/dev/null", "-c",
                        "tag.gpgSign=false", "tag", "-a", "-m", "a tag of a blob", "tblob",
                        out.decode().strip())[0] == 0, repo.err
        mod.run_gate = lambda out=print: True
        rc, out, _ = _run_seeing_texts(mod, repo, b, name)
        rc2, out2, _ = _run_seeing_texts(mod, repo, b, "tblob@{2000-01-05 10:00}")
    assert rc == 2 and "tip rev `%s` names a tag of a tree, not a commit" % name in out, out
    assert "cannot peel" not in out, out
    assert rc2 == 2 and "tip rev `tblob@{2000-01-05 10:00}` names a tag of a blob, not a commit" in out2, out2


def test_a_rev_name_is_read_as_typed_never_with_a_suffix_git_could_take_in():
    """resolve() asked git for `<name>^{}`, and git took the suffix into the name's own text
    wherever the name left it open: an unclosed reflog selector (`<ref>@{2000-01-05`, `<ref>@{1:2`,
    `<ref>@{yesterday 12:00`) or one with junk after it (`<ref>@{2000-01-05}.`) -- names git refuses
    as typed -- read `^{` as part of the date and named whichever entry that date selected. The
    ref's reflog holds the base from 2000-01-01 and the tip from 2000-01-10: the two 2000-01-05
    names read as the base (as the tip, a clean exit 0), and `@{1:2` and `@{yesterday 12:00` as the
    newest entry, the tip (as the base, a clean exit 0). Each is refused now, as tip and as base,
    with git's own reason; the closed selectors run. The self-gate is stubbed. Fails at 4d0bd75ff
    (since e6f690dd7)."""
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    ref = "refs/fixture/log"
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        for to, when in ((b, "2000-01-01T00:00:00Z"), (t, "2000-01-10T00:00:00Z")):
            repo.env.update(mod.FIXTURE_IDENTITY, GIT_COMMITTER_DATE=when)
            assert repo.raw("-c", "core.logAllRefUpdates=always", "-c", "core.hooksPath=/dev/null",
                            "update-ref", ref, to)[0] == 0, repo.err
        mod.run_gate = lambda out=print: True
        for open_name in (ref + "@{2000-01-05", ref + "@{1:2", ref + "@{yesterday 12:00", ref + "@{2000-01-05}."):
            assert repo.raw("rev-parse", "--verify", "--quiet", open_name)[0] != 0, open_name
            for base, tip, which in ((b, open_name, "tip"), (open_name, t, "base")):
                rc, out, _ = _run_seeing_texts(mod, repo, base, tip)
                assert rc == 2 and "%s rev `%s` does not name one object git can read" % (which, open_name) in out, (
                    open_name, which, rc, out)
        rc, out, _ = _run_seeing_texts(mod, repo, ref + "@{2000-01-05}", ref + "@{2000-01-11}")
        assert rc == 1 and "[SHIFTED]" in out, out


def test_a_rev_that_names_a_blob_is_refused():
    """scan() refuses a base or tip that names neither a commit nor a tree: every git call on a
    blob returns nothing, and a blob passed as both revs printed `no changed files`, a clean
    exit 0 (a blob tip after a tree base reached git diff's usage text). Each rev is checked,
    and named. The self-gate is stubbed. Nothing pinned the check in 6a236a5d4: this fails with
    it removed, and with the base alone checked."""
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        rc, blob = repo.raw("hash-object", "-w", "--stdin", stdin=b"a blob, not a tree\n")
        assert rc == 0, repo.err
        blob = blob.decode().strip()
        mod.run_gate = lambda out=print: True
        for base, tip, which in ((blob, blob, "base"), (b, blob, "tip")):
            rc, out, _ = _run_seeing_texts(mod, repo, base, tip)
            assert rc == 2 and "%s rev `%s` names neither a commit nor a tree" % (which, blob) in out, (which, out)


def test_a_commit_whose_tree_git_cannot_read_is_not_called_a_blob():
    """tree_of() refused a commit whose root tree object is missing as a rev that "names neither a
    commit nor a tree", which sends its user after the wrong fault; it now says the commit's tree
    cannot be read. As tip and as base, with the self-gate passing and failing (main() names a bad
    rev either way). The self-gate is stubbed. Fails at 903cbf151."""
    import os

    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        root = mod._write_tree(repo, repo.cwd, {"docs/other.md": ["a tree of its own"]})
        ident = ("-c", "user.name=fixture", "-c", "user.email=fixture@invalid", "-c", "core.hooksPath=/dev/null")
        rc, out = repo.raw(*ident, "commit-tree", "--no-gpg-sign", "-m", "its tree goes missing", root)
        assert rc == 0, repo.err
        commit = out.decode().strip()
        os.remove(os.path.join(repo.sh("rev-parse", "--absolute-git-dir").strip(), "objects", root[:2], root[2:]))
        for gate in (lambda out=print: True, lambda out=print: out("  [FAIL] a stubbed probe") and False):
            mod.run_gate = gate
            for base, tip, which in ((b, commit, "tip"), (commit, t, "base")):
                rc, out, _ = _run_seeing_texts(mod, repo, base, tip)
                assert rc == 2 and "%s rev `%s` names a commit whose tree git cannot read" % (which, commit) in out, (
                    which, out)


def test_both_bad_revs_are_named():
    """With the self-gate passing, scan() stopped at the first bad rev, so a bad tip after a bad
    base, or a blob base before a bad tip, went unnamed (the failed-self-gate path, and 7f71bc71d,
    named both). Each bad rev is named now, base first. The self-gate is stubbed. Fails at
    903cbf151."""
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        rc, blob = repo.raw("hash-object", "-w", "--stdin", stdin=b"a blob, not a tree\n")
        assert rc == 0, repo.err
        blob = blob.decode().strip()
        mod.run_gate = lambda out=print: True
        for base, tip, whys in (("", "nosuch", ("base rev `` does not name one object",
                                                 "tip rev `nosuch` does not name one object")),
                                (blob, "", ("base rev `%s` names neither a commit nor a tree" % blob,
                                            "tip rev `` does not name one object"))):
            rc, out, _ = _run_seeing_texts(mod, repo, base, tip)
            assert rc == 2 and all(why in out for why in whys), (whys, out)
            assert out.index(whys[0]) < out.index(whys[1]), out


def test_a_negated_rev_is_refused_with_what_git_printed():
    """`git rev-parse --verify ^<rev>^{}` exits 0 and prints `^<oid>`, a negated rev, with nothing
    on stderr. resolve() refused such a name -- rightly: it names no one object -- saying `git: no
    output`, which was false (e6f690dd7 refused it too; 7f71bc71d's liveness passed it, and here
    its scan aborted at `ls-tree ^<oid>`). The refusal now quotes
    what git printed. The self-gate is stubbed. Fails at 6a236a5d4."""
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        mod.run_gate = lambda out=print: True
        rc, out, _ = _run_seeing_texts(mod, repo, b, "^" + t)
    assert rc == 2 and "no output" not in out and "(git: printed `^%s`, not one object ID)" % t in out, out


def test_a_failed_self_gate_still_names_a_bad_rev():
    """liveness() no longer reads the revs, so with the self-gate failing the scan never ran
    and a bad base or tip went unnamed, where 7f71bc71d and e6f690dd7 named both. main() now
    names it ahead of the self-gate's failures -- a name git cannot read, and one that names
    neither a commit nor a tree (a blob) -- between backquotes: an empty name, or one ending in a
    space, printed as nothing at all. Fails at 6a236a5d4, on a main() that only resolves the
    names (the blob goes unnamed), and on one that checks the tip alone (the base goes
    unnamed)."""
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        rc, blob = repo.raw("hash-object", "-w", "--stdin", stdin=b"a blob, not a tree\n")
        assert rc == 0, repo.err
        blob = blob.decode().strip()
        mod.run_gate = lambda out=print: out("  [FAIL] a stubbed probe") and False
        for which, bad, why in (("tip", "", "does not name one object"),
                                ("tip", blob, "names neither a commit nor a tree"),
                                ("base", "", "does not name one object"),
                                ("base", blob, "names neither a commit nor a tree")):
            rc, out, _ = _run_seeing_texts(mod, repo, *((bad, t) if which == "base" else (b, bad)))
            assert rc == 2 and "self-gate FAILED" in out and "%s rev `%s` %s" % (which, bad, why) in out, out
            assert out.index("%s rev `" % which) < out.index("self-gate FAILED"), out


def test_the_moving_ref_probe_notes_a_rev_read_by_name_whose_answer_is_right():
    """The moving-ref probe puts in its verdict every git call that names the base ref or the tip
    ref, other than resolve()'s own read before the move. Here resolve() hands the base back as
    it was typed: the
    base ref never moves, so every answer the scan gets is right, and only that note tells the
    verdict from GREP_WANT. Without the note this mutant passes the self-gate, as did each
    one-call mutant reading the base by name. Fails at e6f690dd7, whose probe notes nothing."""
    mod = _load_module()
    real = mod.resolve
    mod.resolve = lambda repo, rev, *which: rev if which == ("base",) else real(repo, rev, *which)
    v = mod.grep_case_verdict("tip named by a ref that moves")
    assert v == "exit 1, SHIFTED=1, AMBIGUOUS=0, a rev read by name", v
    # the base resolved twice before the move: both answers right, the second read noted (6a236a5d4
    # exempted every read of either ref before the move, and passed this)
    mod.resolve = lambda repo, rev, *which: [real(repo, rev, *which) for _ in range(1 + (which == ("base",)))][-1]
    v = mod.grep_case_verdict("tip named by a ref that moves")
    assert v == "exit 1, SHIFTED=1, AMBIGUOUS=0, a rev read by name", v
    mod.resolve = real
    assert mod.grep_case_verdict("tip named by a ref that moves") == mod.GREP_WANT


def test_the_moving_ref_probe_exempts_one_read_of_each_ref_and_only_before_the_move():
    """RefThatMoves exempts resolve()'s own read of each ref -- one apiece, before the move, the
    ref as typed (or with `^{}`, as MUTATE rev-suffix asks) -- and notes every other call that
    names either. Read directly here: for each ref, one read before the move passes and a second,
    in either form, is noted; and, on a second probe, whose first call that is not rev-parse moves
    the tip at once, each ref's first read after the move is noted. Fails on a probe that exempts
    every read of a ref before the move (6a236a5d4's rule), on one that exempts a first read
    after the move, of either ref, and on one that exempts one read in each form -- in either
    order: one that keys its record on the ref but checks the name as asked let `<ref>` then
    `<ref>^{}` through, and with it a resolve() that peels by name."""
    mod = _load_module()
    with mod.fixture_repo([], []) as (repo, base, tip):
        def probe():
            mover, b_ref, t_ref = mod.RefThatMoves.over(repo, base, tip)
            return mover, (b_ref, t_ref), lambda ref: mover.raw(
                "-c", "core.precomposeUnicode=false", "-c", "core.warnAmbiguousRefs=true", "rev-parse", "--verify",
                "--end-of-options", ref)

        mover, refs, read = probe()
        for ref in refs:
            mover.read_by_name = False
            assert read(ref)[0] == 0 and not mover.read_by_name, ref
            assert read(ref)[0] == 0 and mover.read_by_name, ("a second read before the move", ref)
        mover, refs, read = probe()
        for ref in refs:
            mover.read_by_name = False
            assert read(ref + "^{}")[0] == 0 and not mover.read_by_name, ref
            assert read(ref)[0] == 0 and mover.read_by_name, ("a second read, as typed", ref)
        mover, refs, read = probe()
        for ref in refs:
            mover.read_by_name = False
            assert read(ref)[0] == 0 and not mover.read_by_name, ref
            assert read(ref + "^{}")[0] == 0 and mover.read_by_name, ("a second read, with ^{}", ref)
        mover, refs, read = probe()
        assert mover.raw("diff", "--name-only", "-z", base, tip, "--")[0] == 0 and not mover.read_by_name
        for ref in refs:
            mover.read_by_name = False
            assert read(ref)[0] == 0 and mover.read_by_name, ("a first read after the move", ref)


def test_a_run_with_no_changed_files_names_the_objects_it_read():
    """The report's header names the two objects the scan read, the empty case included: a tip
    whose ref moved back to the base before the scan read it is visible as such. e6f690dd7
    printed a bare `no changed files`. Fails at e6f690dd7."""
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        mod.run_gate = lambda out=print: True
        rc, out, _ = _run_seeing_texts(mod, repo, b, b)
    assert rc == 0 and "[inbound-cites] %s..%s  no changed files" % (b[:8], b[:8]) in out, out


def test_a_rev_git_cannot_resolve_is_refused_with_git_s_reason():
    """A base or tip that no reading resolves is refused (exit 2) with git's own first line on
    it. e6f690dd7 said an ambiguous short ID "does not resolve to a tree", where `git rev-parse
    <id>^{tree}` resolves it; 28d2a1ad8 and 7f71bc71d quoted git's error from the first call
    that failed. Here a four-character prefix names the tip's tree and a blob; the fixture's own
    config sets core.disambiguate=none, so a hint in ~/.gitconfig cannot pick one of them. Fails
    at e6f690dd7."""
    import hashlib

    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": ["see `docs/vol/main.tex:5`"]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        fmt = repo.sh("rev-parse", "--show-object-format").strip() or "sha1"
        prefix, n = t[:4], 0
        while not hashlib.new(fmt, b"blob %d\0%d\n" % (len(b"%d\n" % n), n)).hexdigest().startswith(prefix):
            n += 1
        rc, oid = repo.raw("hash-object", "-w", "--stdin", stdin=b"%d\n" % n)
        assert rc == 0 and oid.decode().startswith(prefix), (repo.err, oid, prefix)
        assert repo.raw("config", "core.disambiguate", "none")[0] == 0, repo.err
        mod.run_gate = lambda out=print: True
        rc, out, _ = _run_seeing_texts(mod, repo, b, prefix)
    assert rc == 2 and "is ambiguous" in out and "does not resolve" not in out, out


def test_an_unparseable_grep_row_aborts_and_is_never_skipped():
    """Pre-fix a row that did not split into four fields was skipped: a citer never found,
    and the run printed a clean zero."""
    mod = _load_module()
    with mod.fixture_repo(["explicit-B"], [mod.B]) as (fixture, b, t):
        good = b"%s:docs/citers.md\x001\x00see `manuscript/vol_1_foundations/main.tex:5`\n" % t.encode()
        for reply in (b"not a grep row\n",                         # no field separators at all
                      good.replace(t.encode(), b"other-rev"),      # another rev's row
                      good + good[:len(good) // 2],                # a whole row, then a cut one
                      good + good[:-1]):                           # ...one that lost only its LF
            class Garbled(mod.Repo):
                def raw(self, *a, stdin=None):
                    if "grep" in a[:5]:
                        self.err = ""
                        return 0, reply
                    return super().raw(*a, stdin=stdin)

            rc, out, _ = _run_seeing_texts(mod, Garbled(cwd=fixture.cwd, scrub_env=True), b, t)
            assert rc == 2, (reply, out)
            # the scan's own abort, not the self-gate's, whose [FAIL] lines read "unparseable row" too
            assert "`git grep` failed while collecting citers of 'main.tex' (unparseable row" in out, (reply, out)
            assert "self-gate FAILED" not in out and "clean —" not in out, (reply, out)


def test_a_citer_declared_binary_is_still_read():
    """git looks gitattributes up for binary-ness only when it greps a COMMIT. The pre-fix gate
    grepped the tip as named -- in CI, a commit -- so a text citer that any attribute source
    declared binary was skipped and the run printed a clean zero. The gate greps the tip's
    tree. Each case first proves that a grep of the commit really skips the citer."""
    import os

    line = "see `docs/vol/main.tex:5`"
    files = {"docs/vol/main.tex": _VOL, "docs/citers.md": [line]}
    for where, text in ((".gitattributes", "docs/citers.md binary"), (".gitattributes", "*.md -diff"),
                        ("info/attributes", "docs/citers.md binary"), ("core.attributesFile", "*.md -diff")):
        base, tip = dict(files), _shifted(files, "docs/vol/main.tex")
        if where == ".gitattributes":
            base[where] = tip[where] = [text]
        with _two_trees(base, tip) as (mod, repo, b, t):
            if where != ".gitattributes":
                attrs = os.path.join(repo.cwd, ".git", "info" if where == "info/attributes" else "", "attributes")
                os.makedirs(os.path.dirname(attrs), exist_ok=True)
                with open(attrs, "w") as fh:
                    fh.write(text + "\n")
                if where == "core.attributesFile":
                    assert repo.raw("config", "core.attributesFile", attrs)[0] == 0
            repo.env.update(GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@invalid", GIT_COMMITTER_NAME="t",
                            GIT_COMMITTER_EMAIL="t@invalid")
            commit = repo.sh("commit-tree", "--no-gpg-sign", "-m", "tip", t).strip()
            listed = {rev: repo.sh("-c", "diff.default.binary=auto", "grep", "-I", "-l", "--no-color",
                                   "-F", "-e", "main.tex", rev, "--") for rev in (commit, t)}
            assert "docs/citers.md" not in listed[commit], (where, listed)      # the case is armed
            assert "docs/citers.md" in listed[t], (where, listed)
            res = mod.scan(repo, b, commit)
        assert not mod.scan_errors(res), (where, mod.scan_errors(res))
        assert [(f.src, f.kind) for f in res["pinned"]] == [("docs/citers.md", "SHIFTED")], (where, res["pinned"])


def test_a_correct_repin_in_a_citer_whose_path_git_would_quote_passes():
    """#1079 recognises a re-pin only in a citer the branch changed, keyed by the path
    `diff -z` prints, unquoted. Before -z the citer grep handed back `docs/\u00e9/c.md`
    C-quoted, never matched it, and read a correct re-pin as SHIFTED (exit 1); a citer at
    `docs/a:b.md` crashed the split (exit 2). Fails at #1081's head, 7f71bc71d."""
    for citer in ("docs/e/c.md", "docs/\u00e9/c.md", "docs/a:b.md"):
        files = {"docs/vol/main.tex": _VOL, citer: ["see `docs/vol/main.tex:5`"]}
        tip = _shifted(files, "docs/vol/main.tex")
        tip[citer] = ["see `docs/vol/main.tex:8`"]                     # the cite follows its line
        with _two_trees(files, tip) as (mod, repo, b, t):
            rc, out, seen = _run_seeing_texts(mod, repo, b, t)
        assert rc == 0 and "[SHIFTED]" not in out, (citer, rc, out)
        assert (citer, "see `docs/vol/main.tex:8`") in seen, (citer, seen)


def test_every_grep_rule_holds_under_a_hostile_global_config():
    """The GREP receipt rows, on a machine whose ~/.gitconfig sets the grep slot colours to
    `normal`, `color.grep = never`, `grep.column = false`, `grep.lineNumber = true`,
    `grep.patternType = fixed`, `diff.default.binary = true`, `core.quotePath = false`,
    `core.precomposeUnicode = false`, an excludesFile listing notes.md and a
    `submodule.active` pathspec that leaves the fixture's submodule out. With its pin off each
    case must still read its unpinned verdict, and with it on read whole. Without the
    fixtures' slot colours, `grep.lineNumber = false`, `grep.patternType = basic`,
    `core.quotePath = true`, `add -f` or `active = true`, rows go BROKEN on such a machine
    (test_the_default_fixture_repo_carries_the_hostile_config pins each HOSTILE key by name;
    only this test shows what they do, and nothing else pins `add -f` or `active = true`).
    (`core.precomposeUnicode = false` changes no row: every fixture tree with a non-ASCII path
    is built in the object store; the next test holds what the fixtures' `true` does.) Needs
    Odd.unpinned, from 2d4f8eab7; checked against copies of this gate with one fixture fix
    reverted."""
    import os
    import shutil
    import tempfile

    mod = _load_module()
    home = tempfile.mkdtemp(prefix="inbound-cite-home-")
    saved = dict(os.environ)
    try:
        with open(os.path.join(home, "excludes"), "w") as fh:
            fh.write("notes.md\n")
        with open(os.path.join(home, ".gitconfig"), "w") as fh:
            fh.write('[color]\n\tgrep = never\n[color "grep"]\n\tfilename = normal\n\tlineNumber = normal\n'
                     '\tcolumn = normal\n\tseparator = normal\n\tmatch = normal\n[grep]\n\tcolumn = false\n'
                     '\tlineNumber = true\n\tpatternType = fixed\n'
                     '[diff "default"]\n\tbinary = true\n'
                     '[core]\n\tquotePath = false\n\tprecomposeUnicode = false\n\texcludesFile = %s\n'
                     '[submodule]\n\tactive = docs\n\trecurse = false\n' % os.path.join(home, "excludes"))
        os.environ.update(HOME=home, XDG_CONFIG_HOME=home)
        for name, c in mod.GREP.items():
            mod.MUTATE.add(c.rule)
            try:
                v = mod.grep_case_verdict(name)
            finally:
                mod.MUTATE.discard(c.rule)
            assert v == c.unpinned, (name, v)
            assert mod.grep_case_verdict(name) == mod.GREP_WANT, name
    finally:
        os.environ.clear()
        os.environ.update(saved)
        shutil.rmtree(home, ignore_errors=True)


def test_git_add_in_a_fixture_keeps_a_non_ascii_name_as_written():
    """macOS only. Under a global `core.precomposeUnicode = false`, on a filesystem that stores
    names in NFD (HFS+; here each file is written under its NFD name, as HFS+ would store it),
    `git add` records the NFD bytes of a non-ASCII name. The fixtures' own `true` (HOSTILE)
    makes it record the NFC name the test wrote, which every test that builds a tree with
    _write_tree() relies on. Shown without the entry first, so this cannot pass vacuously.
    Round 4 added the entry when the self-gate's own non-ASCII probe depended on it, with no
    test; that probe's tree is now built in the object store. Needs HOSTILE and
    two_trees(config=), from b6417a9db; fails there and through 2d4f8eab7, where both arms record
    the NFD name, and passes from 239a44a74."""
    import builtins
    import os
    import shutil
    import tempfile
    import unicodedata

    if sys.platform != "darwin":
        raise unittest.SkipTest("git recomposes names only on macOS")
    mod = _load_module()
    name = "docs/not\u00e9s.md"
    without = tuple(kv for kv in mod.HOSTILE if kv[0] != "core.precomposeUnicode")
    got = {}
    saved = dict(os.environ)
    home = tempfile.mkdtemp(prefix="inbound-cite-home-")
    try:
        with open(os.path.join(home, ".gitconfig"), "w") as fh:
            fh.write("[core]\n\tprecomposeUnicode = false\n")
        os.environ.update(HOME=home, XDG_CONFIG_HOME=home)
        mod.open = lambda p, *a, **k: builtins.open(unicodedata.normalize("NFD", p), *a, **k)
        for label, config in (("without", without), ("with", mod.HOSTILE)):
            with mod.two_trees({"a.md": ["a"]}, {"a.md": ["a"]}, config=config) as (repo, _b, _t):
                tree = mod._write_tree(repo, repo.cwd, {name: ["x"]})
                got[label] = repo.raw("ls-tree", "-r", "-z", "--name-only", tree)[1]
    finally:
        os.environ.clear()
        os.environ.update(saved)
        shutil.rmtree(home, ignore_errors=True)
    assert got["without"] == unicodedata.normalize("NFD", name).encode() + b"\0", got    # armed
    assert got["with"] == name.encode() + b"\0", got


def test_config_text_survives_a_round_trip_through_git():
    """config_text() writes values and subsections git reads back unchanged -- `#`, `;`, a
    leading space, `"` and a backslash included -- and refuses a name whose section or key
    is empty. Fails at 8f529d35f (21382a0f9 before the rebase), whose config_text did not
    quote."""
    import os
    import shutil
    import tempfile

    mod = _load_module()
    pairs = [("a.b", "#x"), ("a.c", ";y"), ("a.d", " lead"), ("a.e", 'q"q'), ("a.f", "b\\b"),
             ('s.sub"q.k', "v")]
    d = tempfile.mkdtemp(prefix="inbound-cite-cfg-")
    try:
        cfg = os.path.join(d, "config")
        with open(cfg, "w", encoding="utf-8") as fh:
            fh.write(mod.config_text(pairs))
        for key, value in pairs:
            r = subprocess.run(["git", "config", "--file", cfg, "--get", key], capture_output=True, text=True)
            assert r.returncode == 0 and r.stdout == value + "\n", (key, r.stdout, r.stderr)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    for bad in ("nodot", ".key", "section."):
        try:
            mod.config_text([(bad, "v")])
        except mod.FixtureError:
            continue
        raise AssertionError("config_text accepted %r" % bad)


def test_a_template_config_without_a_final_newline_reaches_no_fixture():
    """init.templateDir copies its config into every `git init`, and the fixture config was
    appended to it: a template config ending without a newline ran on into the first
    appended line (`ui = auto[color]`), and every fixture -- so every run -- died, exit 2.
    The fixtures init with --template=. Needs HOSTILE, from b6417a9db (c8c63be19 before the
    rebase), and fails there: it added the append. The submodule's own `git init` is the next
    test's."""
    import os
    import shutil
    import tempfile

    mod = _load_module()
    home = tempfile.mkdtemp(prefix="inbound-cite-home-")
    saved = dict(os.environ)
    try:
        tpl = os.path.join(home, "template")
        os.makedirs(tpl)
        with open(os.path.join(tpl, "config"), "w") as fh:
            # [core] first: `git init` edits its keys in place, so the tail stays unrepaired
            fh.write("[core]\n\tbare = false\n[color]\n\tui = auto")        # no final newline
        with open(os.path.join(home, ".gitconfig"), "w") as fh:
            fh.write("[init]\n\ttemplateDir = %s\n" % tpl)
        os.environ.update(HOME=home, XDG_CONFIG_HOME=home)
        with mod.fixture_repo(["explicit-B"], [mod.B]) as (repo, b, t):
            res = mod.scan(repo, b, t)
            colour = repo.sh("config", "--local", "color.ui").strip()
    finally:
        os.environ.clear()
        os.environ.update(saved)
        shutil.rmtree(home, ignore_errors=True)
    assert colour == "always", colour
    assert not mod.scan_errors(res) and [f.kind for f in res["pinned"]] == ["SHIFTED"], res["pinned"]


def test_a_template_reaches_neither_fixture_init():
    """Both `git init`s a fixture runs -- its own and its submodule's -- take --template=. A
    template's config that is a symlink is copied as one, and `git init` then writes its
    [core] block through it, into the user's own file. Fails with --template= taken off
    either init: off the submodule's, nothing else notices (the submodule's config is never
    appended to). Needs fixture_repo(submodule=), from 8f529d35f; fails at 8f529d35f and
    8d0e14416, and passes from 2d4f8eab7."""
    import os
    import shutil
    import tempfile

    mod = _load_module()
    home = tempfile.mkdtemp(prefix="inbound-cite-home-")
    saved = dict(os.environ)
    try:
        tpl = os.path.join(home, "template")
        os.makedirs(tpl)
        real = os.path.join(home, "my-config")
        with open(real, "w") as fh:
            fh.write("[user]\n\tname = me\n")
        os.symlink(real, os.path.join(tpl, "config"))
        with open(os.path.join(home, ".gitconfig"), "w") as fh:
            fh.write("[init]\n\ttemplateDir = %s\n" % tpl)
        before = (open(real).read(), os.stat(real).st_mode)
        os.environ.update(HOME=home, XDG_CONFIG_HOME=home)
        with mod.fixture_repo(["explicit-B"], [mod.B], submodule=True) as (repo, b, t):
            res = mod.scan(repo, b, t)
        after = (open(real).read(), os.stat(real).st_mode)
    finally:
        os.environ.clear()
        os.environ.update(saved)
        shutil.rmtree(home, ignore_errors=True)
    assert after == before, after
    assert not mod.scan_errors(res) and [f.kind for f in res["pinned"]] == ["SHIFTED"], res["pinned"]


def test_a_citer_path_cannot_forge_a_report_line():
    """Read with -z, a citer path comes back as its own bytes, a newline or an ESC included,
    where before -z git C-quoted it. Printed raw, `docs/x<LF>  clean ...` forged a report
    line and an ESC restyled the log; the report prints each control character as its escape.
    Fails at b6417a9db (c8c63be19 before the rebase); at 7f71bc71d git C-quoted the path. The
    em dash prints as `\\u2014`, as every path prints in ASCII, so this fails at 239a44a74 and
    28d2a1ad8 too, which printed it as itself."""
    line = "see `docs/vol/main.tex:5`"
    citer = "docs/x\n  clean \u2014 nothing moved\x1b[8m.md"
    files = {"docs/vol/main.tex": _VOL, citer: [line]}
    with _two_trees(files, _shifted(files, "docs/vol/main.tex")) as (mod, repo, b, t):
        rc, out, seen = _run_seeing_texts(mod, repo, b, t)
    assert rc == 1 and seen == [(citer, line)], (rc, seen, out)
    assert "\x1b" not in out and "\n  clean \u2014 nothing moved" not in out, out
    assert "  docs/x\\n  clean \\u2014 nothing moved\\x1b[8m.md:1  ->  docs/vol/main.tex:5   [SHIFTED]" in out, out


def _object_trees(base_files, tip_files):
    """Like _two_trees, but each tree goes straight to the object store (update-index
    --index-info), so a path may hold any bytes: APFS cannot name a file whose path is not
    UTF-8. Paths and contents are bytes. Independent of the tool's own builder, so a test
    that uses it fails on a tool without the fix for the behavioural reason."""
    import contextlib
    import os

    mod = _load_module()

    def tree(repo, files):
        index = os.path.join(repo.cwd, ".git", "test-object-index")
        if os.path.exists(index):
            os.remove(index)
        entries = b""
        for name, data in files.items():
            rc, oid = repo.raw("hash-object", "-w", "--stdin", stdin=data)
            assert rc == 0, repo.err
            entries += b"100644 %s\t%s\0" % (oid.strip(), name)
        env = dict(repo.env, GIT_INDEX_FILE=index)
        subprocess.run(["git", "update-index", "-z", "--index-info"], input=entries, cwd=repo.cwd,
                       env=env, check=True)
        return subprocess.run(["git", "write-tree"], cwd=repo.cwd, env=env, check=True,
                              capture_output=True).stdout.decode("ascii").strip()

    @contextlib.contextmanager
    def ctx():
        with mod.fixture_repo([], []) as (repo, _, _t):
            yield mod, repo, tree(repo, base_files), tree(repo, tip_files)
    return ctx()


def test_a_citer_path_that_is_not_utf8_never_passes_for_another_file():
    """Every path is decoded one string per byte path. Decoded with 'replace', a citer in
    directory 0xFF read as `docs/\ufffd/...`: the name of a changed file in directory 0xFE
    or in a directory really named U+FFFD, and the mirror -- a citer really named U+FFFD --
    was the name of a changed file in directory 0xFF. scan()'s self-cite skip then dropped
    the cite one line from it, and the run printed a clean exit 0 (from a 0xFE directory,
    whose blob the 'replace' name could not reach, it aborted). And a relative link from
    that directory landed in the U+FFFD one: a false SHIFTED. Each cite here, a link one line
    from its target's name, must fire, and print each path in a form of its own. Fails at
    2d4f8eab7 (every case: the three links read clean, exit 0, and the link to its own directory
    reads a false SHIFTED, exit 1), at 239a44a74 and 7f71bc71d (the 0xFE target, which aborts,
    and the mirror, which reads clean), and at 28d2a1ad8 (U+FFFD printed as itself, not in
    ASCII)."""
    vol = b"".join(b"vol line %d\n" % i for i in range(1, 15))
    moved = b"inserted 1\ninserted 2\ninserted 3\n" + vol
    for c_dir, t_dir, shown in ((b"\xff", b"\xfe", ("docs/\\xff/main.tex", "docs/\\xfe/main.tex")),
                                (b"\xff", b"\xef\xbf\xbd", ("docs/\\xff/main.tex", "docs/\\ufffd/main.tex")),
                                (b"\xef\xbf\xbd", b"\xff", ("docs/\\ufffd/main.tex", "docs/\\xff/main.tex"))):
        rows = [b"c%d" % i for i in range(1, 12)]
        rows[3] = b"see [main.tex:5](../%s/main.tex)" % t_dir
        target = b"docs/%s/main.tex" % t_dir
        citer = b"docs/%s/main.tex" % c_dir
        files = {target: vol, citer: b"\n".join(rows) + b"\n"}
        tip = dict(files)
        tip[target] = moved
        with _object_trees(files, tip) as (mod, repo, b, t):
            rc, out, seen = _run_seeing_texts(mod, repo, b, t)
        dec = lambda raw: raw.decode("utf-8", "surrogateescape")
        assert rc == 1 and "clean \u2014" not in out, (c_dir, t_dir, rc, out)
        assert seen == [(dec(citer), "see [main.tex:5](../%s/main.tex)" % dec(t_dir))], seen
        assert "pinned by: link target" in out, out
        assert "  %s:4  ->  %s:5   [SHIFTED]" % shown in out, out
    # A link to its own directory's main.tex -- there is none -- names nobody: it must not land
    # in the directory named U+FFFD. The bare name is shared, so the cite is advisory.
    target = b"docs/\xef\xbf\xbd/main.tex"
    files = {target: vol, b"papers/main.tex": b"".join(b"letter line %d\n" % i for i in range(1, 41)),
             b"docs/\xff/notes.md": b"see [main.tex:5](main.tex)\n"}
    tip = dict(files)
    tip[target] = moved
    with _object_trees(files, tip) as (mod, repo, b, t):
        rc, out, seen = _run_seeing_texts(mod, repo, b, t)
    assert rc == 0 and "[SHIFTED]" not in out and "AMBIGUOUS-BASENAME, 2 candidates" in out, out


def _blob(rows):
    return b"".join(r + b"\n" for r in rows)


_VOL_B = [b"vol line %d" % i for i in range(1, 15)]
_TOP_B = [b"inserted 1", b"inserted 2", b"inserted 3"] + _VOL_B
_LETTER_B = [b"letter line %d" % i for i in range(1, 41)]


def test_a_changed_citer_is_read_by_its_own_bytes():
    """#1079 reads a changed citer's re-pin from the citer's own base blob. Asked for as
    `<rev>:<path>`, a citer named `n.md<CR>` read `n.md` (git strips the CR) and one named
    `n.md<LF>x` read `n.md` too (git ends a request at its LF): the number found there
    'confirmed' a wrong re-pin -- exit 0 -- and with no `n.md` beside it the run aborted.
    A citer whose path is not UTF-8 was keyed by one decoding and read by another: its re-pin
    was never read, so a correct one read SHIFTED. And on macOS a citer named in NFD lost its
    re-pin to `git diff-tree`, which recomposed the path to NFC. Each must read as the ASCII
    control does: the wrong re-pin fires (from :9, whose content is now at :12), the correct
    one passes, and a cite the citer left alone fires. Each runs through a git that recomposes
    as macOS does (_recomposing), so the NFD case is armed on every platform. Fails at 239a44a74
    (CR, LF, 0xFF and NFD), and at 7f71bc71d, where git C-quoted these citers and no re-pin of
    theirs was read."""
    cite = lambda n: b"see `docs/vol/main.tex:%d`" % n
    twin = {b"docs/n.md": _blob([b"see `papers/main.tex:10`"]), b"papers/main.tex": _blob(_LETTER_B)}
    for citer in (b"docs/m.md", b"docs/n.md\r", b"docs/n.md\nx", b"docs/\xff/c.md", b"docs/e\xcc\x81/c.md"):
        for was, now, others, want, note in (
                (9, 13, twin, 1, "[SHIFTED] -- re-pinned from :9; base content is now at :12"),
                (9, 12, twin, 0, None),
                (5, 5, {}, 1, "[SHIFTED] -- base content is now at :8")):
            files = {**others, b"docs/vol/main.tex": _blob(_VOL_B), citer: _blob([cite(was), b"other"])}
            tip = {**files, b"docs/vol/main.tex": _blob(_TOP_B), citer: _blob([cite(now), b"other EDITED"])}
            with _object_trees(files, tip) as (mod, repo, b, t):
                rc, out, _ = _run_seeing_texts(mod, _recomposing(mod, repo), b, t)
            assert rc == want and "ABORT" not in out, (citer, was, now, rc, out)
            assert note is None or note in out, (citer, was, now, out)


def test_a_name_holding_a_newline_never_shifts_another_files_read():
    """Asked for as `<rev>:<path>`, a name holding a newline was two requests -- git reads one to
    the end of its line -- and each answered `missing`. A file the tip holds under such a name
    read `missing` itself (`docs/a<LF>b/main.tex`, read alone, as it sorts first), and one absent
    at base shifted every blob asked for after it in the same batch onto the answer meant for the
    one before (`docs/z<LF>b/main.tex`, batched ahead of papers/main.tex): the first that is
    really there aborted the run. Blobs are now asked for by object ID, and only those the tree
    holds. Fails at 7f71bc71d and at 239a44a74 (exit 2); the name with a space is the control.
    The batch is read directly too, so the shift stays pinned whatever order scan() reads in."""
    for added in (b"docs/a b/main.tex", b"docs/a\nb/main.tex", b"docs/z\nb/main.tex"):
        files = {b"docs/vol/main.tex": _blob(_VOL_B), b"papers/main.tex": _blob(_LETTER_B),
                 b"docs/c.md": _blob([b"see `docs/vol/main.tex:5`"])}
        tip = {**files, b"docs/vol/main.tex": _blob(_TOP_B), added: _blob([b"new"])}
        with _object_trees(files, tip) as (mod, repo, b, t):
            rc, out, _ = _run_seeing_texts(mod, repo, b, t)
        assert rc == 1 and "[SHIFTED]" in out, (added, out)
    files = {b"papers/main.tex": _blob(_LETTER_B)}
    with _object_trees(files, {**files, b"docs/a\nb/main.tex": _blob([b"new"])}) as (mod, repo, b, t):
        repo.load(b, ["docs/a\nb/main.tex", "papers/main.tex"])
        assert repo.blob(b, "docs/a\nb/main.tex") is None
        assert repo.blob(b, "papers/main.tex") == ["letter line %d" % i for i in range(1, 41)] + [""]


def test_a_link_whose_text_is_not_utf8_lands_on_its_own_file():
    """A link is resolved from the text of the citing line. Decoded with 'replace', a link into
    the directory named by the byte 0xFF named the directory really named U+FFFD: when that
    file moved, a false SHIFTED (exit 1) for a cite of a file that never changed. Fails at
    239a44a74 and at 7f71bc71d; the link into the U+FFFD directory is the control."""
    for link, want in ((b"\xff/main.tex", 0), (b"\xef\xbf\xbd/main.tex", 1)):
        files = {b"docs/\xef\xbf\xbd/main.tex": _blob(_VOL_B), b"docs/\xff/main.tex": _blob(_VOL_B),
                 b"docs/c.md": _blob([b"see [main.tex:5](%s)" % link])}
        tip = {**files, b"docs/\xef\xbf\xbd/main.tex": _blob(_TOP_B)}
        with _object_trees(files, tip) as (mod, repo, b, t):
            rc, out, _ = _run_seeing_texts(mod, repo, b, t)
        assert rc == want, (link, out)
        assert ("pinned by: link target" if want else "addressed-elsewhere=1") in out, (link, out)


def test_the_report_prints_each_path_in_a_form_of_its_own():
    """Distinct citers print distinct report lines, in ASCII, so two that look alike on screen
    print apart. A byte that is not UTF-8 printed as `\\xNN`, which is also how a C1 control
    character (U+0080-U+009F) printed, and what a name holding the text `\\xNN` printed as; an
    LF, and a name holding a backslash and an `n`, both printed `\\n` (239a44a74: 2 distinct
    lines of the first 5). A name in NFC and the same name in NFD, or with a Latin `a` and with
    a Cyrillic one, printed as the same text (28d2a1ad8). Each prints as written here."""
    citers = {b"docs/\x85.md": "docs/\\x85.md",
              b"docs/\xc2\x85.md": "docs/\\u0085.md",
              b"docs/\\x85.md": "docs/\\\\x85.md",
              b"docs/x\n.md": "docs/x\\n.md",
              b"docs/x\\n.md": "docs/x\\\\n.md",
              b"docs/caf\xc3\xa9.md": "docs/caf\\u00e9.md",
              b"docs/cafe\xcc\x81.md": "docs/cafe\\u0301.md",
              b"docs/p\xd0\xb0per.md": "docs/p\\u0430per.md",
              b"docs/paper.md": "docs/paper.md"}
    files = {b"docs/vol/main.tex": _blob(_VOL_B), **{c: _blob([b"see `docs/vol/main.tex:5`"]) for c in citers}}
    tip = {**files, b"docs/vol/main.tex": _blob(_TOP_B)}
    with _object_trees(files, tip) as (mod, repo, b, t):
        rc, out, seen = _run_seeing_texts(mod, repo, b, t)
    rows = [l for l in out.splitlines() if "  ->  docs/vol/main.tex:5   [SHIFTED]" in l]
    assert rc == 1 and len(seen) == len(citers) and all(r.isascii() for r in rows), (rows, out)
    assert sorted(rows) == sorted("  %s:1  ->  docs/vol/main.tex:5   [SHIFTED] -- base content is now at :8"
                                  % shown for shown in citers.values()), rows


def test_a_changed_file_named_not_utf8_keeps_its_repins():
    """A changed citer's re-pin is read from its base line, where the cite's leaf -- here the name
    of a file holding the byte 0xFF -- is looked for. Decoded with 'replace', the base line did
    not hold the leaf as the paths decode it, and the number was never recovered: a correct
    re-pin read SHIFTED (exit 1) and a wrong one onto a line that kept still read clean (exit
    0). Each must read as the ASCII control does. An ASCII leaf lost its re-pin the same way when
    another cite on the line had a cut-off character in its gap. Fails at 28d2a1ad8; at 239a44a74
    and 7f71bc71d the 0xFF cite was never collected (exit 0 for both re-pins)."""
    moved = _VOL_B[:4] + [b"inserted 1", b"inserted 2", b"inserted 3"] + _VOL_B[4:]   # :9 -> :12, :2 stays
    for target, also in ((b"docs/mn.tex", b""), (b"docs/m\xffn.tex", b""),
                         (b"docs/vol.md", b" and docs/vol.md\xe2\x82\xe2\x82:1")):
        for now, want, note in ((12, 0, "RE-PINNED=1 "),
                                (2, 1, "[SHIFTED] -- re-pinned from :9; base content is now at :12")):
            cite = lambda n: b"see `%s:%d`%s" % (target, n, also)
            files = {target: _blob(_VOL_B), b"docs/c.md": _blob([cite(9), b"other"])}
            tip = {target: _blob(moved), b"docs/c.md": _blob([cite(now), b"other EDITED"])}
            with _object_trees(files, tip) as (mod, repo, b, t):
                rc, out, _ = _run_seeing_texts(mod, repo, b, t)
            assert rc == want and note in out and "ABORT" not in out, (target, now, rc, out)


def test_a_cited_line_is_compared_as_its_own_bytes():
    """Decoded with 'replace', two lines that differ only in a byte that is not UTF-8 read as one:
    the cited line `caf<E9>` moved four lines down, `caf<E8>` took its address, and the cite held
    -- a clean exit 0. Blobs are decoded with surrogateescape, as the paths are, and the report
    prints such a byte as `\\xNN`: printed raw, a strict UTF-8 stdout cannot encode it and the
    report crashed (exit 2). Fails at 28d2a1ad8, 239a44a74 and 7f71bc71d (exit 0)."""
    base = [b"line 1", b"line 2", b"line 3", b"line 4", b"caf\xe9"] + _VOL_B[5:]
    tip = [b"inserted 1", b"inserted 2", b"inserted 3", b"line 1", b"caf\xe8", b"line 2", b"line 3",
           b"line 4", b"caf\xe9"] + _VOL_B[5:]
    files = {b"docs/vol/main.tex": _blob(base), b"docs/c.md": _blob([b"see `docs/vol/main.tex:5`"])}
    with _object_trees(files, {**files, b"docs/vol/main.tex": _blob(tip)}) as (mod, repo, b, t):
        rc, out, _ = _run_seeing_texts(mod, repo, b, t)
        cli = subprocess.run([sys.executable, str(_TOOL), b, t], capture_output=True, cwd=repo.cwd,
                             env=_git_free_env(PYTHONIOENCODING="utf-8"))
    assert rc == 1 and "[SHIFTED] -- base content is now at :9" in out, out
    text = cli.stdout.decode("utf-8")
    assert cli.returncode == 1 and "was: caf\\xe9" in text and "now: caf\\xe8" in text, text + cli.stderr.decode()


def test_a_line_holding_the_text_of_a_byte_escape_prints_apart_from_the_byte():
    """A SHIFTED row prints the cited line as it was and as it is now, a byte that is not UTF-8
    as `\\xNN`. A pair in which either line holds such a byte prints a backslash as `\\\\` too,
    and says so on a line of its own under the pair, so the byte 0xE9 and the four characters
    `\\xe9` print apart -- in the pair, whichever line holds the byte, and from a pair of two
    texts (`\\xe9` was, `\\\\xe9` now), which prints its backslashes as they are, as a pair of
    LaTeX lines does. Fails at e6f690dd7 (both lines print `caf\\xe9`), at 6a236a5d4 (the pair
    of two texts prints as the pair holding the byte does), and with the escaping keyed on the
    line that was alone (the pair whose byte is now prints two identical lines)."""
    note = "(escaped: \\xNN is a byte that is not UTF-8, \\\\ is one backslash)"
    for was, now, shown, escaped in (
            (b"caf\xe9", b"caf\\xe9", ("caf\\xe9", "caf\\\\xe9"), True),      # the byte was; its escape's text now
            (b"caf\\xe9", b"caf\xe9", ("caf\\\\xe9", "caf\\xe9"), True),      # the other way round
            (b"caf\\xe9", b"caf\\\\xe9", ("caf\\xe9", "caf\\\\xe9"), False)):  # two texts, no byte
        base = [b"line 1", b"line 2", b"line 3", b"line 4", was] + _VOL_B[5:]
        tip = [b"inserted 1", b"inserted 2", b"inserted 3", b"line 1", now, b"line 2", b"line 3",
               b"line 4", was] + _VOL_B[5:]
        files = {b"docs/vol/main.tex": _blob(base), b"docs/c.md": _blob([b"see `docs/vol/main.tex:5`"])}
        with _object_trees(files, {**files, b"docs/vol/main.tex": _blob(tip)}) as (mod, repo, b, t):
            rc, out, _ = _run_seeing_texts(mod, repo, b, t)
        assert rc == 1 and "was: %s\n" % shown[0] in out and "now: %s\n" % shown[1] in out, out
        assert (note in out) == escaped, (was, now, out)
    base = [b"line 1", b"\\label{x}", b"line 3", b"line 4", b"\\section{a}"] + _VOL_B[5:]
    files = {b"docs/vol/main.tex": _blob(base), b"docs/c.md": _blob([b"see `docs/vol/main.tex:5`"])}
    tip = _blob([b"inserted 1", b"inserted 2", b"inserted 3"] + base)
    with _object_trees(files, {**files, b"docs/vol/main.tex": tip}) as (mod, repo, b, t):
        rc, out, _ = _run_seeing_texts(mod, repo, b, t)
    assert rc == 1 and "was: \\section{a}\n" in out and "now: \\label{x}\n" in out and "(escaped:" not in out, out


def test_a_cut_off_character_counts_as_one_in_a_cite_and_a_link():
    """Decoded with 'replace', a cut-off multi-byte character (the bytes e2 80) was one U+FFFD;
    with surrogateescape it is two characters, one per byte. A cite allows three characters
    between its path and its `:NN`, and a link's text may run 120 past its cite, so counted byte
    by byte two such characters dropped a plain cite (a clean exit 0), and seventy dropped a
    link to its shared bare name (advisory, exit 0). Each must read as 'replace' read it, as
    239a44a74 did. Fails at 28d2a1ad8."""
    cut = b"\xe2\x80"
    files = {b"docs/vol/main.tex": _blob(_VOL_B), b"docs/c.md": _blob([b"see docs/vol/main.tex" + cut * 2 + b":5"])}
    with _object_trees(files, {**files, b"docs/vol/main.tex": _blob(_TOP_B)}) as (mod, repo, b, t):
        rc, out, _ = _run_seeing_texts(mod, repo, b, t)
    assert rc == 1 and "[SHIFTED]" in out, out
    files = {b"docs/x/main.tex": _blob(_VOL_B), b"docs/y/main.tex": _blob(_VOL_B),
             b"docs/c/c.md": _blob([b"see [main.tex:5 " + cut * 70 + b"](../x/main.tex)"])}
    with _object_trees(files, {**files, b"docs/x/main.tex": _blob(_TOP_B)}) as (mod, repo, b, t):
        rc, out, _ = _run_seeing_texts(mod, repo, b, t)
    assert rc == 1 and "pinned by: link target" in out, out


def test_a_cut_off_run_counts_as_replace_counts_it():
    """BAD_UNIT reads a run of bytes that are not UTF-8 in the units 'replace' makes of it, one
    U+FFFD per maximal subpart of an ill-formed sequence (the longest start of a well-formed
    character, or else one byte): every string of up to four bytes drawn from the bytes at the
    edges of UTF-8's ranges counts the same both ways. So three lone 0xFF bytes (or three cut-off
    characters) fit a cite's gap and four do not, and 120 fit a link's text and 121 do not: a
    run counted as one unit would fit either, and cut-off characters counted byte by byte would
    fit neither. And a long run that fails to match does not backtrack (the group is atomic):
    run in a child process, first, it must finish within 30 s, where a BAD_UNIT that is not
    atomic re-splits the run every way and never finishes (in 6a236a5d4's order the 121-unit
    link bound ran first, in this process, and hung). Needs BAD_UNIT, new in round 6."""
    import itertools

    mod = _load_module()
    unit = re.compile(r"(?:%s|[^\udc80-\udcff])" % mod.BAD_UNIT, re.S)
    edges = [0x41, 0x80, 0x8f, 0x90, 0x9f, 0xa0, 0xbf, 0xc0, 0xc2, 0xdf, 0xe0, 0xe1, 0xec, 0xed, 0xee,
             0xef, 0xf0, 0xf1, 0xf3, 0xf4, 0xf5, 0xff]
    for n in range(1, 5):
        for seq in itertools.product(edges, repeat=n):
            raw = bytes(seq)
            assert len(unit.findall(raw.decode("utf-8", "surrogateescape"))) == len(raw.decode("utf-8", "replace")), raw
    child = ("import importlib.util, sys\n"
             "spec = importlib.util.spec_from_file_location('gate', sys.argv[1])\n"
             "mod = importlib.util.module_from_spec(spec)\n"
             "spec.loader.exec_module(mod)\n"
             "run = '[main.tex:5 ' + '\\udcf1\\udc80' * 4000\n"
             "assert mod.LINK_TAIL.match(run, len('[main.tex:5')) is None\n"
             "assert not mod.leaf_cites('main.tex' + '\\udcf1\\udc80' * 4000 + ':5', 'main.tex')\n")
    try:
        r = subprocess.run([sys.executable, "-c", child, str(_TOOL)], capture_output=True, timeout=30,
                           env=_git_free_env())
    except subprocess.TimeoutExpired:
        raise AssertionError("a cut-off run that fails to match still backtracks after 30 s")
    assert r.returncode == 0, r.stderr.decode("utf-8", "replace")
    for gap, collected in ((b"\xff" * 3, True), (b"\xe2\x80" * 3, True), (b"\xff" * 4, False),
                           (b"\xe2\x80" * 4, False)):
        line = (b"see docs/vol/main.tex" + gap + b":5").decode("utf-8", "surrogateescape")
        assert bool(mod.leaf_cites(line, "main.tex")) == collected, gap
    for char in ("\udcff", "\udce2\udc80"):
        for n, linked in ((120, True), (121, False)):
            text = "[main.tex:5" + char * n + "](../x/main.tex)"
            assert (mod.LINK_TAIL.match(text, len("[main.tex:5")) is not None) == linked, (ascii(char), n)


def test_the_self_gate_asks_this_python_to_read_a_cut_off_character_as_one():
    """Every run asks this Python's `re` to read each of CUT_OFF's shapes of ill-formed byte as
    'replace' did, at the bounds of a cite's gap and of a link's text (bad_unit_verdict()): BAD_UNIT is an
    atomic group, new in 3.11 (CPython's later matching fixes, gh-100061 and gh-106052, were to
    possessive quantifiers, which it does not use). Here the patterns are swapped for ones that count
    otherwise -- byte by byte in the gap, a whole run as one in the link -- and the check names
    the first bound each misreads; and for one whose group is not atomic, which the check names
    at once, in a child given 30 s, where 6a236a5d4's check backtracked through its 121-character
    link for good. And for a `re` that keeps the group atomic on its own but backtracks into it
    inside a bounded repetition, as the patterns hold it (here re's parser turns each such group
    into a plain one), which the check names at once too, where 903cbf151's check asked the group
    on its own, passed, and hung on the link; and for a group that reads e2 80 as two characters,
    which 903cbf151 called not atomic. And for three `re`s wrong only in some repetitions: one that
    backtracks into the group only beside a negated class, as the patterns hold it, which
    4d0bd75ff's check (asking beside a literal `x`) passed before it hung on the link; one that
    backtracks only in a repetition of more than three, named at the bound of 120 (without that
    bound the check hangs); and one that reads e2 80 as two only in a repetition, which 4d0bd75ff
    called not atomic. And for two more: one that, only in a repetition of more than three, both
    backtracks into the group and tries its alternatives last-first, on whose 240-character run
    568cd4e90's check hung (it asked that run before the group's atomicity; it now asks one pair,
    then atomicity, and names it at once); and one that backtracks only beside a negated class with
    no category in it (LINK_ALT's, not GAP_ALT's, which holds `\\s`), which pins the check's LINK_ALT
    bound -- asked beside GAP_ALT at 120, it passes and hangs on the link. A `re` that backtracked
    only inside LINK_TAIL's own pattern is beyond any such probe (bad_unit_verdict()'s docstring).
    New in round 7."""
    mod = _load_module()
    assert mod.bad_unit_verdict() == "as replace"
    real = mod.PAT_TMPL, mod.LINK_TAIL
    mod.PAT_TMPL = mod.PAT_TMPL_PER_BYTE
    assert mod.bad_unit_verdict() == "a cite gap of 3 x e180 dropped", mod.bad_unit_verdict()
    mod.PAT_TMPL, mod.LINK_TAIL = real[0], mod.LINK_TAIL_PER_BYTE
    assert mod.bad_unit_verdict() == "a link text of 120 x e180 not read", mod.bad_unit_verdict()
    mod.PAT_TMPL, mod.LINK_TAIL = real[0], re.compile(r"(?:[\udc80-\udcff]+|[^\[\]\udc80-\udcff]){0,120}\]\(([^)\s]+)\)")
    assert mod.bad_unit_verdict() == "a link text of 121 x 80 read", mod.bad_unit_verdict()
    child = ("import importlib.util, re, sys\n"
             "spec = importlib.util.spec_from_file_location('gate', sys.argv[1])\n"
             "mod = importlib.util.module_from_spec(spec)\n"
             "spec.loader.exec_module(mod)\n"
             "loose = mod.BAD_UNIT.replace('(?>', '(?:', 1)\n"
             "mod.PAT_TMPL = mod.PAT_TMPL.replace(mod.BAD_UNIT, loose)\n"
             "mod.LINK_TAIL = re.compile(mod.LINK_TAIL.pattern.replace(mod.BAD_UNIT, loose))\n"
             "mod.BAD_UNIT = loose\n"
             "print(mod.bad_unit_verdict())\n")
    try:
        r = subprocess.run([sys.executable, "-c", child, str(_TOOL)], capture_output=True, timeout=30,
                           env=_git_free_env())
    except subprocess.TimeoutExpired:
        raise AssertionError("the cut-off check still runs its long link on a BAD_UNIT that is not atomic")
    assert r.stdout.strip() == b"BAD_UNIT is not atomic here: e2 80 was split to match a second 80", (
        r.stdout, r.stderr[-400:])
    child = ("import importlib.util, sys\n"
             "import re._constants as C, re._parser as P\n"
             "parse = P.parse\n"
             "def loosen(sub, inside):\n"
             "    for i, (op, av) in enumerate(sub.data):\n"
             "        if op is C.ATOMIC_GROUP:\n"
             "            loosen(av, inside)\n"
             "            if inside:\n"
             "                sub.data[i] = (C.SUBPATTERN, (None, 0, 0, av))\n"
             "        elif op in (C.MAX_REPEAT, C.MIN_REPEAT):\n"
             "            loosen(av[2], True)\n"
             "        elif op is C.SUBPATTERN:\n"
             "            loosen(av[3], inside)\n"
             "        elif op is C.BRANCH:\n"
             "            for branch in av[1]:\n"
             "                loosen(branch, inside)\n"
             "def loose(*a, **k):\n"
             "    p = parse(*a, **k)\n"
             "    loosen(p, False)\n"
             "    return p\n"
             "P.parse = loose\n"
             "spec = importlib.util.spec_from_file_location('gate', sys.argv[1])\n"
             "mod = importlib.util.module_from_spec(spec)\n"
             "spec.loader.exec_module(mod)\n"
             "print(mod.bad_unit_verdict())\n")
    try:
        r = subprocess.run([sys.executable, "-c", child, str(_TOOL)], capture_output=True, timeout=30,
                           env=_git_free_env())
    except subprocess.TimeoutExpired:
        raise AssertionError("the cut-off check still runs its long link on a group that backtracks in a repetition")
    assert r.stdout.strip() == (b"BAD_UNIT is not atomic in a repetition of up to 3 here: e2 80 was split to "
                                b"match a second 80"), (r.stdout, r.stderr[-400:])
    # three more `re`s, each wrong only inside some repetitions: (1) the group backtracks only in a
    # repetition whose branch holds a negated class, as both patterns' do; (2) it backtracks only in
    # one whose maximum is above three; (3) it stays atomic but reads e2 80 as two characters in a
    # repetition (it keeps only its catch-all there)
    tmpl = ("import importlib.util, sys\n"
            "import re._constants as C, re._parser as P\n"
            "parse = P.parse\n"
            "def negated(sub):\n"
            "    for op, av in sub.data:\n"
            "        if op is C.IN and av and av[0][0] is C.NEGATE:\n"
            "            return True\n"
            "        if op is C.BRANCH and any(negated(b) for b in av[1]):\n"
            "            return True\n"
            "        if op is C.SUBPATTERN and negated(av[3]):\n"
            "            return True\n"
            "    return False\n"
            "def nocat(sub):\n"
            "    for op, av in sub.data:\n"
            "        if op is C.IN and av and av[0][0] is C.NEGATE and not any(o is C.CATEGORY for o, _ in av):\n"
            "            return True\n"
            "        if op is C.BRANCH and any(nocat(b) for b in av[1]):\n"
            "            return True\n"
            "        if op is C.SUBPATTERN and nocat(av[3]):\n"
            "            return True\n"
            "    return False\n"
            "def loosen(sub, inside):\n"
            "    for i, (op, av) in enumerate(sub.data):\n"
            "        if op is C.ATOMIC_GROUP:\n"
            "            loosen(av, inside)\n"
            "            if inside:\n"
            "                sub.data[i] = %s\n"
            "        elif op in (C.MAX_REPEAT, C.MIN_REPEAT):\n"
            "            loosen(av[2], %s)\n"
            "        elif op is C.SUBPATTERN:\n"
            "            loosen(av[3], inside)\n"
            "        elif op is C.BRANCH:\n"
            "            for branch in av[1]:\n"
            "                loosen(branch, inside)\n"
            "def loose(*a, **k):\n"
            "    p = parse(*a, **k)\n"
            "    loosen(p, False)\n"
            "    return p\n"
            "P.parse = loose\n"
            "spec = importlib.util.spec_from_file_location('gate', sys.argv[1])\n"
            "mod = importlib.util.module_from_spec(spec)\n"
            "spec.loader.exec_module(mod)\n"
            "print(mod.bad_unit_verdict())\n")
    plain = "(C.SUBPATTERN, (None, 0, 0, av))"
    for how, inside, want in (
            (plain, "inside or negated(av[2])",
             b"BAD_UNIT is not atomic in a repetition of up to 3 here: e2 80 was split to match a second 80"),
            (plain, "inside or av[1] > 3",
             b"BAD_UNIT is not atomic in a repetition of up to 120 here: e2 80 was split to match a second 80"),
            ("(C.ATOMIC_GROUP, P.SubPattern(av.state, list(av.data[0][1][1][-1].data)))", "True",
             b"BAD_UNIT does not read e2 80 as one character in a repetition of up to 3 here"),
            ("(C.SUBPATTERN, (None, 0, 0, P.SubPattern(av.state, [(C.BRANCH, (av.data[0][1][0], "
             "av.data[0][1][1][::-1]))])))", "inside or av[1] > 3",
             b"BAD_UNIT does not read e2 80 as one character in a repetition of up to 120 here"),
            (plain, "inside or nocat(av[2])",
             b"BAD_UNIT is not atomic in a repetition of up to 120 here: e2 80 was split to match a second 80")):
        try:
            r = subprocess.run([sys.executable, "-c", tmpl % (how, inside), str(_TOOL)], capture_output=True,
                               timeout=30, env=_git_free_env())
        except subprocess.TimeoutExpired:
            raise AssertionError("the cut-off check still runs its long link on a group a repetition (%s) loosens"
                                 % inside)
        assert r.stdout.strip() == want, (inside, r.stdout, r.stderr[-400:])
    alts = mod.BAD_UNIT[3:-1].split("|")
    two = "(?>" + "|".join(alts[:2] + alts[3:]) + ")"           # e1-ec, ee, ef dropped: e2 80 is two
    real = mod.BAD_UNIT, mod.PAT_TMPL, mod.LINK_TAIL
    mod.PAT_TMPL, mod.LINK_TAIL = real[1].replace(real[0], two), re.compile(real[2].pattern.replace(real[0], two))
    mod.BAD_UNIT = two
    try:
        assert mod.bad_unit_verdict() == "BAD_UNIT does not read e2 80 as one character here", mod.bad_unit_verdict()
    finally:
        mod.BAD_UNIT, mod.PAT_TMPL, mod.LINK_TAIL = real


def test_the_cut_off_check_catches_misreadings_of_bad_unit_at_every_edge():
    """bad_unit_verdict() asks this Python's `re` about every byte alone and before 80, every lead
    before each edge of a continuation range, and each four-byte lead at length three (CUT_OFF;
    shapes UTF-8 reads as a character are left out). So a `re` that misread BAD_UNIT in any of
    these 64 one-edit ways fails the self-gate. 24 change a whole part: an alternative dropped
    (7), a quantifier read lazily or as one length (7), a second byte's range or a lead's class
    widened past its edge (8), an alternative for a two-byte lead with its continuation, the
    catch-all tried first. 40 move an edge: each range's inner end (18), a range widened one step
    (3) or to c0 (6), a lead class's end dropped (6), a byte added to a lead class (c1, f0, f8, ff)
    or dropped from inside one (eb, f2), and a lone continuation byte (ab) dropped from the
    catch-all. The last ten pin CUT_OFF's own rules: drop the lone continuation bytes 81-bf (each
    is asked alone and before 80, and either shape catches the ab mutant), the edges 90 or a0, or
    the third byte 80 of the four-byte shapes, and one of them passes. 6a236a5d4 asked
    about five shapes, which entered three of the seven alternatives (f0's only in its long
    form): 19 of the first 24 passed it. 903cbf151 asked about 18: none of the first 24 passed
    it, and 24 of the next 30 did. Every lead and every lone byte is asked one by one; only a fault
    that drops a byte from inside a continuation range (a second or a third byte's) is not asked
    about (bad_unit_verdict()'s docstring)."""
    mod = _load_module()
    bad, pat, link = mod.BAD_UNIT, mod.PAT_TMPL, mod.LINK_TAIL.pattern
    assert bad.startswith("(?>") and bad.endswith(")") and bad in pat and bad in link, bad
    alts = bad[3:-1].split("|")
    assert len(alts) == 7, alts
    edits = [alts[:k] + alts[k + 1:] for k in range(7)]
    for k in (3, 4):                                      # f0 / f4, cut off after two or three bytes
        edits += [alts[:k] + [alts[k] + "?"] + alts[k + 1:], alts[:k] + [alts[k][:-1]] + alts[k + 1:]]
    edits += [alts[:5] + [alts[5] + "?"] + alts[6:]]
    edits += [alts[:5] + [alts[5].replace("{1,2}", q)] + alts[6:] for q in ("{1}", "{2}")]
    for k, old, new in ((0, r"[\udca0-", r"[\udc80-"), (1, r"-\udc9f]", r"-\udcbf]"),
                        (2, r"[\udce1-", r"[\udce0-"),
                        (2, r"[\udce1-\udcec\udcee\udcef]", r"[\udce1-\udcef]"),
                        (3, r"[\udc90-", r"[\udc80-"), (4, r"-\udc8f]", r"-\udcbf]"),
                        (5, r"[\udcf1-", r"[\udcf0-"), (5, r"-\udcf3]", r"-\udcf5]")):
        assert alts[k].count(old) == 1, (k, old)
        edits.append(alts[:k] + [alts[k].replace(old, new)] + alts[k + 1:])
    edits.append(alts[:6] + [r"[\udcc0-\udcdf][\udc80-\udcbf]"] + alts[6:])
    edits.append(alts[6:] + alts[:6])
    assert len(edits) == 24
    for k, old, new in ((0, r"-\udcbf]", r"-\udcbe]"), (1, r"[\udc80-", r"[\udc81-"), (1, r"-\udc9f]", r"-\udc9e]"),
                        (2, r"[\udc80-\udcbf]", r"[\udc80-\udcbe]"), (3, r"[\udc90-\udcbf]", r"[\udc90-\udcbe]"),
                        (3, r"[\udc80-\udcbf]?", r"[\udc80-\udcbe]?"), (4, r"[\udc80-\udc8f]", r"[\udc81-\udc8f]"),
                        (4, r"-\udc8f]", r"-\udc8e]"), (4, r"[\udc80-\udcbf]?", r"[\udc80-\udcbe]?"),
                        (5, r"[\udc80-\udcbf]", r"[\udc80-\udcbe]"), (6, r"[\udc80-", r"[\udc81-"),
                        (6, r"-\udcff]", r"-\udcfe]"),                         # a range's inner end (12)
                        (0, r"-\udcbf]", r"-\udcc0]"), (2, r"[\udc80-\udcbf]", r"[\udc80-\udcc0]"),
                        (3, r"[\udc90-\udcbf]", r"[\udc90-\udcc0]"), (3, r"[\udc80-\udcbf]?", r"[\udc80-\udcc0]?"),
                        (4, r"[\udc80-\udcbf]?", r"[\udc80-\udcc0]?"),
                        (5, r"[\udc80-\udcbf]", r"[\udc80-\udcc0]"),                 # widened to c0 (6)
                        (2, r"[\udce1-", r"[\udce2-"), (2, r"-\udcec", r"-\udceb"),
                        (2, r"\udcee\udcef]", r"\udcef]"), (2, r"\udcee\udcef]", r"\udcee]"),
                        (5, r"[\udcf1-", r"[\udcf2-"), (5, r"-\udcf3]", r"-\udcf2]"),  # a lead class's end (6)
                        (2, r"[\udce1-", r"[\udcc1\udce1-"), (2, r"\udcef]", r"\udcef\udcf0]"),
                        (5, r"-\udcf3]", r"-\udcf3\udcf8]"), (2, r"\udcef]", r"\udcef\udcff]"),
                        (2, r"[\udce1-\udcec", r"[\udce1-\udcea\udcec"),
                        (5, r"[\udcf1-\udcf3]", r"[\udcf1\udcf3]"),                   # added (4), dropped (2)
                        (0, r"[\udca0-", r"[\udca1-"), (3, r"[\udc90-", r"[\udc91-"),
                        (3, r"[\udc80-\udcbf]?", r"[\udc81-\udcbf]?"), (4, r"[\udc80-\udcbf]?", r"[\udc81-\udcbf]?"),
                        (2, r"[\udc80-\udcbf]", r"[\udc81-\udcbf]"), (5, r"[\udc80-\udcbf]", r"[\udc81-\udcbf]"),
                        (1, r"-\udc9f]", r"-\udca0]"), (4, r"-\udc8f]", r"-\udc90]"),
                        (0, r"[\udca0-", r"[\udc9f-"),                             # inner ends (6), one step out (3)
                        (6, r"[\udc80-\udcff]", r"[\udc80-\udcaa\udcac-\udcff]")):  # a byte dropped from inside
        assert alts[k].count(old) == 1, (k, old)
        edits.append(alts[:k] + [alts[k].replace(old, new)] + alts[k + 1:])
    assert len(edits) == 64 and mod.bad_unit_verdict() == "as replace"
    for edit in edits:
        mutant = "(?>" + "|".join(edit) + ")"
        mod.PAT_TMPL, mod.LINK_TAIL = pat.replace(bad, mutant), re.compile(link.replace(bad, mutant))
        assert mod.bad_unit_verdict() != "as replace", ascii(mutant)


def test_an_object_store_tree_that_does_not_hold_its_files_is_refused():
    """_object_tree() reads its tree back and refuses one that does not hold exactly the
    fixture's files: a builder that loses a file -- as a scratch index did under the split-index
    config on git 2.40 and later -- is a FixtureError, which ends the run at exit 2, never a
    fixture that quietly tests less. The first `git mktree` call is handed one row fewer than
    _object_tree() wrote, and then two rows whose blob IDs are swapped: the same names, the wrong
    contents. A check of the names alone passes the second. Needs the mktree builder, new in
    round 6 (e6f690dd7)."""
    mod = _load_module()

    def lose(rows):
        return rows[1:]

    def swap(rows):
        (m0, t0, n0), (m1, t1, n1) = (r.partition(b"\t") for r in rows[:2])
        oid = lambda m: m.rsplit(b" ", 1)[1]
        return [m0.replace(oid(m0), oid(m1)) + t0 + n0, m1.replace(oid(m1), oid(m0)) + t1 + n1] + rows[2:]

    with mod.fixture_repo([], []) as (repo, _, _t):
        for how, held in ((lose, 1), (swap, 0)):
            class Lossy(mod.Repo):
                done = False

                def raw(self, *a, stdin=None):
                    if "mktree" in a and not self.done:
                        self.done = True
                        stdin = b"".join(r + b"\0" for r in how([r for r in stdin.split(b"\0") if r]))
                    return super().raw(*a, stdin=stdin)

            lossy = Lossy(cwd=repo.cwd, scrub_env=True)
            lossy.env = dict(repo.env)
            try:
                mod._object_tree(lossy, {"docs/a:1.md": ["a"], "docs/b:2.md": ["b"]})
            except mod.FixtureError as exc:
                assert "holds %d of the fixture's 2 files" % held in str(exc), (how.__name__, exc)
            else:
                raise AssertionError("%s: a tree that does not hold the fixture was taken for it" % how.__name__)


def test_an_older_python_is_refused_with_exit_2():
    """BAD_UNIT's atomic group is new in Python 3.11: compiled on 3.10 it raised at import, before
    guarded() could catch it, and the uncaught exception exited 1 -- the verdict "a pinned cite
    moved". With no venv found, the Makefile falls back to `python3` on PATH, which on macOS is
    3.9. The gate refuses an older Python with exit 2 before anything else runs. Here 3.11 poses
    as 3.10: sys.version_info says so, and `re` refuses an atomic group as 3.10's does, so a
    guard placed after BAD_UNIT's first compile exits 1 here as it would on 3.10. The module must
    also parse in 3.8's grammar (ast's feature_version, which checks what it can): syntax new in
    3.9 to 3.11 would stop an older Python before the guard ran. A real python3.8 to 3.10 on
    PATH, if there is one, is run as well. Fails at e6f690dd7 (exit 1: with no guard, LINK_TAIL's
    compile raises at import; under 6a236a5d4's version of this test its self-gate ran and
    passed, exit 0), and with the guard moved below the patterns or into the __main__ block (exit
    1; 6a236a5d4's version of this test passed both)."""
    import ast
    import shutil

    child = ("import re, runpy, sys\n"
             "sys.version_info = (3, 10, 14, 'final', 0)\n"
             "compiled = re._compile\n"
             "def older(pattern, flags):\n"
             "    if isinstance(pattern, str) and '(?>' in pattern:\n"
             "        raise re.error('unknown extension ?>')\n"
             "    return compiled(pattern, flags)\n"
             "re._compile = older\n"
             "sys.argv = [sys.argv[1], '--selftest']\n"
             "runpy.run_path(sys.argv[0], run_name='__main__')\n")
    r = subprocess.run([sys.executable, "-c", child, str(_TOOL)], capture_output=True, timeout=600,
                       env=_git_free_env())
    assert r.returncode == 2 and b"needs Python 3.11 or later, this is 3.10" in r.stdout, (
        r.returncode, r.stdout[-400:], r.stderr[-400:])
    ast.parse(_TOOL.read_text(encoding="utf-8"), feature_version=(3, 8))
    for name in ("python3.10", "python3.9", "python3.8", "/usr/bin/python3"):
        py = shutil.which(name)
        v = py and subprocess.run([py, "-c", "import sys; print('%d.%d' % sys.version_info[:2])"],
                                  capture_output=True, timeout=60, env=_git_free_env())
        if not v or v.returncode != 0 or tuple(int(x) for x in v.stdout.decode().split(".")) >= (3, 11):
            continue
        r = subprocess.run([py, str(_TOOL), "--selftest"], capture_output=True, timeout=600, env=_git_free_env())
        assert r.returncode == 2 and b"needs Python 3.11 or later, this is " + v.stdout.strip() in r.stdout, (
            py, r.returncode, r.stdout[-400:], r.stderr[-400:])


def test_the_nfd_probes_are_armed_where_git_never_recomposes():
    """The GREP probes run through Recomposing, git as macOS runs it, so dropping the citer grep's
    or hunks()' precompose pin fails the self-gate on every platform -- on Linux CI only because
    of it, as git compiles its recomposition only for macOS. Each pin is dropped here in a copy
    of the gate's source, with nothing handed git in NFC (the MUTATE keys do that, and so arm
    their probes without Recomposing): its NFD probe must change verdict. On Linux this fails on
    a grep_case_verdict() that runs the scan on the plain repo, which 6a236a5d4's tests let
    pass."""
    import tempfile

    src = _TOOL.read_text(encoding="utf-8")
    for probe, old, new in (
            ("changed file named in NFD", "        exact = ('-c', 'core.precomposeUnicode=false')\n", "        exact = ()\n"),
            ("changed citer named in NFD", "                pin, spec = ('-c', 'core.precomposeUnicode=false'), path\n",
             "                pin, spec = (), path\n")):
        assert src.count(old) == 1, old
        with tempfile.TemporaryDirectory(prefix="inbound-cite-unpinned-") as d:
            copy = Path(d) / "unpinned.py"
            copy.write_text(src.replace(old, new), encoding="utf-8")
            spec = importlib.util.spec_from_file_location("inbound_cite_unpinned", copy)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            assert mod.grep_case_verdict(probe) != mod.GREP_WANT, probe


def test_a_changed_file_named_in_nfd_is_looked_for_as_its_own_bytes():
    """git on macOS recomposes an argument in NFD, the citer grep's leaf included: a changed file
    named in NFD was looked for in NFC, which no cite of it holds, and the run printed a clean
    exit 0 that read none of its cites. The grep is pinned against recomposition. Run through
    a git that recomposes as macOS does (_recomposing), so it is armed on every platform. Fails
    at 28d2a1ad8."""
    target = b"docs/vol/cafe\xcc\x81.tex"
    files = {target: _blob(_VOL_B), b"docs/c.md": _blob([b"see `%s:5`" % target])}
    with _object_trees(files, {**files, target: _blob(_TOP_B)}) as (mod, repo, b, t):
        rc, out, seen = _run_seeing_texts(mod, _recomposing(mod, repo), b, t)
    assert rc == 1 and "[SHIFTED]" in out and len(seen) == 1, (rc, seen, out)


def test_two_files_named_alike_but_for_a_byte_not_utf8_stay_two():
    """A bare cite of main.tex names two files: one in directory 0xFF, which moves, and one in
    directory 0xFE, which keeps still. Decoded with 'replace', both were `docs/<U+FFFD>/main.tex`:
    asked for by that name, git found neither and the run aborted (exit 2), and read as one
    candidate the bare cite would have gated. Each is its own candidate: the cite is AMBIGUOUS,
    advisory, exit 0. Fails at 239a44a74 and at 7f71bc71d (exit 2)."""
    files = {b"docs/\xff/main.tex": _blob(_VOL_B), b"docs/\xfe/main.tex": _blob(_VOL_B),
             b"c.md": _blob([b"a bare `main.tex:5` names two files"])}
    with _object_trees(files, {**files, b"docs/\xff/main.tex": _blob(_TOP_B)}) as (mod, repo, b, t):
        rc, out, _ = _run_seeing_texts(mod, repo, b, t)
    assert rc == 0 and "AMBIGUOUS-BASENAME, 2 candidates" in out and "ABORT" not in out, out


def test_a_work_tree_under_a_directory_not_utf8_is_found():
    """top_level_repo() takes the run's working directory from `rev-parse --show-toplevel`,
    decoded by Repo.checked() one string per byte path. Decoded with 'replace', it named a
    directory that does not exist, and the first git call raised: every run from such a work
    tree crashed (exit 2). Skipped where the filesystem refuses the name (APFS), or stores it as
    another (HFS+ writes the byte 0xFF as `%FF`, so the name git prints is ASCII: no decoding is
    tested, and comparing it with the bytes asked for failed a correct gate); it runs, and passes,
    on Linux CI. Fails at 239a44a74 and 7f71bc71d by reading the code: no filesystem
    the review could reach takes the name."""
    import os
    import shutil
    import tempfile

    mod = _load_module()
    tmp = tempfile.mkdtemp(prefix="inbound-cite-dir-")
    top = os.path.join(os.fsencode(tmp), b"\xff")
    saved, here = dict(os.environ), os.getcwd()
    try:
        try:
            os.mkdir(top)
        except OSError:
            raise unittest.SkipTest("this filesystem refuses a name that is not UTF-8")
        if os.listdir(os.fsencode(tmp)) != [b"\xff"]:                  # HFS+ stores the byte as %FF
            raise unittest.SkipTest("this filesystem stores a name that is not UTF-8 as another name")
        subprocess.run(["git", "init", "-q", "--template="], cwd=top, env=_git_free_env(), check=True)
        os.mkdir(os.path.join(top, b"sub"))
        for key in [k for k in os.environ if k.startswith("GIT_")]:
            del os.environ[key]
        os.chdir(os.path.join(top, b"sub"))
        repo = mod.top_level_repo()
        assert repo.checked("rev-parse", "--is-inside-work-tree").strip() == "true"
        assert os.path.realpath(os.fsencode(repo.cwd)) == os.path.realpath(top), repo.cwd
    finally:
        os.chdir(here)
        os.environ.clear()
        os.environ.update(saved)
        shutil.rmtree(tmp, ignore_errors=True)


def test_a_read_that_fails_part_way_leaves_the_rest_unread_not_absent():
    """load() records a path only once its answer is read. 28d2a1ad8 recorded every path asked
    for as absent before the read, so after a GateError a Repo used again read a blob its tree
    holds as absent. No shipped caller reuses one; this pins the rule for any that would."""
    mod = _load_module()
    with mod.fixture_repo(["explicit-B"], [mod.B]) as (fixture, b, t):
        class FailsOnce(mod.Repo):
            failed = False

            def raw(self, *a, stdin=None):
                if "cat-file" in a and not self.failed:
                    self.failed, self.err = True, "fatal: unable to stream"
                    return 128, b""
                return super().raw(*a, stdin=stdin)

        repo = FailsOnce(cwd=fixture.cwd, scrub_env=True)
        try:
            repo.load(b, [mod.A, mod.B])
        except mod.GateError:
            pass
        else:
            raise AssertionError("the failed read did not abort")
        assert repo.blob(b, mod.B) == ["vol1 line %d" % i for i in range(1, 15)] + [""]


def test_a_fixture_some_filesystem_would_not_write_as_its_bytes_goes_to_the_object_store():
    """_store_only routes a fixture to the object store when some filesystem's work tree would
    not hold it as written: a name that is not printable ASCII (a byte that is not UTF-8, a
    non-ASCII character, a control character), a name holding any of `:*?<>|"\\`, which Linux's
    vfat driver refuses, and a line holding a byte that is not UTF-8, which a text file written
    as UTF-8 cannot. Needs _store_only, from 28d2a1ad8, and fails there (the vfat characters but
    the colon, and the line)."""
    mod = _load_module()
    for path in ("docs/\udcff/c.md", "docs/not\u00e9s.md", "docs/n.md\r", "docs/a\nb.md", "docs/\x1b.md",
                 "docs/a:b.md", "docs/a*b.md", "docs/a?b.md", "docs/a<b.md", "docs/a>b.md", "docs/a|b.md",
                 'docs/a"b.md', "docs/a\\b.md"):
        assert mod._store_only({"docs/plain.md": ["x"], path: ["x"]}), ascii(path)
    assert mod._store_only({"docs/plain.md": ["a cut-off \udce2\udc80 character"]})
    assert not mod._store_only({"docs/plain.md": ["caf\u00e9"], "src/notes[1].md": ["x"],
                                "src/-dash_mod.py": ["x"], "a b/c.md": ["x"]})


def test_an_object_store_tree_holds_its_files_whatever_the_index_config():
    """`core.splitIndex = true` with `feature.manyFiles = true` in ~/.gitconfig makes a scratch
    index's `write-tree` return the EMPTY tree, exit 0, on git 2.40 and later. _object_tree builds
    with `git mktree`, which no index setting reaches, and reads its tree back. Skipped where the
    trigger leaves a scratch index's tree alone (git before 2.40). Needs _object_tree, from
    239a44a74, and fails there and at 28d2a1ad8, whose builder used a scratch index and took the
    empty tree."""
    import os
    import shutil
    import tempfile

    mod = _load_module()
    saved = dict(os.environ)
    home = tempfile.mkdtemp(prefix="inbound-cite-home-")
    try:
        with open(os.path.join(home, ".gitconfig"), "w") as fh:
            fh.write("[core]\n\tsplitIndex = true\n[feature]\n\tmanyFiles = true\n")
        os.environ.update(HOME=home, XDG_CONFIG_HOME=home)
        with mod.fixture_repo([], []) as (repo, _b, _t):
            empty = repo.raw("mktree", stdin=b"")[1].strip()
            oid = repo.raw("hash-object", "-w", "--stdin", stdin=b"a\n")[1].strip()
            env = dict(repo.env, GIT_INDEX_FILE=os.path.join(repo.cwd, ".git", "arm-index"))
            subprocess.run(["git", "update-index", "-z", "--index-info"], input=b"100644 %s\tdocs/a.md\0" % oid,
                           cwd=repo.cwd, env=env, check=True)
            armed = subprocess.run(["git", "write-tree"], cwd=repo.cwd, env=env, check=True,
                                   capture_output=True).stdout.strip()
            if armed != empty:
                raise unittest.SkipTest("a scratch index keeps its tree under this git")
            tree = mod._object_tree(repo, {"docs/a.md": ["a"], "docs/\udcff/b.md": ["b"]})
            listed = repo.raw("ls-tree", "-r", "-z", "--name-only", tree)[1]
    finally:
        os.environ.clear()
        os.environ.update(saved)
        shutil.rmtree(home, ignore_errors=True)
    assert listed == b"docs/a.md\0docs/\xff/b.md\0", listed


# ------------------------------------------------------------- the report and the CLI

def test_report_names_the_rule_behind_every_verdict():
    """A disputed report has to be arguable: each one says which rule produced it."""
    import contextlib
    import io

    mod = _load_module()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = _main_rc(mod, ["explicit-B", "abbreviated-B", "bare-ambiguous"], [mod.B])
    out = buf.getvalue()
    assert rc == 1
    assert "liveness OK" in out
    assert out.count("[SHIFTED]") == 2
    assert "pinned by: path" in out and "pinned by: abbreviated path" in out
    assert "[AMBIGUOUS-BASENAME, 3 candidates after: bare basename]" in out
    assert "it could equally mean: " + mod.THIRD in out


def test_cli_selftest_exit_code():
    r = subprocess.run([sys.executable, str(_TOOL), "--selftest"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "SELF-TEST OK" in r.stdout


# ------------------------------------------------------- which number, which line

def _repin_rc(mod, keys):
    with mod.two_trees(*mod._repin_trees(keys)) as (repo, base, tip):
        return mod.main(base, tip, repo=repo)


def test_correct_repin_passes():
    """The defect as measured: the citer moved from :old to :new with its target and
    still read SHIFTED, because base[new] was tested instead of base[old]."""
    mod = _load_module()
    got, rc = mod.repin_scan(["correct"])
    assert got == {"correct": [(9, 12, "RE-PINNED", 12)]} and rc == 0


def test_correct_repin_reads_shifted_without_the_rule():
    mod = _load_module()
    mod.MUTATE.add("no-repin")
    try:
        got, rc = mod.repin_scan(["correct"])
    finally:
        mod.MUTATE.discard("no-repin")
    assert got["correct"][0][2] == "SHIFTED" and rc == 1


def test_wrong_repin_still_fails_and_names_the_right_number():
    mod = _load_module()
    got, rc = mod.repin_scan(["wrong"])
    assert got == {"wrong": [(9, 13, "SHIFTED", 12)]} and rc == 1


def test_repin_onto_an_identical_line_still_fails():
    """Equal text is not proof on a repeated line: base[6] and tip[2] are both
    `\\begin{itemize}`, but the diff says the cited one went to :9."""
    mod = _load_module()
    assert mod.repin_scan(["lookalike"])[0] == {"lookalike": [(6, 2, "SHIFTED", 9)]}


def test_repeated_line_maps_to_where_it_went():
    mod = _load_module()
    assert mod.TARGET_BASE[7] == mod.TARGET_TIP[3] == mod.TARGET_TIP[10] == mod.ENDIZE
    assert mod.repin_scan(["repeated"])[0] == {"repeated": [(8, 8, "SHIFTED", 11)]}
    mod.MUTATE.add("first-identical")
    try:
        assert mod.repin_scan(["repeated"])[0] == {"repeated": [(8, 8, "SHIFTED", 4)]}
    finally:
        mod.MUTATE.discard("first-identical")


def test_every_row_of_the_fixture_table():
    mod = _load_module()
    got, rc = mod.repin_scan()
    assert rc == 1
    for key, row in mod.REPINS.items():
        assert got.get(key, []) == row[2], key


def test_only_correct_repins_pass_the_run_and_one_wrong_one_fails_it():
    mod = _load_module()
    assert _repin_rc(mod, ["correct", "prose", "moved", "two", "untouched"]) == 0
    assert _repin_rc(mod, ["correct", "prose", "moved", "two", "untouched", "wrong"]) == 1


def test_report_confirms_a_repin_and_names_both_numbers():
    import contextlib
    import io

    mod = _load_module()
    buf = io.StringIO()
    with mod.two_trees(*mod._repin_trees(["correct", "wrong", "gone"])) as (repo, base, tip):
        with contextlib.redirect_stdout(buf):
            mod.report(mod.scan(repo, base, tip), verbose=True)
    out = buf.getvalue()
    assert "RE-PINNED=1 (confirmed repairs)" in out and "SHIFTED=2 (real rot)" in out
    assert ":12   [RE-PINNED] -- re-pinned from :9, confirmed" in out
    assert ":13   [SHIFTED] -- re-pinned from :9; base content is now at :12" in out
    assert ":5   [UNCONFIRMED-RE-PIN] -- re-pinned from :10; the base content is gone" in out
    assert "RETARGETED=0 (advisory)" in out


def test_report_says_what_a_retarget_is_without_guessing_why():
    import contextlib
    import io

    mod = _load_module()
    buf = io.StringIO()
    with mod.two_trees(*mod._repin_trees(["retargeted"])) as (repo, base, tip):
        with contextlib.redirect_stdout(buf):
            mod.report(mod.scan(repo, base, tip), verbose=True)
    out = buf.getvalue()
    assert "[RETARGETED] -- re-pinned from :1; no repair to confirm: the cited line stayed put and" in out
    assert "on purpose" not in out


def test_retarget_is_advisory_and_a_miss_onto_a_still_line_is_not():
    """#915 moved nothing in `trampoline-framework.md` and corrected `:188` to `:192`,
    a cite wrong at the base: comparing the two lines alone called that rot. But a
    re-pin whose content DID move must fail even when it lands on a still line, where
    the plain test passes it."""
    mod = _load_module()
    assert mod.repin_scan(["retargeted"]) == ({"retargeted": [(1, 3, "RETARGETED", 0)]}, 0)
    assert mod.repin_scan(["missed-onto-still"]) == (
        {"missed-onto-still": [(9, 2, "SHIFTED", 12)]}, 1)


def test_a_repin_from_a_blank_onto_text_has_nothing_to_compare():
    """A blank base line has no text to reach for, so onto a line with text the diff
    is not asked and the cited line is never seen to stay put. That is gone content:
    onto a moved line or a still one alike, nothing confirms it."""
    mod = _load_module()
    base, tip = ["a", "", "c"], ["x", "a", "", "c"]
    repo = _Stub(base, tip, [(1, 0, 1, 1)])
    assert mod.verdict(repo, "B", "T", "t.md", base, tip, 2, 1) == ("UNCONFIRMED-RE-PIN", 0)   # :1 moved
    still = ["a", "", "c", "d"]
    repo = _Stub(still, still, [])
    assert mod.verdict(repo, "B", "T", "t.md", still, still, 2, 3) == ("UNCONFIRMED-RE-PIN", 0)


def test_report_does_not_call_a_blank_cited_line_gone():
    """A blank line can still be there: it is unconfirmable, not gone."""
    mod = _load_module()
    blank = mod.Finding("a.md", 1, "b.md", 3, "UNCONFIRMED-RE-PIN", "", "c", 0, ("b.md",), "path", 2)
    assert "gone" not in mod._arrow(blank) and "blank" in mod._arrow(blank)
    text = blank._replace(was="old text")
    assert "the base content is gone" in mod._arrow(text)


def test_a_repin_of_a_blank_line_onto_a_blank_line_asks_the_diff():
    mod = _load_module()
    base, tip = ["a", "", "b", "", "c"], ["x", "a", "", "b", "", "c"]
    repo = _Stub(base, tip, [(1, 0, 1, 1)])
    assert mod.verdict(repo, "B", "T", "t.md", base, tip, 2, 3) == ("RE-PINNED", 3)
    assert mod.verdict(repo, "B", "T", "t.md", base, tip, 2, 5) == ("SHIFTED", 3)


def test_a_repin_onto_a_look_alike_of_a_deleted_line_fails_with_no_address():
    """The regression: the diff took :5 out, so it gave no address, and that read as
    agreement. main's tool exits 1 here."""
    mod = _load_module()
    base, tip = ["a", "dup", "b", "c", "dup", "d"], ["a", "dup", "b", "c", "d"]
    repo = _Stub(base, tip, [(5, 1, 5, 0)])
    assert mod.verdict(repo, "B", "T", "t.md", base, tip, 5, 2) == ("SHIFTED", 0)


def test_lines_at_tip_keeps_both_sides_of_a_tie_and_the_address_keeps_neither():
    mod = _load_module()
    base, tip = ["p", "same", "q"], ["same", "p", "q", "same"]
    hunks = [(1, 0, 1, 1), (2, 1, 3, 0), (4, 0, 4, 1)]
    assert mod.lines_at_tip(hunks, base, tip, 2) == [1, 4]
    assert mod.address_at_tip(hunks, base, tip, 2) == 0


def test_a_correct_repin_exits_0_and_a_look_alike_exits_1_through_main():
    mod = _load_module()
    assert _repin_rc(mod, ["blank-right", "tie-near", "tie-far"]) == 0
    assert _repin_rc(mod, ["lookalike-gone"]) == 1
    assert _repin_rc(mod, ["blank-wrong"]) == 1
    assert _repin_rc(mod, ["tie-off"]) == 1


def test_has_line_reads_a_repin_at_both_numbers():
    """Three ways round, on a short and a long file sharing a name. A re-pin the short
    file cannot hold at tip gates; one that crossed files stays with the file that held
    it, so a shift in the short one goes unreported, on purpose: its text names neither."""
    mod = _load_module()
    long_, short = "a/main.tex", "b/main.tex"
    lines = lambda tag, k: ["%s %d" % (tag, i) for i in range(1, k + 1)]

    def scanned(moved, was, now):
        base = {long_: lines("long", 60), short: lines("short", 20), "c.md": ["bare `main.tex:%d`" % was]}
        tip = dict(base, **{"c.md": ["bare `main.tex:%d`" % now]})
        for p in moved:
            tip[p] = ["new"] * 3 + base[p]
        with mod.two_trees(base, tip) as (repo, b, t):
            return mod.scan(repo, b, t)

    res = scanned([long_], 10, 50)                          # wrong: the content went to :13
    assert [(f.held, f.n, f.kind, f.moved_to) for f in res["pinned"]] == [(10, 50, "SHIFTED", 13)]
    assert not res["ambiguous"]
    res = scanned([long_, short], 50, 13)                   # only the long file held :50
    assert [(f.target, f.kind, f.moved_to) for f in res["pinned"]] == [(long_, "SHIFTED", 53)]
    res = scanned([short], 50, 13)                          # the long file did not change
    assert not res["pinned"] and not res["ambiguous"]


def test_has_line_falls_back_to_the_base_number_past_every_tip_end():
    """No file holds :99 at tip. That is an advisory OUT-OF-RANGE, not a vanished cite."""
    mod = _load_module()
    assert mod.repin_scan(["past-tip-end"])[0] == {"past-tip-end": [(9, 99, "OUT-OF-RANGE", 0)]}
    base = {"a/m.md": ["x"] * 30, "b/m.md": ["y"] * 30, "c.md": ["bare `m.md:9`"]}
    tip = dict(base, **{"a/m.md": ["new"] + base["a/m.md"], "c.md": ["bare `m.md:99`"]})
    with mod.two_trees(base, tip) as (repo, b, t):
        res = mod.scan(repo, b, t)
    assert [(f.held, f.n, f.kind) for f in res["ambiguous"]] == [(9, 99, "OUT-OF-RANGE")]


def test_line_count_ignores_only_the_final_newline():
    mod = _load_module()
    assert mod.line_count("a\nb\n".split("\n")) == 2
    assert mod.line_count("a\nb".split("\n")) == 2
    assert mod.line_count("a\n\n".split("\n")) == 2
    assert mod.line_count("".split("\n")) == 0


def test_report_does_not_invent_an_address():
    import contextlib
    import io

    mod = _load_module()
    buf = io.StringIO()
    with mod.two_trees(*mod._repin_trees(["taken-out"])) as (repo, base, tip):
        with contextlib.redirect_stdout(buf):
            mod.report(mod.scan(repo, base, tip))
    assert "the diff took this line out" in buf.getvalue()
    assert "is now at" not in buf.getvalue()


def test_report_leaves_nothing_dangling_on_a_plain_out_of_range():
    mod = _load_module()
    f = mod.Finding("a.md", 1, "b.md", 9, "OUT-OF-RANGE", "x", "", 0, ("b.md",), "path", 9)
    assert mod._arrow(f) == ""


def test_repins_are_listed_only_under_verbose():
    import contextlib
    import io

    mod = _load_module()
    with mod.two_trees(*mod._repin_trees(["correct"])) as (repo, base, tip):
        res = mod.scan(repo, base, tip)
    plain, verbose = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(plain):
        assert mod.report(res) == 0
    with contextlib.redirect_stdout(verbose):
        assert mod.report(res, verbose=True) == 0
    assert "re-pinned from" not in plain.getvalue() and "clean" in plain.getvalue()
    assert "re-pinned from :9" in verbose.getvalue()


class _Stub:
    """The two Repo calls the pairing reads, over literal blobs and hunks."""

    def __init__(self, base, tip, hunks):
        self.lines, self._hunks = {"B": base, "T": tip}, hunks

    def blob(self, rev, path):
        return self.lines[rev]

    def hunks(self, base, tip, path):
        return self._hunks


def test_hunk_headers_including_zero_length_sides():
    mod = _load_module()
    files = ({"a.md": ["1", "2", "3", "4"]}, {"a.md": ["1", "x", "2", "4", "5"]})
    with mod.two_trees(*files) as (repo, base, tip):
        hunks = repo.hunks(base, tip, "a.md")
        assert hunks == [(2, 0, 2, 1), (3, 1, 4, 0), (5, 0, 5, 1)]
        assert hunks == repo.hunks(base, tip, "a.md") and not repo.diff_errors


def test_hunks_of_a_path_with_pathspec_magic():
    mod = _load_module()
    path = "docs/[draft]*.md"
    with mod.two_trees({path: ["a"], "docs/dx.md": ["b"]}, {path: ["c"], "docs/dx.md": ["d", "e"]}) as (repo, b, t):
        assert repo.hunks(b, t, path) == [(1, 1, 1, 1)]


def test_address_reads_the_shift_off_the_hunks():
    mod = _load_module()
    base, tip = ["a", "b", "c"], ["x", "y", "a", "b", "c"]
    hunks = [(1, 0, 1, 2)]
    assert mod.address_at_tip(hunks, base, tip, 1) == 3
    assert mod.address_at_tip(hunks, base, tip, 3) == 5


def test_address_of_a_line_above_every_hunk_is_itself():
    mod = _load_module()
    assert mod.address_at_tip([(3, 0, 3, 1)], ["a", "b", "c"], ["a", "b", "x", "c"], 2) == 2


def test_address_is_zero_when_the_line_is_gone_and_not_put_back():
    mod = _load_module()
    assert mod.address_at_tip([(2, 1, 2, 0)], ["a", "b", "c"], ["a", "c"], 2) == 0


def test_address_gives_up_when_two_put_back_lines_cannot_be_told_apart():
    mod = _load_module()
    base, tip = ["p", "same", "q"], ["same", "p", "q", "same"]
    assert mod.address_at_tip([(1, 0, 1, 1), (2, 1, 3, 0), (4, 0, 4, 1)], base, tip, 2) == 0


def test_address_confirms_equal_after_strip_as_the_verdict_does():
    mod = _load_module()
    assert mod.address_at_tip([(1, 2, 1, 2)], ["  a", "b"], ["x", "a"], 1) == 2


def test_number_is_recovered_only_from_a_line_the_branch_rewrote():
    mod = _load_module()
    cites = mod.leaf_cites("see `a.md:9`", "a.md")
    assert mod.number_at_base("see `a.md:5`", "a.md", 0, cites) == 5
    assert mod.number_at_base(None, "a.md", 0, cites) == 9


def test_number_is_not_recovered_from_a_line_with_a_different_count():
    mod = _load_module()
    cites = mod.leaf_cites("`a.md:9` and `a.md:12`", "a.md")
    assert mod.number_at_base("`a.md:5`", "a.md", 1, cites) == 12


def test_pairing_is_computed_once_per_citer():
    mod = _load_module()
    calls = []
    real = mod.rewritten_lines

    def counted(repo, base, tip, src):
        calls.append(src)
        return real(repo, base, tip, src)

    mod.rewritten_lines = counted
    try:
        mod.repin_scan()
    finally:
        mod.rewritten_lines = real
    assert calls == [mod.REPINNED]


def test_a_new_line_in_a_longer_hunk_recovers_nothing():
    mod = _load_module()
    base, tip = ["unrelated"], ["first `a.md:5`", "second `a.md:6`"]
    assert mod.rewritten_lines(_Stub(base, tip, [(1, 1, 1, 2)]), "B", "T", "src.md") == {}


def test_numberless_pairing_survives_a_longer_hunk():
    mod = _load_module()
    base, tip = ["see `a.md:5`"], ["a new line", "see `a.md:9`"]
    assert mod.rewritten_lines(_Stub(base, tip, [(1, 1, 1, 2)]), "B", "T", "src.md") == {2: 1}


def test_a_line_moved_whole_pairs_with_itself_before_any_lookalike():
    mod = _load_module()
    base, tip = ["see `a.md:1`", "x", "see `a.md:2`"], ["see `a.md:2`", "x", "see `a.md:1`"]
    pairs = mod.rewritten_lines(_Stub(base, tip, [(1, 1, 1, 1), (3, 1, 3, 1)]), "B", "T", "s.md")
    assert pairs == {1: 3, 3: 1}


def test_a_lone_pair_needs_no_rival_on_the_tip_side_either():
    """A new row beside a re-pinned one: which replaced the base row is a guess."""
    mod = _load_module()
    base, tip = ["see `a.md:5`"], ["see `a.md:7`", "see `a.md:9`"]
    assert mod.rewritten_lines(_Stub(base, tip, [(1, 1, 1, 2)]), "B", "T", "s.md") == {}


def test_rows_alike_but_for_their_digits_keep_their_order_in_a_hunk():
    """Two near-identical rows, both re-pinned. Numberless pairing refuses them, so the
    hunk has to give the k-th new row the k-th old one. On #1039 the four re-pins into
    `mathematical-closure.md` are this shape."""
    mod = _load_module()
    base = {"t.md": ["t%d" % i for i in range(1, 9)], "c.md": ["see `t.md:2`", "gap", "see `t.md:4`"]}
    tip = {"t.md": ["new"] + base["t.md"], "c.md": ["see `t.md:3`", "gap", "see `t.md:5`"]}
    with mod.two_trees(base, tip) as (repo, b, t):
        res = mod.scan(repo, b, t)
    assert [(f.lno, f.held, f.n, f.kind) for f in res["pinned"]] == [
        (1, 2, 3, "RE-PINNED"), (3, 4, 5, "RE-PINNED")]
    base["c.md"], tip["c.md"] = ["see `t.md:2`", "see `t.md:4`"], ["see `t.md:3`", "see `t.md:5`"]
    with mod.two_trees(base, tip) as (repo, b, t):
        res = mod.scan(repo, b, t)
    assert [(f.held, f.n, f.kind) for f in res["pinned"]] == [(2, 3, "RE-PINNED"), (4, 5, "RE-PINNED")]


def test_a_target_holding_a_nul_byte_is_still_read_as_text():
    """Without --text git calls the file binary and prints no hunks, so the address
    of every line in it is lost."""
    mod = _load_module()
    base = {"t.md": ["a\0", "b", "c"], "c.md": ["see `t.md:2`"]}
    tip = {"t.md": ["new", "a\0", "b", "c"], "c.md": ["see `t.md:2`"]}
    with mod.two_trees(base, tip) as (repo, b, t):
        assert repo.hunks(b, t, "t.md") == [(1, 0, 1, 1)]
        res = mod.scan(repo, b, t)
    assert [(f.kind, f.moved_to) for f in res["pinned"]] == [("SHIFTED", 3)]


def test_leaf_cites_skips_a_name_that_merely_ends_in_the_leaf():
    mod = _load_module()
    cites = mod.leaf_cites("`universal-operators.md:3` then `common/operators.md:4`", "operators.md")
    assert [int(m.group(2)) for m in cites] == [4]


# ------------------------------------------------- the pure addressing functions

def test_explicit_path_is_a_component_suffix_of_exactly_one_file():
    mod = _load_module()
    assert _candidates(mod, _LETTER) == ([_LETTER], "path")
    assert _VOL1 not in _candidates(mod, _LETTER)[0]


def test_leading_manuscript_dir_is_optional():
    mod = _load_module()
    assert _candidates(mod, "vol_1_foundations/main.tex") == ([_VOL1], "path")
    assert _candidates(mod, "manuscript/vol_1_foundations/main.tex") == ([_VOL1], "path")
    assert _candidates(mod, "../../manuscript/vol_1_foundations/main.tex") == ([_VOL1], "path")


def test_component_suffix_not_string_suffix():
    mod = _load_module()
    same = ["a/vol_1_foundations/main.tex", "a/xvol_1_foundations/main.tex"]
    assert _candidates(mod, "vol_1_foundations/main.tex", same)[0] == ["a/vol_1_foundations/main.tex"]


def test_abbreviation_only_when_no_strict_match():
    mod = _load_module()
    assert _candidates(mod, "vol_1/main.tex") == ([_VOL1], "abbreviated path")
    assert _candidates(mod, "papers/.../main.tex") == ([_LETTER], "abbreviated path")
    assert _candidates(mod, "vol_9.../main.tex") == (
        ["manuscript/vol_9_vacuum_datasheet/main.tex"], "abbreviated path")
    # `vol_1` is a word-boundary prefix: it must not reach a hypothetical vol_10
    same = ["manuscript/vol_10_later/main.tex", _VOL1]
    assert _candidates(mod, "vol_1/main.tex", same)[0] == [_VOL1]
    # gaps are allowed: the chapters/ directory is routinely dropped
    chap = ["manuscript/vol_1_foundations/chapters/02_macroscopic_moduli.tex"]
    assert _candidates(mod, "vol_1/02_macroscopic_moduli.tex", chap) == (chap, "abbreviated path")


def test_unmatched_path_falls_back_to_the_basename():
    mod = _load_module()
    cands, how = _candidates(mod, "manuscript/vol_1_quantum/main.tex")     # a renamed directory
    assert how == "unmatched path" and cands == _MAINS
    only = ["manuscript/vol_2_subatomic/chapters/02_baryon_sector.tex"]
    assert _candidates(mod, "manuscript/vol_2_quantum/chapters/02_baryon_sector.tex", only) == (
        only, "unmatched path")


def test_repo_roots():
    mod = _load_module()
    assert _candidates(mod, "AVE-Core/manuscript/vol_1_foundations/main.tex") == ([_VOL1], "repo-root path")
    assert _candidates(mod, "AVE-HOPF/manuscript/vol_1_foundations/main.tex") == ([], "sibling repo")
    assert _candidates(mod, "Applied-Vacuum-Engineering/src/main.tex") == ([], "sibling repo")
    # rooted at THIS repo means exactly that path, not any file ending in it
    same = ["CLAUDE.md", "manuscript/ave-kb/CLAUDE.md"]
    assert _candidates(mod, "AVE-Core/CLAUDE.md", same) == (["CLAUDE.md"], "repo-root path")


def test_absolute_path_through_the_umbrella_dir_is_this_repo():
    """`.../AVE-staging/AVE-Core/...`: the umbrella directory's own name matches the
    sibling pattern, so THIS repo's name has to be looked for first. Live instance
    when this was written: research/2026-09-13_vol2-kb-manuscript-sync_INVENTORY.md:1702."""
    mod = _load_module()
    text = "/Users/someone/AVE-staging/AVE-Core/manuscript/vol_1_foundations/main.tex"
    assert _candidates(mod, text) == ([_VOL1], "repo-root path")
    # ...while the same umbrella leading into a DIFFERENT repo is still out of this one
    assert _candidates(mod, "/Users/someone/AVE-staging/AVE-HOPF/manuscript/main.tex") == ([], "sibling repo")


def test_directory_in_this_repo_named_like_a_sibling():
    """`manuscript/ave-kb/tools/tests/fixtures/AVE-Sib/` is tracked here."""
    mod = _load_module()
    same = ["manuscript/ave-kb/tools/tests/fixtures/AVE-Sib/manuscript/doc.tex", "manuscript/other/doc.tex"]
    assert _candidates(mod, "fixtures/AVE-Sib/manuscript/doc.tex", same) == ([same[0]], "path")
    assert _candidates(mod, "AVE-Sib/somewhere/else/doc.tex", same) == ([], "sibling repo")


def test_bare_and_degenerate_spellings_are_bare():
    mod = _load_module()
    for text in ("main.tex", "/main.tex", "./main.tex", "../main.tex", ".../main.tex"):
        assert _candidates(mod, text) == (_MAINS, "bare basename"), text


def test_latex_escaped_underscores():
    mod = _load_module()
    assert _candidates(mod, r"vol\_1\_foundations/main.tex") == ([_VOL1], "path")


def test_name_that_merely_ends_in_the_leaf_is_not_a_cite_of_it():
    mod = _load_module()
    m = re.search(mod.PAT_TMPL % re.escape("main.tex"), "see `domain.tex:5`")
    assert m and mod.cite_comps(m.group(1))[0][-1] != "main.tex"


def test_non_ascii_ellipsis_truncates_to_bare():
    """`papers/…/main.tex:488`: the capture class is ASCII, so the text read is `/main.tex`."""
    mod = _load_module()
    m = re.search(mod.PAT_TMPL % re.escape("main.tex"), "| `papers/…/main.tex:488` |")
    assert m and m.group(1) == "/main.tex"
    assert _candidates(mod, m.group(1)) == (_MAINS, "bare basename")


if __name__ == "__main__":
    failed = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print("PASS", name)
            except unittest.SkipTest as exc:
                print("SKIP", name, exc)
            except Exception as exc:          # a crash is a failure too, not the end of the run
                failed += 1
                print("FAIL", name, exc)
    sys.exit(1 if failed else 0)
