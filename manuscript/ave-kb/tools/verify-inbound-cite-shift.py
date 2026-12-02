#!/usr/bin/env python3
"""Inbound cite-shift checker.

The corpus pins by `path:NNN`. Any edit that moves a line silently re-points some
OTHER file's cite at different content. Nothing catches it: verify-md-links gates
only out-of-RANGE, verify-anchor-content is advisory and needs an adjacent excerpt.

The one question that matters: for every corpus cite targeting a file this branch
CHANGED, does the cited line still hold what it held at the merge-base?
base[N] != tip[N]  =>  the cite moved under its citer, silently.
A citer the branch itself rewrote is asked the same question from the number it
held at the base: see WHICH NUMBER.

THE ADDRESSING RULE -- which file does `some/path/leaf.ext:NNN` address?
------------------------------------------------------------------------
A cite is tested against a changed file ONLY when the cite's own text pins that
file. The finder collects by basename (it has to -- most cites abbreviate), and
until 2026-09-19 every cite was then tested against EVERY changed file sharing
that basename: the path the author actually wrote was never read. Measured
instance: a 13-line insertion into `manuscript/vol_1_foundations/main.tex`
reported SHIFTED=4 -- one citer spelling out
`papers/2026_birefringence_letter/main.tex:60`, three bare `main.tex:53` in a
ledger about the Letter's abstract. Nine tracked files are named `main.tex`; not
one of the four cites addressed vol_1's.

The candidate set C of a cite is read off its path text, most specific reading
first. The cite is tested against changed file T iff T is in C, and it can FAIL
the run only when C == {T}:

  1. LINK TARGET. `[text](../x/leaf.md):NN` and `[leaf.md:NN](../x/leaf.md)`: the
     markdown link target, resolved against the CITING file's directory, is the
     addressee. Exact -- it is what the link means.
  2. NAMED REPO ROOT. `AVE-Core/...` anchors the path at this repo's root (exact
     match) -- looked for FIRST and wherever it sits, because an absolute path
     reaches it through the workspace umbrella directory. Any other
     `AVE-<Name>/...` or `Applied-Vacuum-Engineering/...` addresses a sibling
     repo, and C is empty whatever the basename -- unless the path is a component
     suffix of a file tracked HERE (a fixture directory is named `AVE-Sib`).
  3. EXPLICIT PATH (the captured text contains a `/`). Leading `./` and `../`
     segments are dropped, then C = the tracked files the path is a COMPONENT
     SUFFIX of. `vol_1_foundations/main.tex` and
     `manuscript/vol_1_foundations/main.tex` name the same file -- a leading
     `manuscript/` is optional by construction -- while
     `papers/2026_birefringence_letter/main.tex` is a suffix of exactly one file
     and therefore never of vol_1's.
       ONLY if the path is a suffix of NO tracked file is it read as an
     ABBREVIATION: each cited directory must match, in order, a directory of the
     candidate -- equal, a word-boundary prefix (`vol_1` ~ `vol_1_foundations`),
     or an explicit elision (`vol4/.../theory.md`, `ch14-.../`). Gaps are allowed
     (`vol_1/02_x.tex` skips `chapters/`).
       A path that matches nothing even as an abbreviation (a renamed directory,
     a stale layout) carries no usable directory information: the basename
     decides, under rule 4, exactly as if no path had been written.
  4. BARE BASENAME. C = every tracked file with that basename. One file: the
     cite is pinned, as it always was. More than one: NARROWING, below -- a bare
     name shared by 2+ tracked files is NEVER reported SHIFTED on the name alone.

"Tracked" means present in the base OR the tip tree: a same-named file the branch
adds or deletes still makes a bare name ambiguous. A captured name that merely
ENDS in the leaf (`universal-operators.md` while `operators.md` changed) is not a
cite of the leaf at all, and is dropped.

NARROWING, when C still holds 2+ files:
  a. HAS-LINE. A file that does not HAVE line NNN is not the addressee -- the
     "never a valid address at base" test this script always applied to the
     changed file, applied to every candidate. Sound (no guess about intent) and
     it does most of the work: `main.tex:320` can only be the 1,236-line Letter,
     never a 63-line volume main.
  b. SAME LINE. An explicit path to a same-named file written EARLIER ON THE SAME
     LINE is inherited when it pins exactly one member of C
     (`.../ch14-leaky-cavity-particle-decay/theory.md:43 states ... note
     theory.md:8 carries ...`).
  c. Otherwise the cite is AMBIGUOUS-BASENAME: still tested against the changed
     file, printed in its own ADVISORY bucket with the verdict it WOULD get and
     the other files it could mean, and it NEVER fails the run. The repair is the
     author's: spell the path.

NOT a narrowing rule, deliberately: "the citing file's own directory holds a file
of that name". Measured on this corpus it is wrong about as often as right outside
a markdown link -- `README.md:6` "badge" cites under `_orchestration/` address the
ROOT README, not `_orchestration/README.md`; `translation-circuit.md:181` is cited
from beside a 12-line same-named sibling; `provenance.md:854` from beside a
117-line one. Inside a markdown link the same-directory reading is exact, and
rule 1 already has it.

WHICH NUMBER -- the cite a branch rewrote
-----------------------------------------
base[N] against tip[N] assumes the citer held N at the base. A branch that moves a
target line and updates the citer from `:old` to `:new` has REPAIRED the cite, and
that test then asks about the wrong line: it reads base[new], finds that line has
moved too, and reports SHIFTED with a wrong next number. A wrong re-pin read the
same, so until 2026-11-01 this script could not confirm a repair. The SHIFTED count
on #1037-#1039 did not fall after correct re-pins, and a byte check of base[old]
against tip[new], run by hand, had to stand in as the evidence.

When the citer line itself changed on the branch, the number it held at base is
recovered and the test is base[old] against tip[new]:

  RE-PINNED           base[old] == tip[new], and `new` is where the diff put that
                      line. A confirmed repair: counted, listed under -v, never
                      rot. The count is the evidence the hand check used to be.
  SHIFTED             the base content lives at another line. The re-pin is wrong
                      and the report gives the right number. Equal text does not
                      save it: unless the diff puts the cited line at `new`, `new`
                      is a look-alike.
  EDITED-IN-PLACE     the base content is gone and `new` falls in the hunk that
                      replaced it: the repair of a row that was also rewritten.
  RETARGETED          a retarget, not a repair, so there is nothing to confirm:
                      the cited line stayed at its own number and `new` kept still
                      (base[new] == tip[new]), or `new` is text the branch added
                      past the base end and the cited content stayed put or is
                      gone. A blank cited line never retargets: it cannot be seen
                      to stay put. Advisory, listed under -v, never rot.
  UNCONFIRMED-RE-PIN  the base content is gone, or the cited line is blank, and
                      `new` is neither its replacement nor a retarget. Nothing can
                      confirm this, so it fails the run.

RETARGETED is the one departure from comparing the two lines, and it is measured.
On the 150 merges into main up to cbc668e7, base[old] != tip[new] alone raised 19
reports the plain test never made, every one on #915 and every one correct: its
hunks in `trampoline-framework.md` are 1->1 at :97, :220 and :713, so `:188` -> `:192`
moved nothing and corrected a cite already wrong at the base (the mass gap was
always at :192), and `:73` -> `:169` re-anchored a cite on text the same branch
added. R63 (#1080) keeps those two shapes and no more. Within the base range, the
cited line has to stay at its own number and `new` has to keep still. Past the base
end, `new` has to be text the branch added -- a line inside a tip-side hunk whose
text no base-side removed line had -- and the cited content must not have moved to
another line: it stayed put, or it is gone, its text surviving nowhere at tip, as
the glossary's :73 is. Content put back at two tied lines has moved, and a line the
diff took out whose text survives elsewhere is not gone, so neither retargets. A
blank cited line never retargets: it cannot be seen to stay put. A line past the
base end that the diff left alone, or that a block move carried there, was in the
file before. A re-pin that fits neither shape gets one of the other verdicts.

A re-pin can still add a report the plain test did not make, by these routes:
  * SHIFTED: the cited line's text is at tip and `new` is not where the diff put
    it, whether `new` kept still (the plain test passes it), was rewritten (the
    plain test reads EDITED-IN-PLACE) or is past the base end (the plain test
    skips it);
  * UNCONFIRMED-RE-PIN: the cited line is gone or blank and `new` is neither its
    replacement nor a retarget: a rewritten line (the plain test reads
    EDITED-IN-PLACE), a line that kept still (it passes) or a line past the base
    end (it skips) that moved there or, for a blank cited line, was added;
  * OUT-OF-RANGE: `new` is past the end of both files, which the plain test skips;
  * has-line at both numbers pins a bare name to one file where the plain test
    left it AMBIGUOUS-BASENAME, and so can turn an advisory into a gating report.
On the 150 merges it added none. That is a measurement, not a property.

The number is recovered by pairing the tip line with the base line it replaced:
first a line the branch moved whole, which holds what it held, so rows reversed
with their numbers intact are nobody's re-pin; then the same line but for its
numbers, anywhere in the file (a re-pin can move the line too), but only with no
rival on either side, because two rows alike but for their digits could pair either
way, and the wrong way passes a wrong re-pin and fails a right one; then what is
left of a hunk, line for line, when both sides are the same length (the prose
changed with the number). The k-th cite of the leaf on the tip line takes the k-th
on the base line, and the two lines must carry the same count, so swapped cites do
not read as two repairs. Anything else -- a new line, a line that gained a cite, a
reflowed line, a citer the branch renamed -- has no number to recover and keeps the
plain test, which can only report it.

A line rewritten in place therefore counts as the re-pin of the line it replaced,
however unrelated the new prose, as long as both cite the leaf. That is a choice.
The tool cannot read intent, a similarity threshold would be a number with nothing
measured behind it, and the mistake lands on the side of a report a person can read.

has-line asks a re-pinned cite for both of its numbers: a candidate has to hold the
number at the base and the new one at the tip. The old number alone would let a
wrong bare re-pin leave the gate, by keeping a short sibling the new number rules
out. The new one alone reads the wrong tree, and a re-pin can run past the base end
of the very file it addresses. A cite that kept its number reads one tree as it
always did.

WHICH LINE -- the address a SHIFTED report gives
------------------------------------------------
The address used to be the first identical line in the file, which misleads on any
repeated line: a `\\begin{itemize}` at :717 reported :6 when it had gone to :719.
It is now read off the hunks of base..tip. A line the diff left alone has moved by
the net shift of the hunks above it. A line the diff took out may have been put
back by another hunk (a block move); if several put-back lines qualify, the one
with the longest run of agreeing neighbours wins, and a tie gives no address. Every
address is CONFIRMED equal to the base line (after strip, the comparison the
verdict itself uses), so a wrong hunk costs the address and never invents one.

That changes the address and nothing else. SHIFTED against EDITED-IN-PLACE is still
the reach test: does the text survive anywhere in the file. A line the diff took
out whose text survives only at other lines therefore stays SHIFTED, says it has no
address, and does not guess. A re-pin onto one of those lines reads the same: no
address is the diff declining to agree, not agreeing. Nor does a blank line get a
pass for having no text to reach for: a re-pin onto another blank asks the diff
where the cited one went. A tie is the one case where no address leaves a re-pin
standing: either tied line is one the diff put there, so both pass and any other
line fails. A look-alike landing exactly on the cited address still reads HOLDS:
that is the plain test, which has no other line to compare.

LIVENESS -- a zero has to be earned, and NOT inferred from the run's own yield
------------------------------------------------------------------------------
A checker that finds nothing reports a clean it did not earn. Before any zero is
trusted, every run proves five things, none of them read off its own yield:

  * both revs resolve to a tree  (on a bad rev every git call returns nothing), each
                                 to ONE object, read once and handed to every git call
                                 by its ID: by name each call resolved it anew, so a ref
                                 that moved mid-run -- or a name typed in NFD, which git
                                 on macOS recomposes for some calls and not others --
                                 gave the changed list one commit and the citer grep or
                                 the diff another;
  * no git call failed           (`git grep` exiting 1 = "no match" is an answer,
                                 > 1 is an error; so is any `git diff-tree` error,
                                 which would silently cost every re-pin its number);
  * every citer row reads whole  git grep takes a row's shape from git config (colour
                                 codes, a column field) unless the call pins it, C-quotes
                                 a non-ASCII path without -z, reads a leaf named `-...`
                                 as an option without -e and one holding `[` as a
                                 pattern without -F, under submodule.recurse reads
                                 an active submodule's files as citers here, and
                                 under `diff.default.binary` skips every file as binary.
                                 All are pinned, and the grep reads the tip's TREE, for
                                 which git consults no gitattributes: a text file they
                                 declare binary is still read. Every path git returns,
                                 every citer text and every blob is decoded one string
                                 per byte path, so a byte that is not UTF-8 cannot make
                                 one file or line pass for another, and a cut-off
                                 character counts as one character, as 'replace'
                                 counted it; a blob is asked for by its object ID, never
                                 by a name git reads to the end of a line; and a path --
                                 the leaf the citer grep looks for, the file `git
                                 diff-tree` reads -- is handed to git as its own bytes,
                                 not recomposed by macOS. A text line holding a NUL
                                 reads whole. A row that does not parse is an error,
                                 never a skipped citer;
  * every object read was READ   git grep reports an unreadable blob ONLY on stderr
                                 and still exits 0 or 1, its lines simply absent;
                                 `cat-file --batch` answers `missing` for a blob the
                                 tree holds and the object store cannot produce, as it
                                 would for a file that is not there, or -- for a blob
                                 big enough to stream -- sends part of it and exits 128;
                                 diff and ls-tree exit non-zero on an unreadable
                                 subtree. Read naively, each is a citer or a changed
                                 file that is not there, or a shorter one. The run
                                 works from the repo top level: from a subdirectory
                                 git grep and ls-tree see only that subtree;
  * THE SELF-GATE holds          the --selftest fixtures, driven through this same
                                 scan() and git binary: a planted shifted cite IS
                                 reported, a cite to a same-named sibling is NOT, a
                                 correct re-pin passes, a wrong one fires, each
                                 damaged object in LOST ABORTS, a `-U0` diff that
                                 comes back with context lines voids the run, a tip
                                 named as a path in a tree is refused, and
                                 each citer row in GREP reads whole, a name in NFD
                                 through git as macOS runs it (Recomposing) on every
                                 platform, and this Python reads each of CUT_OFF's
                                 ill-formed byte shapes as 'replace' did. Every fixture
                                 repo carries the HOSTILE config (the colour and
                                 the column probe each set the other's trigger
                                 benign).
Any failure aborts with exit 2 instead of printing a zero.

Until 2026-09-19 liveness WAS inferred from yield: "changed files but ZERO cites
resolved => the FINDER is broken". That cannot tell "nothing to find" from "finder
broken" -- the one distinction a liveness control exists to draw. Measured on the
30 merges into main up to ed1c7b4a: exit 2 on 15 of them, and the finder was
broken in none. Eleven changed only files that no corpus line cites; four had
cites only into files the branch ADDED, which have no base content to move. The
addressing rule makes honest zeros more common still (203 cites found, none
addressed to the changed file), so the inference had to go. verify-fired-riders.py
never had this problem because its control is a FIXED positive control; this one
now has that shape too.

EXIT CODES
----------
  0  no pinned cite moved (the advisory buckets may still be non-empty)
  1  a cite PINNED to a changed file is SHIFTED, OUT-OF-RANGE or UNCONFIRMED-RE-PIN
  2  no verdict was reached: liveness failed, an object could not be read, the
     arguments were wrong, the Python is older than 3.11 (BAD_UNIT's atomic group;
     refused before anything is compiled), or the gate crashed. Every mode runs under
     guarded(): an uncaught traceback exits 1, which is the verdict "a pinned cite
     moved".

SELF-TESTS
----------
    verify-inbound-cite-shift.py --selftest           can-it-fire + negative controls
    verify-inbound-cite-shift.py --mutation-receipt   each rule, removed, must trip
Both drive THIS scan() against a throwaway two-tree repo with the real git
binary. The negative control that matters: an explicit-path cite to file A must
NOT fire when same-named file B moves -- and the mutation receipt proves that
control is not vacuous, because under the pre-fix basename-only rule the very
same fixture DOES fire. REPINS, below, is the same discipline for WHICH NUMBER and
WHICH LINE: a table of one branch and every way a citer can respond to it, each
rule of those sections switched off in the receipt and shown to change a row. The
gate also checks that the rows which should fail the run do: a verdict dropped from
the gating set must not pass its own self-gate. Two behaviours need a fixture the
table cannot hold and are pinned in the test file instead: the diff reads a target
holding a NUL byte as text, and rows alike but for their digits pair in order.
"""
import collections, contextlib, os, posixpath, re, shutil, subprocess, sys, tempfile, traceback, unicodedata

if sys.version_info < (3, 11):
    # BAD_UNIT's atomic group is new in 3.11. Compiled below on an older Python it raises, and
    # an uncaught exception exits 1 -- the verdict "a pinned cite moved".
    print('[inbound-cites] ABORT: needs Python 3.11 or later, this is %d.%d -- no verdict was '
          'reached.' % sys.version_info[:2])
    sys.exit(2)

THIS_REPO = 'AVE-Core'
SIBLING_REPO = re.compile(r'^(?:AVE-[A-Za-z0-9]+|Applied-Vacuum-Engineering)$')

PATH_CHARS = r'[A-Za-z0-9_./\\-]*'
#: One character of citer text as 'replace' read it. The text is decoded with surrogateescape
#: (citer_lines()): one surrogate per byte that is not UTF-8, where 'replace' made one U+FFFD of
#: each maximal subpart of an ill-formed sequence -- the longest start of a well-formed
#: character, or else one byte -- so a cut-off multi-byte character (the bytes e2 80) was ONE,
#: and four lone 0xFF bytes were four. A bound on characters counts in those units and admits
#: the cites 'replace' admitted; atomic (Python 3.11), so a run that fails to match is never
#: re-split every way. MUTATE gap-per-byte and link-per-byte count each byte, as
#: surrogateescape alone does.
BAD_UNIT = (r'(?>\udce0[\udca0-\udcbf]|\udced[\udc80-\udc9f]|[\udce1-\udcec\udcee\udcef][\udc80-\udcbf]'
            r'|\udcf0[\udc90-\udcbf][\udc80-\udcbf]?|\udcf4[\udc80-\udc8f][\udc80-\udcbf]?'
            r'|[\udcf1-\udcf3][\udc80-\udcbf]{1,2}|[\udc80-\udcff])')
#: The other characters a cite's gap and a link's text may hold, each beside BAD_UNIT in its
#: pattern's repetition (bad_unit_verdict() asks the group inside each as the pattern holds it).
GAP_ALT = r'[^A-Za-z0-9\s\udc80-\udcff]'
LINK_ALT = r'[^\[\]\udc80-\udcff]'
PAT_TMPL = r'(' + PATH_CHARS + r'%s)(?:' + BAD_UNIT + r'|' + GAP_ALT + r'){0,3}:(\d+)'
PAT_TMPL_PER_BYTE = r'(' + PATH_CHARS + r'%s)[^A-Za-z0-9\s]{0,3}:(\d+)'
# `[leaf.md:NN](target)`: from the end of the cite to the link target that closes
# the link TEXT the cite sits in.
LINK_TAIL = re.compile(r'(?:' + BAD_UNIT + r'|' + LINK_ALT + r'){0,120}\]\(([^)\s]+)\)')
LINK_TAIL_PER_BYTE = re.compile(r'[^\[\]]{0,120}\]\(([^)\s]+)\)')
# A hunk header. Only the header is read: the lines themselves come from the blobs.
HUNK = re.compile(rb'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', re.M)

ROT = ('SHIFTED', 'OUT-OF-RANGE', 'UNCONFIRMED-RE-PIN')

#: Rules switched OFF by --mutation-receipt. Empty in every real run.
MUTATE = set()


class GateError(RuntimeError):
    """The machinery failed -- an object it needed could not be read. A clean report
    past this point would be false."""


#: stderr is where git grep reports an unreadable blob (see citer_lines()), so nothing else may
#: write there: trace2 can be switched on from git CONFIG as well as the environment
#: (`[trace2] normalTarget = 2` reaches the fixtures too) and the environment overrides
#: config; a translated git would spell `warning:` some other way.
QUIET = {'GIT_TRACE2': '0', 'GIT_TRACE2_EVENT': '0', 'GIT_TRACE2_PERF': '0', 'LC_ALL': 'C'}


def line_count(lines):
    """The lines in a blob. `split('\\n')` leaves a '' after a final newline, and that
    is no line: a cite of it cites nothing."""
    return len(lines) - (lines[-1] == '' and 'phantom-line' not in MUTATE)


class Repo:
    """A git repo handle plus blob/tree caches.

    The real run uses the cwd and the caller's environment minus GIT_TRACE* (env-only
    tracing, to stderr) and GIT_DIFF_OPTS (`--unified=N` there overrides even plumbing's
    `-U0`, see hunks()), plus QUIET. The self-test fixtures use a throwaway directory
    with every GIT_* variable scrubbed: a fixture built while a git hook has GIT_DIR /
    GIT_INDEX_FILE exported would otherwise write into the REAL repo.
    """

    def __init__(self, cwd=None, scrub_env=False):
        scrub = 'GIT_' if scrub_env else ('GIT_TRACE', 'GIT_DIFF_OPTS')
        self.cwd = cwd
        self.env = {k: v for k, v in os.environ.items() if not k.startswith(scrub)}
        self.env.update(QUIET)
        self._blob, self._tree, self._oids, self._hunks = {}, {}, {}, {}
        self.diff_errors = []

    def raw(self, *a, stdin=None):
        r = subprocess.run(('git',) + a, capture_output=True, cwd=self.cwd,
                           env=self.env, input=stdin)
        self.err = r.stderr.decode('utf-8', 'replace').strip()
        return r.returncode, r.stdout

    def sh(self, *a):
        return self.raw(*a)[1].decode('utf-8', 'replace')

    def checked(self, *a):
        """stdout of a git call that must succeed. An unreadable subtree makes diff and
        ls-tree exit non-zero with nothing on stdout: read naively, "no changed files".

        Decoded with surrogateescape, one string per byte path, as citer_lines() decodes a
        citer: the changed files (`diff --name-only -z`) and the tree (`ls-tree -r -z`) key
        every lookup the scan makes. With 'replace' (MUTATE paths-lossy) a changed path that
        is not UTF-8 is not the citer path git grep returns for the same file -- its re-pin
        is never read -- and it is the name of any file whose own name holds U+FFFD there."""
        rc, out = self.raw(*a)
        if rc != 0 and 'unchecked-git' not in MUTATE:
            raise GateError('`git %s` exited %d: %s' % (_shown(' '.join(a)), rc, self.err or 'no stderr'))
        return out.decode('utf-8', 'replace' if 'paths-lossy' in MUTATE else 'surrogateescape')

    def tree(self, rev):
        """{path: object type} for every entry of `rev`, in ls-tree order; load() reads the
        object IDs it records alongside."""
        if rev not in self._tree:
            types, oids = {}, {}
            for row in self.checked('ls-tree', '-r', '-z', rev).split('\0'):
                meta, tab, path = row.partition('\t')     # <mode> SP <type> SP <oid> TAB <path>
                if tab:
                    _mode, types[path], oids[path] = meta.split(' ')
            self._tree[rev], self._oids[rev] = types, oids
        return self._tree[rev]

    def blob(self, rev, path):
        if (rev, path) not in self._blob:
            self.load(rev, [path])
        return self._blob[(rev, path)]

    def load(self, rev, paths):
        """Read many blobs in ONE git process (129 files are named index.md).

        Each blob is asked for by the object ID its tree gives it, never as `<rev>:<path>`:
        git reads such a request to the end of its line, so a path holding a newline asks
        for a file named by its first line (and then for one named by the rest), and a path
        ending in a carriage return for the file without it -- another file's lines, or a
        `missing` that aborts. A path the tree does not hold as a blob (absent, or a
        gitlink) is not asked for: it is absent. MUTATE load-by-name asks by name, as the
        pre-fix tool did. A path asked for is recorded only once its answer is read, so a
        read that fails part-way leaves the rest unread, never absent.

        A blob is decoded as the paths and the citer text are, with surrogateescape: with
        'replace' (MUTATE blob-lossy), a changed citer's base line does not hold the leaf of
        a changed file whose name is not UTF-8, so its re-pin's number is never recovered
        (a wrong re-pin onto a line that kept still reads clean), and two lines that differ
        only in such a byte compare equal."""
        paths = [p for p in paths if (rev, p) not in self._blob]
        if not paths:
            return
        held = self.tree(rev)
        if 'load-by-name' in MUTATE:
            asked = paths
            req = ''.join('%s:%s\n' % (rev, p) for p in asked).encode('utf-8', 'surrogateescape')
        else:
            asked = [p for p in paths if held.get(p) == 'blob']
            req = ''.join('%s\n' % self._oids[rev][p] for p in asked).encode('ascii')
        for p in set(paths).difference(asked):
            self._blob[(rev, p)] = None                    # absent: never asked for
        if not asked:
            return
        rc, raw = self.raw('cat-file', '--batch', stdin=req)
        # A blob too big to inflate in one go is STREAMED: git prints its full-size
        # header, then part of the body, then dies (`fatal: unable to stream`, exit 128).
        # Kept, the part reads as a shorter file and every cite past it as "never valid".
        if rc != 0 and 'short-read-ok' not in MUTATE:
            raise GateError('`git cat-file --batch` exited %d reading %s: %s'
                            % (rc, _shown(rev), self.err or 'no stderr'))
        i = 0
        for p in asked:
            j = raw.find(b'\n', i)
            head = raw[i:j].split() if j >= 0 else []
            lines = None
            if len(head) == 3 and head[2].isdigit():       # <sha> <type> <size>
                size = int(head[2])
                if raw[j + 1 + size:j + 2 + size] != b'\n' and 'short-read-ok' not in MUTATE:
                    raise GateError('%s:%s: `git cat-file --batch` announced %d bytes and sent '
                                    '%d' % (_shown(rev), _shown(p), size, len(raw) - j - 1))
                if head[1] == b'blob':
                    lines = raw[j + 1:j + 1 + size].decode(
                        'utf-8', 'replace' if 'blob-lossy' in MUTATE else 'surrogateescape').split('\n')
                i = j + 1 + size + 1
            else:                                          # `<object> missing`, or truncated
                i = j + 1 if j >= 0 else len(raw)
            # `missing` for a blob the tree HOLDS means the object store cannot produce
            # it -- read as "no such file", every cite to it is skipped and the run
            # reports a clean it did not earn.
            if lines is None and held.get(p) == 'blob' and 'missing-is-absent' not in MUTATE:
                reply = b' '.join(head).decode('utf-8', 'replace') or 'no reply'
                raise GateError('%s:%s is a blob in that tree, but `git cat-file --batch` cannot '
                                'read it (%s)' % (_shown(rev), _shown(p), _shown(reply)))
            self._blob[(rev, p)] = lines

    def hunks(self, base, tip, path):
        """[(a, c, s, d)]: base lines [a, a+c) became tip lines [s, s+d), in file order.

        Plumbing, so no diff.* setting of the caller's can change the answer;
        -U0, so a line no hunk names is a line the diff left alone; --text, so a
        stray NUL byte does not make git call the file binary and print no hunks.
        git writes the start of a zero-length side as the line BEFORE the gap,
        hence the +1.

        `-c core.precomposeUnicode=false`: the path is an argument, and git on macOS
        recomposes a decomposed (NFD) sequence in an argument. A path stored in NFD then
        matches no entry, the diff is empty and exits 0, and a re-pin loses its number -- a
        wrong one reads clean. git compiles that recomposition only for macOS, so MUTATE
        diff-precomposed both drops the pin and hands git the path in NFC, which for the
        probe's path (an e and a combining acute) is what git on macOS makes of it. NFC is
        not git's rule for every path: git leaves a path that is not UTF-8 as it is, and
        does not replace a character NFC replaces by another (U+212B). scan() hands this
        diff object IDs, never a rev name, so the pin touches the path alone.
        """
        key = (base, tip, path)
        if key not in self._hunks:
            if 'diff-precomposed' in MUTATE:
                pin, spec = (), unicodedata.normalize('NFC', path)
            else:
                pin, spec = ('-c', 'core.precomposeUnicode=false'), path
            rc, out = self.raw(*pin, '--literal-pathspecs', 'diff-tree', '-r', '-p', '-U0', '--text',
                               '--no-color', base, tip, '--', spec)
            if rc != 0 and 'no-diff-errors' not in MUTATE:
                self.diff_errors.append(path)
            # A context line has no place in -U0 output. GIT_DIFF_OPTS=--unified=N puts
            # them there anyway, and a hunk widened by them swallows the rows around
            # the change: a wrong re-pin then "lands on the row that replaced it".
            elif any(line.startswith(b' ') for line in out.split(b'\n')) and 'diff-context-ok' not in MUTATE:
                self.diff_errors.append(path)
            self._hunks[key] = [
                (int(a) + (c == b'0'), int(c or 1), int(s) + (d == b'0'), int(d or 1))
                for a, c, s, d in HUNK.findall(out)]
        return self._hunks[key]


# ------------------------------------------------------------- addressing rule

def cite_comps(g):
    """Captured path text -> (components, anchored-at-this-repo-root, names-a-sibling-repo)."""
    comps = g.replace('\\_', '_').replace('\\', '/').split('/')
    dirs = comps[:-1]
    # THIS repo first, wherever it sits: an absolute path reaches it THROUGH the
    # workspace umbrella directory (`.../AVE-staging/AVE-Core/...`), and the
    # umbrella's own name matches the sibling pattern.
    if THIS_REPO in dirs:
        k = len(dirs) - 1 - dirs[::-1].index(THIS_REPO)
        return comps[k + 1:], True, False
    sibling = any(SIBLING_REPO.match(c) for c in dirs)
    # leading '', '.', '..', '...' say nothing about WHICH directory
    while len(comps) > 1 and set(comps[0]) <= {'.'}:
        comps.pop(0)
    return comps, False, sibling


def _dir_match(c, t):
    if c == t:
        return True
    if c.endswith('..'):                                   # elision: `vol_3...`, `ch14-...`
        c = c.rstrip('.')
        return bool(c) and t.startswith(c)
    return t.startswith(c) and not t[len(c)].isalnum()     # `vol_1` ~ `vol_1_foundations`


def _abbreviates(comps, path):
    """Every cited directory matches, IN ORDER, a directory of `path`; gaps allowed."""
    t, k = path.split('/'), 0
    for c in comps[:-1]:
        if set(c) <= {'.'}:                                # a bare `...` is a gap
            continue
        while k < len(t) - 1 and not _dir_match(c, t[k]):
            k += 1
        if k >= len(t) - 1:
            return False
        k += 1
    return True


def path_candidates(comps, anchored, sibling, same):
    """The files in `same` (one basename) that the cited path can name, and how."""
    if anchored:
        hit = [p for p in same if p == '/'.join(comps)]
        if hit:
            return hit, 'repo-root path'
    if len(comps) == 1:
        return list(same), 'bare basename'
    hit = [p for p in same if p.split('/')[-len(comps):] == comps]
    if hit:
        return hit, 'path'
    # Out of this repo ONLY once it has failed to be a path in it: a directory
    # here may itself be named like a sibling (a test fixture is).
    if sibling:
        return [], 'sibling repo'
    hit = [p for p in same if _abbreviates(comps, p)]
    if hit:
        return hit, 'abbreviated path'
    return list(same), 'unmatched path'


def _link_addressee(src, target, same):
    target = target.split('#', 1)[0].replace('\\_', '_')
    if not target or '://' in target:
        return None
    if target.startswith('/'):
        p = target.lstrip('/')
    else:
        p = posixpath.normpath(posixpath.join(posixpath.dirname(src), target))
    return p if p in same else None


def _same_line_antecedent(before, leaf, cands):
    hit = None
    for m in re.finditer('(' + PATH_CHARS + re.escape(leaf) + ')', before):
        comps, anchored, sibling = cite_comps(m.group(1))
        if comps[-1] != leaf or (len(comps) < 2 and not anchored):
            continue                                       # a bare name pins nothing
        c, how = path_candidates(comps, anchored, sibling, cands)
        if how not in ('unmatched path', 'bare basename') and len(c) == 1:
            hit = c[0]                                     # nearest preceding wins
    return hit


def addressees(m, leaf, src, text, same, has_line, held):
    """(candidate files, how) for the cite matched by `m` -- see the docstring.

    Context may only NARROW the set the path text allows, never step outside it.
    `held` is the number the cite held at base (see number_at_base). A re-pin is a
    claim about two trees, so has-line takes both numbers.
    """
    comps, anchored, sibling = cite_comps(m.group(1))
    if 'address-nothing' in MUTATE:
        return [], 'mutated'
    n = int(m.group(2))

    # 1. markdown link target -- resolved against the CITING file's directory
    target = None
    if text[max(0, m.start(1) - 2):m.start(1)] == '](' and text[m.end(1):m.end(1) + 1] == ')':
        target = m.group(1)
    elif text.rfind('[', 0, m.start(1)) > text.rfind(']', 0, m.start(1)):
        tail = (LINK_TAIL_PER_BYTE if 'link-per-byte' in MUTATE else LINK_TAIL).match(text, m.end())
        if tail and tail.group(1).split('#', 1)[0].rsplit('/', 1)[-1] == leaf:
            target = tail.group(1)
    if target:
        p = _link_addressee(src, target, same)
        if p:
            return [p], 'link target'

    # 2-4. repo root / explicit path / sibling repo / abbreviation / bare basename
    cands, how = path_candidates(comps, anchored, sibling, same)

    # narrowing a: a file without line N is not the addressee
    if len(cands) > 1 and 'no-has-line' not in MUTATE:
        was = n if 'has-line-at-tip' in MUTATE else held
        kept = [p for p in cands if has_line(p, was, was if 'has-line-at-held' in MUTATE else n)]
        # Past every tip end: no file holds both, and the number at base still narrows.
        if not kept:
            kept = [p for p in cands if has_line(p, was, was)]
        # A number dead at base addresses nothing: only the one it holds now can.
        if not kept and 'no-dead-fallback' not in MUTATE:
            kept = [p for p in cands if has_line(p, n, n)]
        if len(kept) < len(cands):
            cands, how = kept, how + ' + has-line'
    # narrowing b: an explicit path earlier on the same line
    if len(cands) > 1:
        p = _same_line_antecedent(text[:m.start(1)], leaf, cands)
        if p:
            cands, how = [p], how + ' + same-line path'
    return cands, how


# ----------------------------------------------------------- which number, which line

def leaf_cites(text, leaf):
    """The line-cites of `leaf` on one line of text. A name that merely ENDS in the
    leaf (`universal-operators.md` while `operators.md` changed) is not one of them."""
    tmpl = PAT_TMPL_PER_BYTE if 'gap-per-byte' in MUTATE else PAT_TMPL
    return [m for m in re.finditer(tmpl % re.escape(leaf), text)
            if cite_comps(m.group(1))[0][-1] == leaf]


def _numberless(line):
    return re.sub(r'\d+', '#', line).strip()


def _pair_on(key, b, t, hunks, pairs, lone=False):
    """Pair the hunk lines not yet paired, anywhere in the file, that agree on `key`.
    `lone` takes a pair only when neither side has a rival."""
    gone, came = collections.defaultdict(list), collections.defaultdict(list)
    taken = set(pairs.values())
    for a, c, s, d in hunks:
        for i in range(a, a + c):
            if i not in taken:
                gone[key(b[i - 1])].append(i)
        for j in range(s, s + d):
            if j not in pairs:
                came[key(t[j - 1])].append(j)
    for k, news in came.items():
        if not lone or len(gone[k]) == len(news) == 1:
            pairs.update(zip(news, gone[k]))


def rewritten_lines(repo, base, tip, src):
    """{tip line: base line it replaced}, for the lines of `src` the branch rewrote."""
    b, t = repo.blob(base, src), repo.blob(tip, src)
    if b is None or t is None:
        return {}
    pairs, hunks = {}, repo.hunks(base, tip, src)
    # A line moved whole holds what it held. Identical lines hold the same numbers,
    # so it cannot matter which of them pairs with which.
    if 'no-exact-pairing' not in MUTATE:
        _pair_on(str.strip, b, t, hunks, pairs)
    # The same line but for its numbers, anywhere in the file: a re-pin can also
    # move the line, and git then shows it as two hunks.
    if 'no-numberless-pairing' not in MUTATE:
        _pair_on(_numberless, b, t, hunks, pairs, lone='no-lone-guard' not in MUTATE)
    # Otherwise what is left of a hunk, line for line, when both sides are the same
    # length: the prose changed along with the number.
    if 'no-hunk-pairing' not in MUTATE:
        taken = set(pairs.values())
        for a, c, s, d in hunks:
            olds = [i for i in range(a, a + c) if i not in taken or 'no-taken' in MUTATE]
            news = [j for j in range(s, s + d) if j not in pairs]
            if len(olds) == len(news) or 'no-same-length' in MUTATE:
                pairs.update(zip(news, olds))
    return pairs


def number_at_base(baseline, leaf, k, cites):
    """The number the k-th `leaf` cite on a tip line held on `baseline`, the base line
    that tip line replaced (None if it replaced none).

    Falls back to the number it holds now: on a line the branch left alone that IS
    the number at base, and a cite with nothing to recover from keeps the plain
    test, which can only report it.
    """
    n = int(cites[k].group(2))
    if baseline is None or 'no-repin' in MUTATE:
        return n
    olds = leaf_cites(baseline, leaf)
    if len(olds) != len(cites):
        return n
    return int(olds[0 if 'first-cite-only' in MUTATE else k].group(2))


def _agreeing_run(b, n, t, j):
    """How many lines around base line n and tip line j agree."""
    run = 0
    for step in (-1, 1):
        i, k = n - 1 + step, j - 1 + step
        while 0 <= i < len(b) and 0 <= k < len(t) and b[i].strip() == t[k].strip():
            run, i, k = run + 1, i + step, k + step
    return run


def lines_at_tip(hunks, b, t, n):
    """The lines base line n can live at, at tip, read off the hunks and CONFIRMED
    equal. None if the diff took it out for good -- the text may survive at a line
    that is not this one (a repeated `\\begin{itemize}`), and that is not an address.
    Two or more if put-back lines tie."""
    shift = 0
    for a, c, s, d in hunks:
        if n < a:
            break
        if n < a + c:
            shift = None                                   # the diff took this line out
            break
        shift = s + d - a - c
    if shift is not None:
        hits = [n + shift]
    elif 'no-block-move' in MUTATE:
        hits = []
    else:                                                  # a block move: put back by a hunk
        hits = [j for _, _, s, d in hunks for j in range(s, s + d)]
    if 'no-confirm' not in MUTATE:
        same = (lambda l: l) if 'confirm-raw' in MUTATE else str.strip
        hits = [j for j in hits if 0 < j <= line_count(t) and same(t[j - 1]) == same(b[n - 1])]
    if len(hits) > 1 and 'no-agreeing-run' not in MUTATE:
        runs = [_agreeing_run(b, n, t, j) for j in hits]
        hits = [j for j, r in zip(hits, runs) if r == max(runs)]
    return hits


def address_at_tip(hunks, b, t, n):
    """Where base line n lives at tip. 0 if the diff gives no single address."""
    hits = lines_at_tip(hunks, b, t, n)
    if 'no-agreeing-run' in MUTATE or 'no-tie' in MUTATE:
        hits = hits[:1]
    return hits[0] if len(hits) == 1 else 0


def verdict(repo, base, tip, target, b, t, held, n):
    """(kind, address at tip) for a cite that held line `held` at base and holds `n`.

    The two lines are both valid here; the caller has ruled out the other cases.
    """
    bl, tl, repin = b[held - 1].strip(), t[n - 1].strip(), held != n
    if repin and 'repin-no-compare' in MUTATE:
        return 'RE-PINNED', n
    if bl == tl and not repin:
        return 'HOLDS', 0
    # THE REACH TEST. Two very different things look identical at the cited address:
    #   SHIFTED  - the base content still exists in the file, at a DIFFERENT line.
    #              The address now returns someone else's subject, silently. Real rot.
    #   EDITED   - the base content is gone; the line was rewritten in place. The cite
    #              still points at the right row, with updated text. Usually the
    #              intended edit, not a defect.
    # Without this split the checker is the S4a scan again: a marker with no reach
    # test, 1.3% true-positive.
    seen = [j + 1 for j, l in enumerate(t) if l.strip() == bl] if bl else []
    hunks = repo.hunks(base, tip, target)
    # Blank has no text to reach for, so only a re-pin onto another blank asks the diff.
    ask = seen or (bl == tl and 'no-blank-address' not in MUTATE)
    if 'first-identical' in MUTATE:
        moved_to = seen[0] if seen else 0
    else:
        moved_to = address_at_tip(hunks, b, t, held) if ask else 0
    if bl == tl:
        # Equal text is thin evidence on a repeated line: the diff has the last word,
        # and no address is not its word. Either side of a tie is one it put there.
        put = lines_at_tip(hunks, b, t, held) if ask else []
        if 'no-tie-sides' in MUTATE:
            put = [moved_to]
        if n in put or 'no-diff-check' in MUTATE or ('no-address-agrees' in MUTATE and not moved_to):
            return 'RE-PINNED', n
        return 'SHIFTED', moved_to
    if not repin:
        return ('SHIFTED', moved_to) if seen else ('EDITED-IN-PLACE', 0)
    if not seen and 'no-landing' not in MUTATE and any(
            a <= held < a + c and s <= n < s + d for a, c, s, d in hunks):
        return 'EDITED-IN-PLACE', 0                        # onto the row that replaced it
    # A retarget, not a repair, so there is nothing to confirm (R63, #1080). Within the
    # base range: the cited line stayed at its own number and `new` kept still. Past
    # the base end: `new` is text the branch added, and the cited content stayed put
    # or is gone -- its text survives nowhere at tip. A tie has moved, and a blank line
    # cannot be seen either way. Nothing else retargets.
    past_end = not 0 < n <= line_count(b)
    still = not past_end and b[n - 1].strip() == tl
    stayed = moved_to == held or ('retarget-unseen' in MUTATE and not moved_to)
    went_nowhere = moved_to == held or (bool(bl) and not seen)
    if 'blank-retargets' in MUTATE:
        went_nowhere = moved_to == held or not seen
    if 'retarget-no-address' in MUTATE:
        went_nowhere = moved_to in (0, held)
    added = past_end and (went_nowhere or 'retarget-moved-content' in MUTATE) and (
        'retarget-outside-hunk' in MUTATE or any(s <= n < s + d for _, _, s, d in hunks)) and (
        'retarget-moved-text' in MUTATE or tl not in {b[i - 1].strip() for a, c, _, _ in hunks
                                                      for i in range(a, a + c)})
    if ((still and stayed) or added) and 'no-retarget' not in MUTATE:
        return 'RETARGETED', 0
    if seen:
        return 'SHIFTED', moved_to
    return ('EDITED-IN-PLACE' if 'no-unconfirmed' in MUTATE else 'UNCONFIRMED-RE-PIN'), 0


# ------------------------------------------------------------------- the scan

Finding = collections.namedtuple('Finding', 'src lno target n kind was now moved_to cands how held')

#: One `git grep -z -n` row: `<rev>:<path>` NUL `<line number>` NUL `<text>` LF. The path is
#: read up to its NUL, since it may hold `:` or a newline; the text up to its newline, since a
#: text line can hold a NUL past the bytes git sniffs for binary. GREP_ROW_NUL_FREE, whose text
#: stops at a NUL, is MUTATE grep-text-no-nul's.
GREP_ROW = re.compile(rb'([^\0]*)\0([0-9]+)\0([^\n]*)\n')
GREP_ROW_NUL_FREE = re.compile(rb'([^\0]*)\0([0-9]+)\0([^\0\n]*)\n')


def citer_lines(repo, leaf, rev):
    """([(path, line number, text)] for each text line of `rev` holding `leaf`, error or None).

    Every option that shapes a row is on the command line, because git config sets it
    otherwise: `color.ui` / `color.grep = always` wraps the path and the line number in ANSI
    codes (`int()` of the line number raised: exit 2) and the leaf inside the text (no cite
    matched it: with only the match slot coloured, set in the environment or in the scanned
    repo's own config, a clean exit 0 -- from global or system config the self-gate's
    fixtures saw it too, and the run exited 2), and `grep.column` adds a
    field that reads as part of the text -- so --no-color --no-column, and -n explicit
    (`grep.lineNumber` defaults to false, and
    without -n a row has no line number). -F: the leaf is a fixed string -- as a pattern,
    `notes[1].md` is a bracket expression that misses its own name (a false clean); and
    `grep.patternType` yields to -F. `grep.fullName` has nothing to do at the top level.
    -z: the path comes back as its bytes. Without it a non-ASCII path is C-quoted
    (`"docs/caf\\303\\251.md"`, a path no file has, so a link resolved against it pins
    nothing) and a path holding `:` is split at it. The path and the text are decoded with
    surrogateescape, one string per byte path, as Repo.checked() decodes the changed files and
    the tree they are looked up in: with 'replace', two paths that differ in a byte that is not
    UTF-8 read as one, so a citer could pass for a DIFFERENT changed file -- scan()'s self-cite
    skip then dropped a real cite (a false clean) -- and a link resolved from its directory, or
    a link whose own text holds that byte, landed on another file (a false fire). The same path
    decoded two ways would also miss itself: a changed citer whose re-pin is never read.
    -e: a leaf such as `-notes.md` is the
    pattern, not an option (git exits 129), and a leaf that is a whole option, such as
    `-q`, does not silently change the search (a false clean). `-c core.precomposeUnicode=false`:
    the leaf is an argument, and git on macOS recomposes one in NFD (hunks()), so a changed
    file named in NFD was looked for in NFC, which no cite of it holds -- a clean that read
    none of them. MUTATE grep-precomposed drops the pin and hands git the leaf in NFC, as git
    on macOS makes of the probe's leaf. --no-recurse-submodules:
    `submodule.recurse = true` sends grep into every active submodule whose repository is
    present (checked out, or kept in .git/modules), whose own files then read as citers in
    THIS repo (a false SHIFTED). A row that does not parse
    is an error, never a row to skip: skipped, it is a citer never found.

    `rev` must be a TREE ID (grep_rev()). git echoes the rev back as each row's prefix, and on
    macOS (core.precomposeUnicode) a ref typed in NFD comes back in NFC. And git looks
    gitattributes up for binary-ness only when it greps a COMMIT (builtin/grep.c: grep_tree()
    is passed `check_attr = obj->type == OBJ_COMMIT`), never a tree -- so a text file that
    any attribute source declares `binary`, `-diff` or `diff=<x>` with `diff.<x>.binary` (in
    the tree, info/attributes, core.attributesFile) is read here, where a commit grep would
    skip it and say nothing.

    -I skips a binary file, which for a tree means a NUL in its first 8000 bytes and nothing
    else: git falls back to the `default` diff driver, and `-c diff.default.binary=auto` pins
    that driver to the content test, so `diff.default.binary = true` in any config cannot
    make every file binary (a false clean). -I itself is load-bearing: without it git prints
    `Binary file <rev>:<path> matches` for a binary file holding the leaf, a row no strict
    parse reads. KNOWN GAP, the mirror of the attribute rule: a file with a NUL in its first
    8000 bytes is skipped even where gitattributes declare it text (`diff`). AVE-Core has none.
    """
    pins = () if 'grep-config-unpinned' in MUTATE else ('--no-color', '--no-column')
    pins += () if 'grep-no-z' in MUTATE else ('-z',)
    pins += () if 'grep-recurses' in MUTATE else ('--no-recurse-submodules',)
    binary = () if 'grep-binary' in MUTATE else ('-I',)
    driver = () if 'grep-binary-config' in MUTATE else ('-c', 'diff.default.binary=auto')
    number = () if 'grep-no-n' in MUTATE else ('-n',)
    fixed = () if 'grep-no-F' in MUTATE else ('-F',)
    if 'grep-precomposed' in MUTATE:
        exact, leaf = (), unicodedata.normalize('NFC', leaf)
    else:
        exact = ('-c', 'core.precomposeUnicode=false')
    pattern = (leaf,) if 'grep-no-e' in MUTATE else ('-e', leaf)
    rc, out = repo.raw(*exact, *driver, 'grep', *binary, *number, *pins, *fixed, *pattern, rev, '--')
    # An unreadable blob is reported ONLY on stderr (`error: ... unable to read`) while grep
    # exits 0 or 1 with that file's lines missing from stdout: a citer never found. So
    # anything on stderr but a `warning:` is an error too.
    noise = [l for l in repo.err.splitlines() if not l.startswith('warning:')]
    if 'grep-stderr-ok' in MUTATE:
        noise = []
    err = None
    # 1 is "no match"; anything else is a failure -- a grep killed by a signal returns
    # NEGATIVE here, and `rc > 1` read that as a clean zero.
    if rc not in (0, 1) or noise:
        err = 'exit %d%s' % (rc, ': ' + noise[0] if noise else '')
    rows, at, prefix = [], 0, (rev + ':').encode('utf-8')
    row = GREP_ROW_NUL_FREE if 'grep-text-no-nul' in MUTATE else GREP_ROW
    lossy = 'replace' if 'grep-path-lossy' in MUTATE else 'surrogateescape'
    lossy_text = 'replace' if 'grep-text-lossy' in MUTATE else 'surrogateescape'
    if 'grep-no-z' in MUTATE:                              # the pre-fix split, made strict
        for line in out.split(b'\n'):
            parts = line.split(b':', 3)
            if len(parts) == 4 and parts[2].isdigit():
                rows.append((parts[1].decode('utf-8', 'replace'), int(parts[2]),
                             parts[3].decode('utf-8', 'replace')))
            elif line.strip():
                err = err or 'unparseable row: %r' % line[:100]
        return rows, err
    while at < len(out):
        m = row.match(out, at)
        if not m or not m.group(1).startswith(prefix):
            return rows, err or 'unparseable row at byte %d: %r' % (at, out[at:at + 100])
        rows.append((m.group(1)[len(prefix):].decode('utf-8', lossy), int(m.group(2)),
                     m.group(3).decode('utf-8', lossy_text)))
        at = m.end()
    return rows, err


def grep_rev(repo, tip, tree=None):
    """The rev citer_lines() reads for `tip`: its tree ID (see there for why), read here unless
    the caller holds it already (`tree`: scan() reads it when it checks the tip). MUTATE
    grep-commit hands it the tip as named, as the pre-fix tool did."""
    if 'grep-commit' in MUTATE:
        return tip
    return tree or repo.checked('rev-parse', '--verify', '--quiet', tip + '^{tree}').strip()


def _path_or_search(rev):
    """Whether git may read `rev` as a path in a tree or the index, or as a message search: any name
    that holds a `:`. No ref name can hold one (check-ref-format), so only a path (`<rev>:<path>`,
    `:<path>`, `:<n>:<path>`), a search (`:/<text>`, `<rev>^{/<text>}`) or a brace's own text
    (`<ref>@{2026-01-01 10:00}`) can. Where git splits such a name into a rev and a path is git's
    own, and it has changed: get_oid_with_context_1() in object-name.c counted every `{` before git
    2.49, and since then (71e19a0031) counts only the braces of `@{` and `^{`. So with a ref named
    `foo{bar`, git 2.53 reads `foo{bar:docs` as the directory `docs`, which git 2.39 cannot read,
    and 568cd4e90's brace counter, written to 2.39's split, let 2.53's subtree through: scanned as
    the repository, a clean. And git splits only where it cannot read the whole name: `<rev>^{/a}: b}`
    (a search for `a}: b`) is read whole, as a commit, and so, on git 2.39, is a describe-shaped
    `x:y-g<hex>`. So this rule refuses nothing by itself: resolve() asks git, and refuses such a
    name when what git read is not a commit -- or, before any reading, when it names a path relative
    to the current directory (_relative_path()). MUTATE rev-path-ok reads such a name as any other."""
    if 'rev-path-ok' in MUTATE:
        return False
    return ':' in rev


def _relative_path(rev):
    """Whether `rev` names a path relative to the current directory: a `:` followed by `./` or `../`
    (`<rev>:./<path>`, `:./<path>`, `:<n>:../<path>`). git reads such a path from the directory it
    runs in (resolve_relative_path() in object-name.c), and this gate runs git at the top of the
    work tree: run from a subdirectory `d`, `<rev>:./sub` named `d/sub` to the user and the top's
    `sub` to the gate, and where both were submodule commits this repository held, the gate scanned
    the other one. Such a name is refused before any reading, and so is a search from one rev whose
    text holds `:./` or `:../` (`<rev>^{/a:./b}`): telling the two apart needs git's own split of the
    name at its braces, which changed in git 2.49 (_path_or_search()). A message search, `:/<text>`,
    is not refused whatever its text holds: git reads a name that starts with `:/` as a search before
    any path rule (get_oid_with_context_1()), and 9b15eb208 refused one holding `:./`. MUTATE
    rev-path-ok reads such a name as any other."""
    if 'rev-path-ok' in MUTATE or (rev.startswith(':/') and len(rev) > 2):
        return False
    return re.search(r':\.\.?/', rev) is not None


def _peel(repo, which, rev, oid, path):
    """The object `oid`, which git read `rev` as, peeled in a call of its own: `<oid>^{}`, a tag
    to what it tags, anything else kept; or, for a name git may read as a path or a search
    (`path`), `<oid>^{commit}`, so that a directory, a file or an index entry it named is refused,
    or a tag of one (9b15eb208 said git could not peel such a tag; it peels, to what it tags). The
    suffix follows an object ID, so git cannot take it into the name's own text."""
    rc, out = repo.raw('rev-parse', '--verify', oid + ('^{commit}' if path else '^{}'))
    peeled, said = out.decode('ascii', 'replace').strip(), repo.err
    if rc == 0 and re.fullmatch(r'[0-9a-f]{40,64}', peeled):
        return peeled
    if path:
        rc, kind = repo.raw('cat-file', '-t', oid)
        kind = kind.decode('ascii', 'replace').strip() if rc == 0 else ''
        if kind == 'tag':                                  # a tag of a tree or a blob says so
            rc, out = repo.raw('rev-parse', '--verify', oid + '^{}')
            target = out.decode('ascii', 'replace').strip()
            if rc == 0 and re.fullmatch(r'[0-9a-f]{40,64}', target):
                rc, inner = repo.raw('cat-file', '-t', target)
                inner = inner.decode('ascii', 'replace').strip() if rc == 0 else ''
                if inner and inner != 'commit':
                    kind = 'tag of a ' + inner
        if kind not in ('commit', 'tag'):                  # a commit git cannot peel says why below
            raise GateError('%s rev `%s` names %s, not a commit: git reads the whole name first, and '
                            'only where it cannot does it take the text after a `:` as a path in a tree '
                            'or the index -- name the commit by its ID'
                            % (which, _shown(rev), 'a ' + kind if kind else
                               "an object this repository does not hold (a submodule's commit, say)"))
    raise GateError('%s rev `%s` reads as %s, which git cannot peel (git: %s)'
                    % (which, _shown(rev), oid, _shown((said.splitlines() or ['no output'])[0])))


#: The warnings git gives when it can only guess what a name means, as LC_ALL=C (QUIET) prints them:
#: object-name.c's get_oid_basic() (`log for '<ref>' only goes back to ...`, `refname '<x>' is
#: ambiguous.`) and refs.c's read_ref_at_ent() (`log for ref <ref> has gap after ...`, `... unexpectedly
#: ended on ...`), the same text at git 2.39.5 and 2.56.1. Each is matched by its head, before the name:
#: git's vreportf() cuts a warning at 4096 bytes, so for a ref name of about 4063 bytes or more the
#: tail is gone, and f377d1524 and b7554923b, which matched the whole text, scanned the guess. No other
#: warning git gives in a rev-parse starts so (in object-name.c, refs.c and refs/*.c at both versions
#: the rest are a dangling or broken ref skipped, and the like). resolve() refuses a reading with one
#: of these, and no other warning.
GUESSES = re.compile(r"warning: (log for '|log for ref |refname ')")


def _full_id_warning(line, rev, oid):
    """Whether `line`, git's `refname '<x>' is ambiguous.`, is no guess: <x> is a full object ID (hex,
    as long as the ID git printed) that also names a ref, and `rev` reads it as the ID -- bare or
    with a suffix (`<x>~1`, `<x>^`, `<x>^0`, `<x>^{commit}`): git takes 40 (or 64) hex digits for
    the object, and its own advice says such a ref is ignored. Not `<x>@{...}`, which reads the
    ref's log (an object has none) and is refused with the guesses, git's warning being the same.
    A 40-hex ref name in a repository of 64-hex IDs is a ref to git, and a guess."""
    m = re.fullmatch(r"warning: refname '(.*)' is ambiguous\.", line)
    x = m.group(1) if m else ''
    return (len(x) == len(oid) and re.fullmatch(r'[0-9a-fA-F]+', x) is not None
            and rev.startswith(x) and rev[len(x):len(x) + 2] != '@{')


def resolve(repo, rev, which='rev'):
    """The one object `rev` names. scan() reads each rev name once, here (through revs(), which
    main() calls too when the self-gate failed and no scan runs, to name a bad rev), and hands
    every git call its ID; nothing else reads the name. By name, each call resolved it anew: a
    ref that moved mid-run (a fetch, a push) gave the changed list one commit and the citer grep
    or the diff another, a false clean; and on macOS a name typed in NFD meant its NFC twin to
    the calls that recompose it (core.precomposeUnicode) and itself to those that do not --
    which calls those are depends on where the key is set. So a name that is not ASCII is read
    both ways, recomposed and as typed: one that means two objects is refused, and one that
    resolves only one way means that object. An ASCII name has nothing to recompose and is read
    once.
    Each reading asks git for the name exactly as typed, after --end-of-options, and peels the ID
    it gets in a call of its own (_peel(): `^{}` takes a tag to its commit and keeps a commit a
    commit, so the report header names the commit, and MUTATE grep-commit hands the citer grep
    the commit, as the pre-fix tool did; grep_rev() itself peels the tip to its tree). Asked for
    as `<name>^{}` in one call, as e6f690dd7 to 4d0bd75ff did, git took the suffix into the
    name's own text wherever the name left that text open: an unclosed or junk-tailed reflog
    selector (`HEAD@{1`, `HEAD@{1}.`, `HEAD@{1:2`), which git refuses as typed, read `^{` as part
    of its date and named whichever entry that date selected -- the base or the tip, or another,
    depending on the entries' dates: a clean or a false SHIFTED, as the tip or as the base;
    `<rev>:x` named a directory `x^{}` where the tree held one; and on macOS, whose regcomp
    accepts `^{}` mid-pattern, `:/alpha|beta` named the newest commit matching `alpha` alone --
    as the tip a clean, or a false SHIFTED, of a commit nobody named. A name git may read as a
    path or a search (_path_or_search(): any name holding a `:`) must read as a commit: a path to
    a directory, a file or an index entry is refused (read as a tree, `<rev>:<dir>` would scan
    that subtree as the repository, a clean), while one git reads whole as a commit runs as that
    commit -- a message search, `:/<text>`, among them. A path to a submodule's entry names that
    submodule's commit, which this repository seldom holds, and git cannot peel it then; where the
    repository does hold it, it is scanned, as git names it. A path relative to the current
    directory (_relative_path()) is refused before any reading. The readings are compared once
    peeled: an NFC tag and an NFD tag on one commit name one commit. A name no reading resolves is
    refused with git's own first line on it (an ambiguous short ID, say) -- or, where git exits 0
    but prints no one object ID (a negated `^<rev>` prints `^<oid>`), with what it printed.
    And a reading git gives only as a guess is refused, quoting git (GUESSES): where git can only
    guess it still exits 0 with an object ID, and warns -- a reflog date before the ref's log (`log
    for '<ref>' only goes back to ...`, then the log's oldest entry, which the ref need not have
    held at that date), a reflog with a gap or an early end (`log for ref <ref> has gap after
    ...`, `... unexpectedly ended on ...`; git 2.53 warns of a gap on a numeric `@{N}` too, where
    2.39 reads the entry without a word), or a name that is both a ref and a short object ID, or
    both a branch and a tag (`refname '<x>' is ambiguous.`, then the first ref); 568cd4e90 and every
    head since e6f690dd7 scanned the guess. The readings pin core.warnAmbiguousRefs on, so a user's
    config cannot silence the last. Every other warning is git's, not a guess, and the reading
    stands: a config notice that git prints on every command (`core.fsyncObjectFiles is
    deprecated`, an unknown `core.fsync` component), a dangling or broken ref git skipped, and
    `refname '<x>' is ambiguous.` where <x> is a full object ID that also names a ref and the name
    reads it as the ID, bare or with a suffix (_full_id_warning(); f377d1524 let the bare ID alone
    stand, and refused `<x>~1`). 9b15eb208 refused a reading on any warning: with such a config
    notice every run, and with one in ~/.gitconfig every self-gate fixture, ended at exit 2. git's
    stderr is read line by line at '\\n' alone: Python's splitlines() also breaks at U+0085, U+2028
    and U+2029, which a ref name may hold, so f377d1524 read a guess warning for such a name as two
    lines, matched neither, and scanned the guess (a clean).
    MUTATE rev-suffix asks for `<name>^{}` in one call again; MUTATE rev-warning-ok takes a reading
    git gives as a guess; MUTATE revs-as-typed hands every call the name, as the pre-fix tool did."""
    if _relative_path(rev):
        raise GateError('%s rev `%s` names a path relative to the current directory, which git reads from '
                        'where it runs and this gate from the top of the work tree, or is a search whose text '
                        'holds `:./` or `:../`, which this gate cannot tell from one -- name the commit by its '
                        'ID' % (which, _shown(rev)))
    path = _path_or_search(rev)
    asked = rev + '^{}' if 'rev-suffix' in MUTATE else rev
    read, said = {}, ''
    for recompose in ('false',) if rev.isascii() else ('true', 'false'):
        rc, out = repo.raw('-c', 'core.precomposeUnicode=' + recompose, '-c', 'core.warnAmbiguousRefs=true',
                           'rev-parse', '--verify', '--end-of-options', asked)
        oid = out.decode('ascii', 'replace').strip()
        warned = [l for l in repo.err.split('\n') if GUESSES.match(l) and not _full_id_warning(l, rev, oid)]
        if rc == 0 and warned and 'rev-warning-ok' not in MUTATE:
            raise GateError('%s rev `%s` is read by git only with a warning, as a guess (git: %s) -- name '
                            'the commit by its ID' % (which, _shown(rev), _shown(warned[0])))
        if rc == 0 and re.fullmatch(r'[0-9a-f]{40,64}', oid):
            read[recompose] = oid
        elif not said:                                     # git's reason; or, exit 0, what it printed
            said = (repo.err.splitlines() or ['printed `%s`, not one object ID' % oid.splitlines()[0]
                                              if oid else 'no output'])[0]
    if not read:
        raise GateError('%s rev `%s` does not name one object git can read (git: %s)'
                        % (which, _shown(rev), _shown(said)))
    peeled = {}
    for oid in read.values():
        if oid not in peeled:
            peeled[oid] = _peel(repo, which, rev, oid, path)
    read = {recompose: peeled[oid] for recompose, oid in read.items()}
    if len(set(read.values())) > 1:
        raise GateError('%s rev `%s` names two objects: %s read recomposed, as git on macOS reads it, '
                        'and %s as typed (or it moved between the two reads) -- name the one meant '
                        'by its ID' % (which, _shown(rev), read['true'], read['false']))
    return next(iter(read.values()))


def tree_of(repo, which, name, rev):
    """The tree that `rev`, the ID resolve() read for `name`, names. A rev that names neither a
    commit nor a tree is refused: every git call on it would return nothing (a blob passed as both
    revs printed `no changed files`, a clean exit 0). One that names a commit or a tree whose tree
    git cannot read -- an object missing or damaged -- is refused saying so."""
    rc, out = repo.raw('rev-parse', '--verify', '--quiet', rev + '^{tree}')
    if rc != 0:
        kind = repo.raw('cat-file', '-t', rev)[1].decode('ascii', 'replace').strip()
        if kind in ('commit', 'tree'):
            raise GateError('%s rev `%s` names a %s whose tree git cannot read -- an object is missing '
                            'or damaged' % (which, _shown(name), kind))
        raise GateError('%s rev `%s` names neither a commit nor a tree -- every git call on it '
                        'would return nothing' % (which, _shown(name)))
    return out.decode('ascii', 'replace').strip()


def revs(repo, base, tip, faults=GateError):
    """([base, tip], [their trees]): each name read once, by resolve() (as typed under MUTATE
    revs-as-typed), and the tree of the object it read, by tree_of(). Every bad rev is named, base
    first, in one GateError: scan() used to stop at the first, so a bad tip after a bad base, or a
    blob base before a bad tip, went unnamed. `faults`: what else to name rather than raise --
    main()'s failed-self-gate path passes OSError (git could not run on that rev), so that one
    rev's fault does not hide the other's reason; scan() and the self-gate let it out, and
    liveness() or guarded() names it."""
    ids, trees, bad = [], [], []
    for which, name in (('base', base), ('tip', tip)):
        try:
            ids.append(name if 'revs-as-typed' in MUTATE else resolve(repo, name, which))
            trees.append(tree_of(repo, which, name, ids[-1]))
        except faults as exc:
            bad.append(str(exc) if isinstance(exc, GateError) else
                       '%s rev `%s` could not be read -- git could not run: %s' % (which, _shown(name)[:80], exc))
    if bad:
        raise GateError('\n  '.join(bad))
    return ids, trees


def scan(repo, base, tip):
    (base, tip), trees = revs(repo, base, tip)             # each rev name read once: see resolve()
    # the tip's tree is the citer grep's rev
    changed = [p for p in repo.checked('diff', '--name-only', '-z', base, tip, '--').split('\0') if p]
    rewrites = dict.fromkeys(changed)                      # only these citers can hold a re-pin
    by_leaf = collections.defaultdict(list)
    for c in changed:
        by_leaf[c.rsplit('/', 1)[-1]].append(c)
    res = dict(base=base, tip=tip, changed=changed, found=0, tested=0, elsewhere=0,
               pinned=[], ambiguous=[], grep_errors=[], diff_errors=[])
    if not by_leaf:
        return res

    # every file, in either tree, sharing a changed file's basename
    universe = collections.defaultdict(set)
    for rev in (base, tip):
        for p in repo.tree(rev):
            leaf = p.rsplit('/', 1)[-1]
            if leaf in by_leaf:
                universe[leaf].add(p)
    universe = {leaf: sorted(ps) for leaf, ps in universe.items()}

    def lines_of(path):                                    # base if it existed there, else tip
        b = repo.blob(base, path)
        return b if b is not None else repo.blob(tip, path)

    def has_line(path, held, n):                           # `held` at base, `n` at tip
        l = lines_of(path)
        if l is None or not 0 < held <= line_count(l):
            return False
        at_tip = repo.blob(tip, path)
        return held == n or 0 < n <= line_count(l if at_tip is None else at_tip)

    # candidate citers: any tracked line at TIP mentioning a changed file's leaf
    # name followed (within a few punctuation chars) by :NNN. Deliberately
    # over-broad; resolved targets are validated after.
    # NOTE: candidate collection uses git grep with a FIXED STRING (-F), never a
    # regex. An earlier version passed an ERE to git grep and a near-identical
    # pattern to Python's re: inside a POSIX bracket expression a backslash is
    # LITERAL, so `[...\]]` demanded a literal ']' before the colon and the stage
    # silently under-collected -- it missed a citer I had already proved by hand.
    # One engine does the finding, one does the precision. Never two.
    # The tip's tree ID, not the tip as named: see citer_lines().
    tip_tree = grep_rev(repo, tip, trees[1])
    cand = collections.defaultdict(list)
    for leaf in by_leaf:
        rows, err = citer_lines(repo, leaf, tip_tree)
        if err:
            res['grep_errors'].append((leaf, err))
        for src, lno, text in rows:
            cand[src].append((lno, text, leaf))

    for src, rows in cand.items():
        for lno, text, leaf in rows:
            same = universe.get(leaf, [])
            cites = leaf_cites(text, leaf)
            for k, m in enumerate(cites):
                n, cands, held = int(m.group(2)), None, None
                for target in by_leaf[leaf]:
                    if src == target and abs(lno - n) < 3: continue
                    b, t = repo.blob(base, target), repo.blob(tip, target)
                    if b is None or t is None: continue
                    res['found'] += 1
                    if cands is None:
                        if len(same) > 1:
                            repo.load(base, same)          # one batch for the has-line test
                        held = n
                        if src in rewrites:
                            if rewrites[src] is None:
                                rewrites[src] = rewritten_lines(repo, base, tip, src)
                            i = rewrites[src].get(lno)
                            baseline = repo.blob(base, src)[i - 1] if i else None
                            held = number_at_base(baseline, leaf, k, cites)
                        cands, how = addressees(m, leaf, src, text, same, has_line, held)
                    mine = [target] if 'basename-only' in MUTATE else cands
                    if target not in mine:
                        res['elsewhere'] += 1              # it addresses another file
                        continue
                    res['tested'] += 1
                    was = held                       # dead at base: only the plain test is left
                    if not 0 < held <= line_count(b) and 'no-dead-fallback' not in MUTATE:
                        was = n
                    bl = b[was-1] if 0 < was <= line_count(b) else None
                    tl = t[n-1] if 0 < n <= line_count(t) else None
                    if bl is None: continue          # never a valid address at base
                    moved_to = 0
                    if tl is None:
                        kind, tl = 'OUT-OF-RANGE', ''
                    else:
                        kind, moved_to = verdict(repo, base, tip, target, b, t, was, n)
                    f = Finding(src, lno, target, n, kind, bl, tl, moved_to, tuple(mine), how, was)
                    # C == {T}: the cite's own text pins the changed file. Anything
                    # wider is a name shared by files the text cannot tell apart.
                    if len(mine) == 1 or 'no-uniqueness' in MUTATE:
                        if kind != 'HOLDS':
                            res['pinned'].append(f)
                    else:
                        res['ambiguous'].append(f)
    res['pinned'] = sorted(set(res['pinned']))
    res['ambiguous'] = sorted(set(res['ambiguous']))
    res['diff_errors'] = sorted(set(repo.diff_errors))
    return res


def _shown(path):
    """A path as the report prints it: in ASCII, one printed form per path, so two paths that
    look alike on screen -- one name in NFC and in NFD, a Latin `a` and a Cyrillic one -- print
    apart. Printable ASCII prints as itself and a backslash as `\\\\`, so a name that holds the
    text of an escape prints as its own; a byte that is not UTF-8 (surrogateescape, see
    citer_lines()) as `\\xNN`, NN 80-ff; a control below U+0080 as its escape (`\\n`, `\\x1b`),
    so no path can start a report line of its own or restyle the log; U+0080-U+00FF as
    `\\u00NN`, never `\\xNN`; and any other character as `\\uNNNN`, or `\\UNNNNNNNN` above
    U+FFFF. Before -z, git C-quoted a citer path; read whole, it is the path's own bytes."""
    def one(c):
        if c == '\\':
            return '\\\\'
        if ' ' <= c <= '~':
            return c
        if '\udc80' <= c <= '\udcff':
            return '\\x%02x' % (ord(c) - 0xdc00)
        if '\x80' <= c <= '\xff':
            return '\\u%04x' % ord(c)
        return c.encode('unicode_escape').decode('ascii')
    return ''.join(one(c) for c in path)


def _text(line, escaped):
    """A cited line as the report prints it: a byte that is not UTF-8 (a blob is decoded with
    surrogateescape, see Repo.load()) as `\\xNN`. Printed raw, a strict UTF-8 stdout cannot
    encode it, and the report crashed: exit 2 where the verdict was reached. `escaped` (_show()
    sets it when either line of the pair holds such a byte, and says so on a line of its own
    under the pair) prints a backslash as `\\\\` too, so a line holding the text `\\xe9` prints
    apart from one holding the byte -- in that pair, and in a pair holding no such byte, which
    prints its backslashes as they are, LaTeX included, and no such line."""
    if escaped:
        line = line.replace('\\', '\\\\')
    return line.encode('utf-8', 'surrogateescape').decode('utf-8', 'backslashreplace')


def _show(f):
    b_, t_ = f.was.strip(), f.now.strip()
    mark = '  [differs beyond col 105]' if b_[:105] == t_[:105] else ''
    escaped = re.search('[\udc80-\udcff]', b_[:105] + t_[:105]) is not None
    print(f'     was: {_text(b_[:105], escaped)}{mark}')
    print(f'     now: {_text(t_[:105], escaped)}{mark}')
    if escaped:
        print('          (escaped: \\xNN is a byte that is not UTF-8, \\\\ is one backslash)')


def _arrow(f):
    """What the report says after the verdict: the re-pin, then the true address."""
    pin = f' -- re-pinned from :{f.held}' if f.held != f.n else ''
    if f.kind == 'RE-PINNED':
        return pin + ', confirmed: that line at base held this content'
    if f.kind == 'UNCONFIRMED-RE-PIN' and not f.was.strip():
        return pin + '; a blank cited line cannot be seen to stay put, so nothing confirms this re-pin'
    if f.kind == 'UNCONFIRMED-RE-PIN':
        return pin + '; the base content is gone and this is not the line that replaced it'
    if f.kind == 'RETARGETED':
        return pin + ('; no repair to confirm: the cited line stayed put and this one kept still, or this '
                      'is text the branch added past the base end')
    if f.kind == 'SHIFTED' and not f.moved_to:
        note = 'the diff took this line out; its text survives only at other lines'
    elif f.moved_to:
        note = f'base content is now at :{f.moved_to}'
    else:
        return pin
    return f'{pin}; {note}' if pin else f' -- {note}'


def report(res, verbose=False):
    base, tip, changed = res['base'], res['tip'], res['changed']
    if not changed:                                        # the objects read, as below
        print(f'[inbound-cites] {base[:8]}..{tip[:8]}  no changed files'); return 0

    shifted = [f for f in res['pinned'] if f.kind in ROT]
    edited  = [f for f in res['pinned'] if f.kind == 'EDITED-IN-PLACE']
    repins  = [f for f in res['pinned'] if f.kind == 'RE-PINNED']
    aimed   = [f for f in res['pinned'] if f.kind == 'RETARGETED']
    amb     = res['ambiguous']
    amb_rot = [f for f in amb if f.kind in ROT]
    print(f'[inbound-cites] {base[:8]}..{tip[:8]}  changed-files={len(changed)}'
          f'  cites-found={res["found"]}  addressed-elsewhere={res["elsewhere"]}'
          f'  SHIFTED={len(shifted)} (real rot)  EDITED-IN-PLACE={len(edited)} (advisory)'
          f'  RE-PINNED={len(repins)} (confirmed repairs)  RETARGETED={len(aimed)} (advisory)'
          f'  AMBIGUOUS-BASENAME={len(amb)} (advisory; {len(amb_rot)} would read SHIFTED)')

    listed = shifted + (edited + repins + aimed if verbose else [])
    if res['found'] == 0:
        # An honest zero: liveness was PROVEN before the scan (see liveness()), so
        # "no cite names a changed file" is a finding, not a symptom.
        print('  clean — no corpus line-cite names a file this branch changed and that '
              'existed at the base; nothing could have moved')
    elif not listed:
        print('  clean — every corpus cite pinned to a changed file still holds its content')
    else:
        print()
    for f in listed:
        print(f'  {_shown(f.src)}:{f.lno}  ->  {_shown(f.target)}:{f.n}   [{f.kind}]{_arrow(f)}')
        print(f'     pinned by: {f.how}')              # the rule to argue with, if this is wrong
        _show(f)
        print()

    amb_listed = amb if verbose else amb_rot
    if amb_listed:
        print()
        print('  AMBIGUOUS-BASENAME (advisory -- never fails the run). The cite names a file by a')
        print('  basename that 2+ tracked files share, and nothing in its text says which. IF it')
        print('  means the changed file it has moved; spell the path and this checker can tell.')
        print()
    for f in amb_listed:
        leaf = f.target.rsplit('/', 1)[-1]
        others = [c for c in f.cands if c != f.target]
        more = f' (+{len(others) - 3} more)' if len(others) > 3 else ''
        print(f'  {_shown(f.src)}:{f.lno}  ->  {_shown(leaf)}:{f.n}   [AMBIGUOUS-BASENAME, {len(f.cands)} candidates'
              f' after: {f.how}]')
        print(f'     if it means {_shown(f.target)}: {f.kind}{_arrow(f)}')
        print(f'     it could equally mean: {", ".join(_shown(c) for c in others[:3])}{more}')
        if f.kind != 'HOLDS':
            _show(f)
        print()
    return 1 if shifted else 0


def liveness():
    """(reasons this run could NOT be trusted to report a zero, probes run). No
    reasons means alive.

    LIVENESS CONTROL, same shape as verify-fired-riders.py's: a FIXED positive
    control, proven before the scan, never inferred from what the scan yields. A
    checker that resolves nothing reports a clean it did not earn -- but "this
    branch's files are cited by nobody" is a true and common state, so yield is
    not evidence either way (see the docstring: 15 false aborts in 30 merges).
    The named failure modes are each tested directly instead: a bad rev and an
    erroring grep (scan() raises on the first and records the second; it reads
    the revs, once -- main() reads them instead when the self-gate failed and no
    scan runs -- so nothing here can vouch for an object the scan does not read),
    and a bad pattern or a dead decider -- which is what the self-gate
    is for. Measured precedent for the last one: an earlier build of this very
    script passed an ERE to `git grep` and a
    near-identical pattern to Python's `re`. Inside a POSIX bracket expression a
    backslash is LITERAL, so the git-grep arm silently under-collected and the
    script reported 3 moved cites where there were 79. One engine finds, one
    engine decides -- never two.
    """
    why = unfit_re()
    if why:
        return [why], 0
    dead, lines = [], []
    try:
        if not run_gate(out=lines.append):
            dead.append('the self-gate FAILED -- this build cannot fire, or fires on a cite it must not:')
            dead += ['  ' + l.strip() for l in lines if '[FAIL]' in l]
    except (FixtureError, OSError) as exc:
        # Still exit 2 -- liveness was not proven -- but name the real cause.
        dead.append('the self-gate could not be BUILT (an environment fault, not a verdict '
                    'about the checker): %s' % exc)
    return dead, len(lines)


def guarded(mode):
    """Make any crash in `mode` an exit 2. An uncaught traceback exits 1, and 1 is the
    verdict "a pinned cite moved" -- a gate that could not run must never say that."""
    def run(*args, **kwargs):
        try:
            return mode(*args, **kwargs)
        except Exception as exc:
            traceback.print_exc()
            print('[inbound-cites] ABORT: the gate crashed (%s: %s) -- no verdict was reached.'
                  % (type(exc).__name__, exc))
            return 2
    return run


def top_level_repo():
    """The real run's Repo, at the top level of the work tree. From a subdirectory git
    grep searches only that subtree and ls-tree lists paths relative to it: a clean
    that read a fraction of the corpus. A bare repo (or a cwd inside .git/) has no
    work tree and no subtree to miss, so it stays where it is."""
    here = Repo()
    if here.checked('rev-parse', '--is-inside-work-tree').strip() != 'true':
        return here
    top = Repo(cwd=here.checked('rev-parse', '--show-toplevel').rstrip('\n'))
    for k in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_COMMON_DIR'):  # relative to where we were
        if k in top.env:
            top.env[k] = os.path.abspath(top.env[k])
    return top


def scan_errors(res):
    """The git calls of a scan that failed: any one voids its answer."""
    return (['`git grep` failed while collecting citers of %r (%s)' % err for err in res['grep_errors']]
            + ['`git diff-tree` exited with an error on %r' % path for path in res['diff_errors']])


@guarded
def main(base, tip, verbose=False, repo=None):
    if repo is None:
        try:
            repo = top_level_repo()
        except GateError as exc:
            print('[inbound-cites] ABORT: cannot start -- not in a repository git can read: %s' % exc)
            return 2
    dead, n_probes = liveness()
    res = None
    if not dead:
        try:
            res = scan(repo, base, tip)
        except GateError as exc:
            dead = [str(exc)]
        else:
            dead = scan_errors(res)
    else:                                                  # no scan: a bad rev is named all the same
        try:
            revs(repo, base, tip, faults=(GateError, OSError))
        except GateError as exc:
            dead = [str(exc)] + dead
    if dead:
        print('[inbound-cites] ABORT: liveness failed -- a clean report here would be false.')
        for why in dead:
            print('  ' + why)
        return 2
    print('[inbound-cites] liveness OK — both revs resolve, each read once as one object, every object '
          'read, no grep or diff error, self-gate %d/%d (a planted shifted cite fires; a cite to a '
          'same-named sibling does not; a correct re-pin passes; a wrong one fires; a damaged object '
          'aborts; every citer row reads whole under hostile grep config; every path and line is read '
          'as its own bytes).' % (n_probes, n_probes))
    return report(res, verbose)


# ------------------------------------------------------------------- fixtures
#
# One throwaway repo, three files named main.tex (B, A, and a third that never
# changes), one unique basename, two citing files. Trees are built with
# `git write-tree` (a tree holding a name or a line that some filesystem would not write as
# its own bytes, see _store_only(), goes straight to the object store, _object_tree); the two
# probes that need a commit (a checked-out submodule, a commit tip) use `git commit-tree` under
# FIXTURE_IDENTITY, unsigned: no user identity, no signing. `init --template=`
# copies in no template, but a hook set by core.hooksPath still runs, and one that
# rejects a ref update aborts the self-gate (exit 2, quoting git).

B = 'manuscript/vol_1_foundations/main.tex'            # the short volume main
A = 'papers/letter/main.tex'                           # the long same-named sibling
THIRD = 'manuscript/vol_2_subatomic/main.tex'
UNIQUE = 'src/unique_mod.py'
CITERS = 'docs/citers.md'
NOTES = 'manuscript/vol_1_foundations/notes.md'        # a citer BESIDE B
LONG = 'manuscript/vol_1_foundations/tables.tex'       # big enough that git STREAMS it
COLON = 'docs/a:b.md'                                  # a citer whose path holds a colon
ACCENT = 'manuscript/vol_1_foundations/not\u00e9s.md'  # a citer beside B, name not ASCII
DASH = 'src/-dash_mod.py'                              # a changed file named like an option
BRACKET = 'src/notes[1].md'                            # a changed file named like a pattern
BINARY = 'assets/fig.pdf'                              # a binary file that names B's leaf
CITER_FILES = (CITERS, NOTES, COLON, ACCENT, BINARY)

#: Config that reshapes a `git grep` row when the call leaves it to config (citer_lines()).
#: Every fixture repo carries it, so every self-gate verdict is reached under it -- the
#: colour and the column probe each with the other's trigger benign. (`diff.default.binary`,
#: which hides every file from -I, is set by its own probe alone: in every fixture it would
#: also turn each plain `git diff` a test runs into `Binary files ... differ`.) So a test that
#: runs git porcelain in a fixture repo and parses what it prints pins its own output flags.
#: color.grep outranks color.ui, so a `color.grep = never` in ~/.gitconfig would otherwise
#: disarm the colour; and `normal` in a slot that wraps a field (filename, lineNumber, match)
#: changes what the colour probe reads with its pin off (all three together disarm it) -- so
#: the slot colours are set too, to git's defaults. core.quotePath=true is git's default, set
#: so a user's `false` cannot hide the quoting; grep.lineNumber=false likewise, so a user's
#: `true` cannot hide a missing -n. submodule.recurse bites wherever an active submodule's
#: repository is present -- checked out, or kept in .git/modules -- which in the fixtures is
#: GREP's submodule probe alone. The repo's own config is read after the system and global
#: files, so it wins over both; only a worktree config, -c or GIT_CONFIG_* is read after it,
#: and the fixtures scrub GIT_* and init with --template=, which keeps out a template's
#: config.worktree. Two keys shape no row. grep.patternType=basic: the real call's -F
#: outranks it, but MUTATE grep-no-F drops -F, and a user's `fixed` would then keep the
#: bracket probe's leaf literal and hide the missing -F (`basic` also outranks
#: grep.extendedRegexp). core.precomposeUnicode=true, what `git init` writes on macOS when
#: no config sets it: under a global `false`, on a filesystem that stores names in NFD
#: (HFS+), `git add` records the NFD bytes of a non-ASCII name. No self-gate verdict depends
#: on it -- every fixture tree with a non-ASCII path is built in the object store
#: (_store_only) -- but a test that builds one with _write_tree() does. Off macOS git
#: ignores it.
HOSTILE = (('color.ui', 'always'), ('color.grep', 'always'), ('color.grep.filename', 'magenta'),
           ('color.grep.lineNumber', 'green'), ('color.grep.column', 'green'),
           ('color.grep.separator', 'cyan'), ('color.grep.match', 'bold red'),
           ('grep.column', 'true'), ('grep.lineNumber', 'false'), ('core.quotePath', 'true'),
           ('submodule.recurse', 'true'), ('grep.patternType', 'basic'),
           ('core.precomposeUnicode', 'true'))
#: commit-tree under this identity needs no user identity (and --no-gpg-sign signs nothing)
FIXTURE_IDENTITY = dict(GIT_AUTHOR_NAME='fixture', GIT_AUTHOR_EMAIL='fixture@invalid',
                        GIT_COMMITTER_NAME='fixture', GIT_COMMITTER_EMAIL='fixture@invalid',
                        GIT_AUTHOR_DATE='2000-01-01T00:00:00Z',
                        GIT_COMMITTER_DATE='2000-01-01T00:00:00Z')
SUBMODULE = 'sibling'
SUBMODULE_CITE = 'its own cite, in a checked-out submodule: `manuscript/vol_1_foundations/main.tex:5`'

#: probe key -> (citing file, citing text). Every cite targets a line that exists.
PROBES = collections.OrderedDict([
    ('explicit-A',      (CITERS, 'Letter abstract floor, `papers/letter/main.tex:5` (explicit path to A)')),
    ('explicit-B',      (CITERS, 'vol 1 frontmatter, `manuscript/vol_1_foundations/main.tex:5`')),
    ('no-manuscript-B', (CITERS, 'same file without the leading dir: `vol_1_foundations/main.tex:6`')),
    ('abbreviated-B',   (CITERS, 'abbreviated volume dir: `vol_1/main.tex:7`')),
    ('elided-A',        (CITERS, 'elided path: `papers/.../main.tex:8`')),
    ('repo-root-B',     (CITERS, 'rooted at this repo: `AVE-Core/manuscript/vol_1_foundations/main.tex:9`')),
    ('absolute-B',      (CITERS, 'absolute, through the workspace umbrella dir: '
                                 '`/Users/someone/AVE-staging/AVE-Core/manuscript/vol_1_foundations/main.tex:13`')),
    ('sibling-repo',    (CITERS, 'another repo entirely: `AVE-HOPF/manuscript/vol_1_foundations/main.tex:5`')),
    ('same-line-B',     (CITERS, 'see `manuscript/vol_1_foundations/main.tex` frontmatter, then `main.tex:10`')),
    ('bare-ambiguous',  (CITERS, 'a bare `main.tex:4` names nobody in particular')),
    ('bare-has-line-A', (CITERS, 'a bare `main.tex:30` -- only the Letter is that long')),
    ('suffix-collision', (CITERS, 'a different file whose name ENDS in the leaf: `domain.tex:5`')),
    ('unique',          (CITERS, 'a basename only one file carries: `unique_mod.py:10`')),
    ('link-target-B',   (NOTES, 'link form, target beside the citer: [frontmatter](main.tex):11')),
    ('link-text-B',     (NOTES, 'link form, cite inside the text: [`main.tex:12`](./main.tex)')),
    ('beside-B-bare',   (NOTES, 'a bare `main.tex:3` from beside B is STILL ambiguous -- no same-directory rule')),
    ('long-file',       (CITERS, 'a long file, cited near its end: `tables.tex:290`')),
])

#: The citer reader's probes (GREP, below). Not in ALL: the addressing checks are unchanged.
GREP_PROBES = collections.OrderedDict([
    ('colon-citer-B',   (COLON, 'from a citer whose path holds a colon: '
                                '`manuscript/vol_1_foundations/main.tex:5`')),
    ('accent-link-B',   (ACCENT, 'link form, from a citer whose name is not ASCII: [frontmatter](main.tex):11')),
    ('dash-leaf',       (CITERS, 'a file whose name starts with a dash: `src/-dash_mod.py:10`')),
    ('bracket-leaf',    (CITERS, 'a file whose name holds a bracket: `src/notes[1].md:10`')),
    ('binary-B',        (BINARY, '%PDF-1.4\0\0 /Title (manuscript/vol_1_foundations/main.tex:5) \0')),
])
CITES = collections.OrderedDict(list(PROBES.items()) + list(GREP_PROBES.items()))


def _numbered(tag, k):
    return ['%s line %d' % (tag, i) for i in range(1, k + 1)]


def _files(keys, moved=()):
    """Fixture tree. `moved` files get three lines inserted at the top, so every
    line below keeps its content at a NEW address -- the definition of SHIFTED."""
    files = {B: _numbered('vol1', 14), A: _numbered('letter', 40),
             THIRD: _numbered('vol2', 14), UNIQUE: _numbered('code', 20),
             LONG: _numbered('table row of a long file', 300), DASH: _numbered('dash', 20),
             BRACKET: _numbered('bracket', 20)}
    for p in moved:
        files[p] = ['inserted %d' % i for i in (1, 2, 3)] + files[p]
    for citer in CITER_FILES:
        lines = [CITES[k][1] for k in keys if CITES[k][0] == citer]
        if lines or citer in (CITERS, NOTES):
            files[citer] = lines or ['(no cites)']
    return files


class FixtureError(RuntimeError):
    """The throwaway repo could not be BUILT. An environment fault (a read-only
    TMPDIR, a git that will not init), never a verdict about the checker."""


def _write_tree(repo, root, files):
    for name in os.listdir(root):
        if name != '.git':
            full = os.path.join(root, name)
            shutil.rmtree(full) if os.path.isdir(full) else os.remove(full)
    for path, lines in files.items():
        full = os.path.join(root, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, 'w', encoding='utf-8') as fh:
            fh.write('\n'.join(lines) + '\n')
    if repo.raw('add', '-A', '-f', '.')[0] != 0:
        raise FixtureError('`git add` failed in %s: %s' % (root, repo.err or 'no output'))
    rc, out = repo.raw('write-tree')
    tree = out.decode('ascii', 'replace').strip()
    if rc != 0 or not re.fullmatch(r'[0-9a-f]{40,64}', tree):
        raise FixtureError('`git write-tree` failed in %s: %s' % (root, repo.err or 'no output'))
    return tree


def _store_only(files):
    """True when some filesystem would not write the fixture through a work tree as its own
    bytes: a path with anything but printable ASCII or with one of `:*?<>|"\\`, or a line
    holding a byte that is not UTF-8. Its tree then goes straight to the object store
    (_object_tree), where its bytes are the bytes the fixture wrote on every filesystem. Most
    filesystems write most such names; the routing is by the worst one. Written through a work
    tree, a name that is not UTF-8 is refused (APFS); a non-ASCII one can come back in NFD (HFS+, or Linux's
    hfsplus driver, with no recomposition off macOS), and macOS `git add` recomposes one in
    NFD; Linux's vfat driver refuses a control character and each of those eight; and a text
    file is written as UTF-8, which a byte that is not UTF-8 is not."""
    return (any(not ' ' <= c <= '~' or c in ':*?<>|"\\' for path in files for c in path)
            or any(re.search(r'[\udc80-\udcff]', '\n'.join(lines)) for lines in files.values()))


def _object_tree(repo, files):
    """The tree of `files`, written straight to the object store (see _store_only()): each blob
    with hash-object, which reads stdin with no path, so no filter or line-ending rule applies,
    and each directory with `git mktree`, deepest first. No index is involved, so no index
    setting can change the tree -- core.splitIndex with feature.manyFiles or index.skipHash
    empties a scratch index's tree on git 2.40 and later -- and the tree is read back: one that
    does not hold exactly the fixture's files is refused."""
    def run(*a, stdin=None):
        rc, out = repo.raw(*a, stdin=stdin)
        oid = out.decode('ascii', 'replace').strip()
        if rc != 0 or not re.fullmatch(r'[0-9a-f]{40,64}', oid):
            raise FixtureError('`git %s` failed in %s: %s' % (a[0], repo.cwd, repo.err or 'no output'))
        return oid.encode('ascii')

    blobs = {path.encode('utf-8', 'surrogateescape'):
             run('hash-object', '-w', '--stdin', stdin=('\n'.join(lines) + '\n').encode('utf-8', 'surrogateescape'))
             for path, lines in files.items()}

    def tree(prefix):
        rows, dirs = [], set()
        for path, oid in blobs.items():
            if path.startswith(prefix):
                name, slash, _ = path[len(prefix):].partition(b'/')
                if slash:
                    dirs.add(name)
                else:
                    rows.append(b'100644 blob %s\t%s\0' % (oid, name))
        rows += [b'040000 tree %s\t%s\0' % (tree(prefix + name + b'/'), name) for name in sorted(dirs)]
        return run('mktree', '-z', stdin=b''.join(rows))

    root = tree(b'')
    rc, out = repo.raw('ls-tree', '-r', '-z', root.decode('ascii'))
    held = {}
    for row in out.split(b'\0'):
        meta, tab, path = row.partition(b'\t')
        if tab:
            held[path] = meta.split(b' ')[-1]
    if rc != 0 or held != blobs:
        raise FixtureError("the tree written to the object store in %s holds %d of the fixture's %d files"
                           % (repo.cwd, len(set(held.items()) & set(blobs.items())), len(blobs)))
    return root.decode('ascii')


def config_text(config):
    """(key, value) pairs as git config file text: `a.b` -> [a] b, `a.b.c` -> [a "b"] c. The
    value and subsection are quoted, so `#`, `;`, a leading space, `"` or `\\` survive. A
    name whose section or key is empty is refused."""
    def quoted(s):
        return '"%s"' % s.replace('\\', '\\\\').replace('"', '\\"')
    out = []
    for key, value in config:
        section, _, name = key.rpartition('.')
        head, _, sub = section.partition('.')
        if not head or not name:
            raise FixtureError('not a `section.key` config name: %r' % key)
        out.append('[%s%s]\n\t%s = %s\n' % (head, ' ' + quoted(sub) if sub else '', name, quoted(value)))
    return ''.join(out)


def _add_submodule(repo, root, tip):
    """`tip` plus a checked-out submodule at SUBMODULE whose own notes.md cites B by path:
    a gitlink, a .gitmodules naming it, and `active = true` in config (it outranks a global
    `submodule.active` pathspec that leaves it out). Built with write-tree and commit-tree
    under FIXTURE_IDENTITY, unsigned: it needs no user identity and signs nothing. `add -f`:
    a global excludesFile must not keep notes.md out and leave the probe nothing to recurse
    into. `init --template=`: no template config, hooks or excludes reach the sub-repo."""
    def run(r, *a, stdin=None):
        rc, out = r.raw(*a, stdin=stdin)
        if rc != 0:
            raise FixtureError('`git %s` failed in %s: %s' % (' '.join(a), r.cwd, r.err or 'no output'))
        return out.decode('ascii', 'replace').strip()

    sub = Repo(cwd=os.path.join(root, SUBMODULE), scrub_env=True)
    sub.env.update(FIXTURE_IDENTITY)
    modules = '[submodule "%s"]\n\tpath = %s\n\turl = ./%s\n' % ((SUBMODULE,) * 3)
    try:
        os.makedirs(sub.cwd)
        with open(os.path.join(sub.cwd, 'notes.md'), 'w', encoding='utf-8') as fh:
            fh.write(SUBMODULE_CITE + '\n')
        with open(os.path.join(root, '.gitmodules'), 'w', encoding='utf-8') as fh:
            fh.write(modules)
        with open(os.path.join(root, '.git', 'config'), 'a', encoding='utf-8') as fh:
            fh.write(config_text([('submodule.%s.url' % SUBMODULE, './' + SUBMODULE),
                                  ('submodule.%s.active' % SUBMODULE, 'true')]))
    except OSError as exc:
        raise FixtureError('could not write the submodule fixture in %s: %s' % (root, exc))
    run(sub, 'init', '-q', '--template=')
    run(sub, 'add', '-A', '-f')
    commit = run(sub, 'commit-tree', '--no-gpg-sign', '-m', 'fixture', run(sub, 'write-tree'))
    blob = run(repo, 'hash-object', '-w', '--stdin', stdin=modules.encode('utf-8'))
    run(repo, 'read-tree', '--no-recurse-submodules', tip)
    run(repo, 'update-index', '--add', '--cacheinfo', '100644,%s,.gitmodules' % blob,
        '--cacheinfo', '160000,%s,%s' % (commit, SUBMODULE))
    return run(repo, 'write-tree')


@contextlib.contextmanager
def two_trees(base_files, tip_files, damage=(), config=HOSTILE, submodule=False, attributes=None):
    """A throwaway repo holding a base tree and a tip tree: yields (repo, base, tip).

    `damage`: ('base' | 'tip', path, 'delete' | 'truncate') -- after both trees are
    written, that object (blob or subtree) is deleted from the object store, or its
    loose file cut to half, so the trees still name it. `config`: (key, value) pairs
    written to the repo's own config, which outranks ~/.gitconfig (appended in one write,
    not one `git config` process per key: the self-gate builds dozens of these per run).
    `init --template=`: a user's init.templateDir copies nothing in -- not a config file
    that ends without a newline (the config written here would run on from its last line),
    not a hook. `submodule`: the tip also holds a checked-out submodule (_add_submodule).
    `attributes`: a line for .git/info/attributes, and the tip becomes a COMMIT of its tree,
    so that a grep of the tip as named would look the attributes up (citer_lines()). A tree
    that some filesystem would not write as its own bytes is written straight to the object
    store (_store_only, _object_tree).
    `config` is HOSTILE by default, so a test that runs git porcelain in the repo and parses
    what it prints must pin its own output flags (--no-color, -n, --no-column)."""
    root = tempfile.mkdtemp(prefix='inbound-cite-selftest-')
    try:
        repo = Repo(cwd=root, scrub_env=True)
        if repo.raw('init', '-q', '--template=')[0] != 0:
            raise FixtureError('`git init` failed in %s: %s' % (root, repo.err or 'no output'))
        try:
            with open(os.path.join(root, '.git', 'config'), 'a', encoding='utf-8') as fh:
                fh.write(config_text(config))
            if attributes:
                os.makedirs(os.path.join(root, '.git', 'info'), exist_ok=True)
                with open(os.path.join(root, '.git', 'info', 'attributes'), 'w', encoding='utf-8') as fh:
                    fh.write(attributes + '\n')
        except OSError as exc:
            raise FixtureError('could not write the fixture config in %s: %s' % (root, exc))
        base, tip = (_object_tree(repo, files) if _store_only(files) else _write_tree(repo, root, files)
                     for files in (base_files, tip_files))
        if submodule:
            tip = _add_submodule(repo, root, tip)
        if attributes:
            repo.env.update(FIXTURE_IDENTITY)
            rc, out = repo.raw('commit-tree', '--no-gpg-sign', '-m', 'fixture', tip)
            tip = out.decode('ascii', 'replace').strip()
            if rc != 0 or not re.fullmatch(r'[0-9a-f]{40,64}', tip):
                raise FixtureError('`git commit-tree` failed in %s: %s' % (root, repo.err or 'no output'))
        for side, path, how in damage:
            rc, out = repo.raw('rev-parse', '--verify', '--quiet',
                               '%s:%s' % (base if side == 'base' else tip, path))
            oid = out.decode('ascii', 'replace').strip()
            if rc != 0 or not re.fullmatch(r'[0-9a-f]{40,64}', oid):
                raise FixtureError('no object for %s:%s to damage: %s' % (side, path, repo.err or oid))
            loose = os.path.join(root, '.git', 'objects', oid[:2], oid[2:])
            try:
                if how == 'delete':
                    os.remove(loose)
                else:
                    with open(loose, 'rb') as fh:
                        data = fh.read()
                    os.chmod(loose, 0o644)
                    with open(loose, 'wb') as fh:
                        fh.write(data[:len(data) // 2])
            except OSError as exc:
                raise FixtureError('could not %s the object for %s:%s: %s' % (how, side, path, exc))
        yield repo, base, tip
    finally:
        shutil.rmtree(root, ignore_errors=True)


def fixture_repo(keys, moved, config=HOSTILE, submodule=False, attributes=None):
    return two_trees(_files(keys), _files(keys, moved), config=config, submodule=submodule,
                     attributes=attributes)


def fixture_scan(keys, moved):
    """Run the REAL scan() over a throwaway repo.

    Returns ({probe: kind} pinned, {probe: kind} ambiguous, exit code, raw result)."""
    with fixture_repo(keys, moved) as (repo, base, tip):
        res = scan(repo, base, tip)
    where = {}
    for citer in CITER_FILES:
        for i, k in enumerate([k for k in keys if CITES[k][0] == citer], 1):
            where[(citer, i)] = k
    pinned = {where[(f.src, f.lno)]: f.kind for f in res['pinned']}
    amb = {where[(f.src, f.lno)]: f.kind for f in res['ambiguous']}
    return pinned, amb, (1 if any(k in ROT for k in pinned.values()) else 0), res


# One branch, one target changed every way a cite can care about, and one citing
# file with a line per way its author can respond: three lines go in at :5 (one of
# them a look-alike `\begin{itemize}`), `four` is rewritten, `block ...` moves to the
# end, the second `\item a` is taken out.

TARGET = 'manuscript/vol_1_foundations/target.md'
SHORT = 'docs/short/target.md'                         # only has-line tells a bare name apart
REPINNED = 'docs/repins.md'
ITEMIZE, ENDIZE = r'\begin{itemize}', r'\end{itemize}'
TARGET_BASE = ['one', ITEMIZE, r'\item a', ENDIZE,                   # :1-4
               'two', ITEMIZE, r'\item b', ENDIZE,                   # :5-8
               'three', 'four', 'five',                               # :9-11
               'block head', ITEMIZE, 'block tail',                   # :12-14
               'six', r'\item a', 'seven', 'eight', 'nine', 'ten',    # :15-20
               'eleven', 'twelve']                                    # :21-22
TARGET_TIP = ['one', ITEMIZE, r'\item a', ENDIZE,                    # :1-4
              'inserted 1', ITEMIZE, 'inserted 3',                    # :5-7
              'two', ITEMIZE, r'\item b', ENDIZE,                    # :8-11
              'three', 'four REWRITTEN', 'five',                      # :12-14
              'six', 'seven', 'eight', 'nine', 'ten',                 # :15-19
              'eleven', 'twelve',                                     # :20-21
              'block head', ITEMIZE, 'block tail']                    # :22-24
PATHED = 'vol_1_foundations/target.md'

# A second target for what the first has no room for. `same` :4 goes to both :6 and
# :8, a tie, and a third `same` keeps still at the end. The blanks :11 and :13 move,
# `one` is rewritten, and :17, one past the 16-line base, is text the branch added.
EDGES = 'manuscript/vol_1_foundations/edges.md'
EDGES_BASE = ['swap a', 'x', 'swap b',                                # :1-3
              'same', 'p', 'q', 'r', 's', 't',                        # :4-9
              'one', '', 'two', '', 'three',                          # :10-14
              '  indented', 'same']                                   # :15-16
EDGES_TIP = ['swap b', 'x', 'swap a',                                 # :1-3
             'p', 'q', 'same', 'r', 'same', 's', 't',                 # :4-10
             'inserted', 'one REWRITTEN', '', 'two', '', 'three',     # :11-16
             'added', 'indented', 'same']                             # :17-19
EDGED = 'vol_1_foundations/edges.md'

# A third: two lines in after `g1`, which stays put, push `g3` past the 5-line base
# end, where the diff leaves it alone. The last `dup` is taken out, its text still at
# :4, and `added g` replaces it past the base end.
GROWN = 'manuscript/vol_1_foundations/grown.md'
GROWN_BASE = ['g1', 'dup', 'g2', 'g3', 'dup']
GROWN_TIP = ['g1', 'new 1', 'new 2', 'dup', 'g2', 'g3', 'added g']
GROWED = 'vol_1_foundations/grown.md'


def _cite(key, *numbers, leaf=PATHED):
    return key + ': ' + ' and '.join('`%s:%d`' % (leaf, n) for n in numbers)


def _rows(key, *rows, leaf=PATHED):
    """Table rows alike but for their digits: a row id and the number it cites."""
    return tuple('%s: row %d `%s:%d`' % (key, i, leaf, n) for i, n in rows)


def _edge(key, *numbers):
    return _cite(key, *numbers, leaf=EDGED)


BETWEEN = ('swap: anchor', 'swap: anchor too')          # two lines, so git keeps these and not a row

#: key -> (citing line at base, citing line at tip, what it must read as
#: [(number held at base, number at tip, kind, address reported)], what that proves).
REPINS = collections.OrderedDict([
    ('correct', (_cite('correct', 9), _cite('correct', 12), [(9, 12, 'RE-PINNED', 12)],
                 'a correct re-pin passes')),
    ('wrong', (_cite('wrong', 9), _cite('wrong', 13), [(9, 13, 'SHIFTED', 12)],
               'a wrong re-pin still fails, and the report gives the right number')),
    ('prose', ('prose: was worded `%s:11`' % PATHED, 'prose: reworded, and `%s:14`' % PATHED,
               [(11, 14, 'RE-PINNED', 14)], 'a re-pin on a line whose prose changed too passes')),
    ('moved', (_cite('moved', 17), _cite('moved', 16), [(17, 16, 'RE-PINNED', 16)],
               'a re-pin on a citer line that also moved passes')),
    ('two', (_cite('two', 18, 19), _cite('two', 17, 18),
             [(18, 17, 'RE-PINNED', 17), (19, 18, 'RE-PINNED', 18)],
             'two re-pins on one line are paired in order')),
    ('swapped', (_cite('swapped', 18, 19), _cite('swapped', 18, 17),
                 [(18, 18, 'SHIFTED', 17), (19, 17, 'SHIFTED', 18)],
                 'two cites swapped on one line fail: the right content, the wrong cite')),
    ('lookalike', (_cite('lookalike', 6), _cite('lookalike', 2), [(6, 2, 'SHIFTED', 9)],
                   'a re-pin onto an identical line elsewhere fails: the diff says :9')),
    ('lookalike-gone', (_cite('lookalike-gone', 16), _cite('lookalike-gone', 3), [(16, 3, 'SHIFTED', 0)],
                        'a re-pin onto a look-alike of a line the diff took out fails: no address is no agreement')),
    ('blank-right', (_edge('blank-right', 11), _edge('blank-right', 13), [(11, 13, 'RE-PINNED', 13)],
                     'a correct re-pin of a blank line passes: the diff says where it went')),
    ('blank-wrong', (_edge('blank-wrong', 11), _edge('blank-wrong', 15), [(11, 15, 'SHIFTED', 13)],
                     'a re-pin onto another blank line fails, with the right number')),
    ('tie-near', (_edge('tie-near', 4), _edge('tie-near', 6), [(4, 6, 'RE-PINNED', 6)],
                  'a re-pin onto one side of a tie passes: the diff put the line there')),
    ('tie-far', (_edge('tie-far', 4), _edge('tie-far', 8), [(4, 8, 'RE-PINNED', 8)],
                 'and so does one onto the other side: the diff cannot tell them apart')),
    ('tie-off', (_edge('tie-off', 4), _edge('tie-off', 19), [(4, 19, 'SHIFTED', 0)],
                 'a re-pin onto a look-alike off the tie fails, and does not guess a side')),
    ('tie-frozen', (_edge('tie-frozen', 4), _edge('tie-frozen', 4), [(4, 4, 'SHIFTED', 0)],
                    'a cite left on a tied line is reported with no address')),
    ('indented', (_edge('indented', 15), _edge('indented', 15), [(15, 15, 'SHIFTED', 18)],
                  'a line that lost its indent is confirmed after strip, as the verdict compares it')),
    ('rewritten', (_cite('rewritten', 10), _cite('rewritten', 13), [(10, 13, 'EDITED-IN-PLACE', 0)],
                   'a re-pin onto the row that replaced the cited one is advisory')),
    ('gone', (_cite('gone', 10), _cite('gone', 5), [(10, 5, 'UNCONFIRMED-RE-PIN', 0)],
              'a re-pin away from content that is gone cannot be confirmed, and fails')),
    ('bare-past-end', (_cite('bare-past-end', 14, leaf='target.md'), _cite('bare-past-end', 24, leaf='target.md'),
                       [(14, 24, 'RE-PINNED', 24)],
                       'a bare re-pin past the end of the base file still has its addressee')),
    ('bare-wrong', (_cite('bare-wrong', 14, leaf='target.md'), _cite('bare-wrong', 23, leaf='target.md'),
                    [(14, 23, 'SHIFTED', 24)],
                    'a wrong bare re-pin past the end of the base file is not dropped silently')),
    ('bare-past-tip', (_cite('bare-past-tip', 14, leaf='target.md'), _cite('bare-past-tip', 25, leaf='target.md'),
                       [(14, 25, 'OUT-OF-RANGE', 0)],
                       'and one past the end of the tip file gates, one line past it: no such line exists')),
    ('bare-narrowed', (_cite('bare-narrowed', 5, leaf='target.md'), _cite('bare-narrowed', 12, leaf='target.md'),
                       [(5, 12, 'SHIFTED', 8)],
                       'a wrong bare re-pin only one file can hold at tip stays pinned to it, and gates')),
    ('deleted-sibling', ((_cite('deleted-sibling', 9), _cite('deleted-sibling', 11)), _cite('deleted-sibling', 12),
                         [(12, 12, 'SHIFTED', 22)],
                         'two rows alike, one gone and one re-pinned: nothing says which, so no number is read')),
    ('row-id', (_rows('row-id', (1, 9), (2, 11)), _rows('row-id', (2, 12)), [(12, 12, 'SHIFTED', 22)],
                'and a row that never held :9 does not pass on the strength of a sibling that did')),
    ('reversal', (_rows('reversal', (1, 9), (2, 11), (3, 14)), _rows('reversal', (3, 14), (2, 11), (1, 9)),
                  [(9, 9, 'SHIFTED', 12), (11, 11, 'SHIFTED', 14), (14, 14, 'SHIFTED', 24)],
                  'rows reversed with their numbers intact are nobody\'s re-pin')),
    ('swap', (_rows('swap', (1, 1), leaf=EDGED) + BETWEEN + _rows('swap', (2, 3), leaf=EDGED),
              _rows('swap', (2, 3), leaf=EDGED) + BETWEEN + _rows('swap', (1, 1), leaf=EDGED),
              [(1, 1, 'SHIFTED', 3), (3, 3, 'SHIFTED', 1)],
              'a target swap under two rows swapped whole does not read as two repairs')),
    ('rewrite', ('rewrite: an old sentence, `%s:9`' % PATHED, 'rewrite: nothing to do with it, `%s:2`' % PATHED,
                 [(9, 2, 'SHIFTED', 12)],
                 'a line rewritten in place is the re-pin of the line it replaced, whatever its prose')),
    ('longer', ('longer: was worded `%s:9`' % PATHED, ('longer: now worded `%s:12`' % PATHED, 'longer: and a new line'),
                [(12, 12, 'SHIFTED', 22)], 'a hunk that grew pairs nothing: which line replaced which is a guess')),
    ('taken', ('taken: see `%s:9`' % PATHED, ('taken: a new line, `%s:1`' % PATHED, 'taken: see `%s:12`' % PATHED),
               [(9, 12, 'RE-PINNED', 12)], 'a base line already paired is not paired twice')),
    ('added-cite', (_cite('added-cite', 9), _cite('added-cite', 12, 14),
                    [(12, 12, 'SHIFTED', 22), (14, 14, 'SHIFTED', 24)],
                    'a line that gained a cite pairs nothing: each cite keeps the plain test')),
    ('missed-onto-still', (_cite('missed-onto-still', 9), _cite('missed-onto-still', 2),
                           [(9, 2, 'SHIFTED', 12)],
                           'a re-pin that misses onto a line that kept still fails: its content moved')),
    ('past-tip-end', (_cite('past-tip-end', 9), _cite('past-tip-end', 99), [(9, 99, 'OUT-OF-RANGE', 0)],
                      'a re-pin past the end of the tip file fails, though the plain test skips it')),
    ('tip-end-plus-one', (_cite('tip-end-plus-one', 10), _cite('tip-end-plus-one', 25),
                          [(10, 25, 'OUT-OF-RANGE', 0)],
                          ':25, one past the 24-line tip, is out of range: a final newline is not a line')),
    ('frozen-past-base', (_cite('frozen-past-base', 23), _cite('frozen-past-base', 23), [],
                          'a cite one past the base end never had an address, so there is nothing to test')),
    ('retargeted', (_cite('retargeted', 1), _cite('retargeted', 3), [(1, 3, 'RETARGETED', 0)],
                    'the cited line stayed put and the new one kept still: no repair, so advisory')),
    ('base-end-plus-one', (_edge('base-end-plus-one', 2), _edge('base-end-plus-one', 17),
                           [(2, 17, 'RETARGETED', 0)],
                           ':17, one past the 16-line base, is text the branch added: a re-pin there from a '
                           'line that stayed put is a retarget')),
    ('retargeted-gone-added', (_edge('retargeted-gone-added', 10), _edge('retargeted-gone-added', 17),
                               [(10, 17, 'RETARGETED', 0)],
                               'and so is one from gone content onto that added line: the #915 glossary shape')),
    ('moved-onto-added', (_edge('moved-onto-added', 12), _edge('moved-onto-added', 17), [(12, 17, 'SHIFTED', 14)],
                          'but not when the cited content moved to another line: that is a wrong re-pin')),
    ('retargeted-gone', (_cite('retargeted-gone', 10), _cite('retargeted-gone', 1),
                         [(10, 1, 'UNCONFIRMED-RE-PIN', 0)],
                         'a re-pin away from gone content onto a line that kept still is no retarget, and fails')),
    ('retargeted-new', (_cite('retargeted-new', 1), _cite('retargeted-new', 24),
                        [(1, 24, 'SHIFTED', 1)],
                        'a re-pin past the base end onto a line a block move carried there is no retarget')),
    ('moved-past-end', (_cite('moved-past-end', 1, leaf=GROWED), _cite('moved-past-end', 6, leaf=GROWED),
                        [(1, 6, 'SHIFTED', 1)],
                        'nor one past the base end onto a line the diff left alone: it was in the file before')),
    ('tie-onto-added', (_edge('tie-onto-added', 4), _edge('tie-onto-added', 17), [(4, 17, 'SHIFTED', 0)],
                        'nor one onto added text from content put back at two tied lines: it moved')),
    ('taken-out-onto-added', (_cite('taken-out-onto-added', 5, leaf=GROWED),
                              _cite('taken-out-onto-added', 7, leaf=GROWED), [(5, 7, 'SHIFTED', 0)],
                              'nor from a line the diff took out whose text survives elsewhere: it is not gone')),
    ('blank-onto-added', (_edge('blank-onto-added', 11), _edge('blank-onto-added', 17),
                          [(11, 17, 'UNCONFIRMED-RE-PIN', 0)],
                          'nor from a blank cited line: it cannot be seen to stay put')),
    ('taken-out-onto-still', (_cite('taken-out-onto-still', 16), _cite('taken-out-onto-still', 1),
                              [(16, 1, 'SHIFTED', 0)],
                              'a re-pin away from a line the diff took out, onto a line that kept still, fails')),
    ('tie-onto-still', (_edge('tie-onto-still', 4), _edge('tie-onto-still', 2), [(4, 2, 'SHIFTED', 0)],
                        'and so does tied content re-pinned onto a line that kept still: the cited line moved')),
    ('dead-at-base', (_cite('dead-at-base', 99), _cite('dead-at-base', 12), [(12, 12, 'SHIFTED', 22)],
                      'a re-pin from a number dead at base keeps the plain test, not silence')),
    ('dead-bare', (_cite('dead-bare', 99, leaf='target.md'), _cite('dead-bare', 12, leaf='target.md'),
                   [(12, 12, 'SHIFTED', 22)],
                   'and a bare one is not dropped by has-line, which no file can pass at :99')),
    ('frozen', (_cite('frozen', 9), _cite('frozen', 9), [(9, 9, 'SHIFTED', 12)],
                'a frozen cite is still reported')),
    ('reworded', ('reworded: was `%s:9`' % PATHED, 'reworded: now `%s:9`' % PATHED, [(9, 9, 'SHIFTED', 12)],
                  'a rewritten line that kept its number is still reported')),
    ('new-cite', (None, _cite('new-cite', 9), [(9, 9, 'SHIFTED', 12)],
                  'a cite with no base line keeps the plain test')),
    ('repeated', (_cite('repeated', 8), _cite('repeated', 8), [(8, 8, 'SHIFTED', 11)],
                  'a repeated line maps to where it went, not to the first look-alike at :4')),
    ('block', (_cite('block', 13), _cite('block', 13), [(13, 13, 'SHIFTED', 23)],
               'a repeated line in a moved block maps with its block, past the added look-alike at :6')),
    ('taken-out', (_cite('taken-out', 16), _cite('taken-out', 16), [(16, 16, 'SHIFTED', 0)],
                   'a line the diff took out gets no address, though its text survives at :3')),
    ('untouched', (_cite('untouched', 1), _cite('untouched', 1), [],
                   'a cite above every change holds')),
])


def _lines(row):
    return [row] if isinstance(row, str) else list(row or ())


def _repin_trees(keys):
    base, tip, last = [], [], []
    for i, key in enumerate(keys):
        was, now = REPINS[key][:2]
        base += _lines(was) + ['gap %d' % i]
        (last if key == 'moved' else tip).extend(_lines(now))
        tip.append('gap %d' % i)
    short = {SHORT: _numbered('short', 8)}
    return (dict(short, **{TARGET: TARGET_BASE, EDGES: EDGES_BASE, GROWN: GROWN_BASE, REPINNED: base}),
            dict(short, **{TARGET: TARGET_TIP, EDGES: EDGES_TIP, GROWN: GROWN_TIP, REPINNED: tip + last}))


class DiffThatLies(Repo):
    """A diff that reports nothing changed: what a broken parser or a bad cache
    would look like. An address read off it has to fail the confirmation."""

    def hunks(self, base, tip, path):
        return []


class DiffThatFails(Repo):
    """A `git diff-tree` that exits non-zero: every re-pin would lose its number."""

    def raw(self, *a, stdin=None):
        if 'diff-tree' in a:
            return 128, b''
        return super().raw(*a, stdin=stdin)


def repin_scan(keys=None, repo_cls=Repo):
    """Run the REAL scan() over the re-pin fixture.

    Returns ({key: [(held, n, kind, address)]}, exit code), the code as main() would
    give it once liveness has passed."""
    with two_trees(*_repin_trees(keys or list(REPINS))) as (repo, base, tip):
        repo = repo_cls(cwd=repo.cwd, scrub_env=True)
        res = scan(repo, base, tip)
        lines = repo.blob(tip, REPINNED)
    got = collections.defaultdict(list)
    for f in res['pinned'] + [f for f in res['ambiguous'] if f.kind != 'HOLDS']:
        got[lines[f.lno - 1].split(':')[0]].append((f.held, f.n, f.kind, f.moved_to))
    rot = any(f.kind in ROT for f in res['pinned'])
    return {k: sorted(v) for k, v in got.items()}, (2 if scan_errors(res) else 1 if rot else 0)


ALL = list(PROBES)
B_PINNED = {'explicit-B', 'no-manuscript-B', 'abbreviated-B', 'repo-root-B', 'absolute-B',
            'same-line-B', 'link-target-B', 'link-text-B'}
A_PINNED = {'explicit-A', 'elided-A', 'bare-has-line-A'}
AMBIG = {'bare-ambiguous', 'beside-B-bare'}

Lost = collections.namedtuple('Lost', 'side path damage trees whole how rule false_verdict')


def _probe_trees(keys, moved):
    return lambda: (_files(keys), _files(keys, moved))


#: An object git cannot read, and what the run must do about it. `trees()` builds the
#: fixture, which exits `whole` with every object present; then `side:path` is
#: damaged. `how` is how git reports it; `rule` the MUTATE key that turns the report
#: into an abort; `false_verdict` what the run prints with that rule switched off.
#: The citer case comes twice because git grep's exit code is no signal: alone the
#: lost file makes it exit 1 ("no match"), beside any other match -- the usual case
#: in a real corpus -- exit 0. The re-pin case is the one reader #1079 added: a
#: changed citer's base blob, read to confirm a re-pin; lost, a correct re-pin
#: would read SHIFTED.
LOST = collections.OrderedDict([
    ('citer blob (the only match)', Lost('tip', CITERS, 'delete', _probe_trees(['explicit-B'], [B]), 1,
        'git grep says so only on stderr, and exits 1 as for no match',
        'grep-stderr-ok', 'exit 0, cites-found=0')),
    ('citer blob (beside a match)', Lost('tip', CITERS, 'delete',
        _probe_trees(['explicit-B', 'beside-B-bare'], [B]), 1,
        'git grep says so only on stderr, and exits 0 for the other match',
        'grep-stderr-ok', 'exit 0, cites-found=1')),
    ('changed-file blob (deleted)', Lost('base', B, 'delete', _probe_trees(['explicit-B'], [B]), 1,
        '`cat-file --batch` answers `missing`, as for a path the tree does not hold',
        'missing-is-absent', 'exit 0, cites-found=0')),
    ('changed-file blob (cut short)', Lost('base', LONG, 'truncate', _probe_trees(['long-file'], [LONG]), 1,
        '`cat-file --batch` prints the full-size header, then dies with none or part of the body sent (exit 128)',
        'short-read-ok', 'exit 0, cites-found=1')),
    ('re-pinning citer blob (deleted)', Lost('base', REPINNED, 'delete', lambda: _repin_trees(['correct']), 0,
        '`cat-file --batch` answers `missing` when its re-pin is checked against the base',
        'missing-is-absent', 'exit 1, cites-found=1')),
    ('subtree (deleted)', Lost('tip', 'manuscript', 'delete', _probe_trees(['explicit-B'], [B]), 1,
        '`git diff` exits 128 with nothing on stdout -- "no changed files"',
        'unchecked-git', 'exit 0, cites-found=0')),
])


def lost_object_verdict(name, damaged=True):
    """What scan() makes of LOST[name]'s fixture once its object is damaged: 'ABORT' when
    the abort names the damaged path or object id, or else the verdict reached. An
    abort for any other reason (stray stderr, say) proves nothing about the loss.
    `damaged=False` runs the same fixture whole: the control."""
    c = LOST[name]
    side, path = c.side, c.path
    res, why = None, ''
    damage = [(side, path, c.damage)] if damaged else []
    with two_trees(*c.trees(), damage=damage) as (repo, base, tip):
        oid = repo.sh('rev-parse', '%s:%s' % (base if side == 'base' else tip, path)).strip()
        try:
            res = scan(repo, base, tip)
            why = ' | '.join(scan_errors(res))                 # what main() would abort on
        except GateError as exc:
            why = str(exc)
    if why:
        # `<tree>:<path>` or the object id -- not the bare path, which for a subtree
        # (`manuscript`) is a substring of every file beneath it
        named = '%s:%s' % (base if side == 'base' else tip, path) in why or (oid and oid in why)
        return 'ABORT' if named else 'ABORT, but not naming it: ' + why[:150]
    return 'exit %d, cites-found=%d' % (1 if any(f.kind in ROT for f in res['pinned']) else 0,
                                        res['found'])



def _context_trees():
    """docs/t.md has row 10 rewritten in place, and docs/c.md re-pins its `:10` cite to
    `:12`: a WRONG re-pin, which the run must fail (UNCONFIRMED-RE-PIN)."""
    rows = ['row %d' % i for i in range(1, 21)]
    tip_rows = rows[:9] + ['row 10, rewritten in place'] + rows[10:]
    return ({'docs/t.md': rows, 'docs/c.md': ['see `docs/t.md:10`']},
            {'docs/t.md': tip_rows, 'docs/c.md': ['see `docs/t.md:12`']})


def diff_context_verdict(inject=True):
    """The wrong re-pin of _context_trees(), with GIT_DIFF_OPTS=--unified=3 forced into
    git's environment past the scrub: 'ABORT' when the context lines it adds to `-U0`
    void the run through a diff error on docs/t.md -- any other abort proves nothing
    about the belt -- else the verdict reached. `inject=False` is the control."""
    with two_trees(*_context_trees()) as (repo, base, tip):
        if inject:
            repo.env['GIT_DIFF_OPTS'] = '--unified=3'
        res = scan(repo, base, tip)
    if scan_errors(res):
        return 'ABORT' if 'docs/t.md' in res['diff_errors'] else 'ABORT, but not on docs/t.md: %s' % scan_errors(res)
    return 'exit %d' % (1 if any(f.kind in ROT for f in res['pinned']) else 0)

def _with(*benign):
    """HOSTILE with some keys set benign, to isolate one trigger whatever the global or system
    config holds."""
    config = dict(HOSTILE)
    config.update(benign)
    return tuple(config.items())


Odd = collections.namedtuple('Odd', 'keys moved config how rule unpinned submodule attributes trees moving',
                             defaults=(False, None, None, False))

#: a changed file in a directory named U+FFFD itself (valid UTF-8), and a citer in a directory
#: named by the byte 0xFF (not UTF-8: a str holding surrogateescape), which 'replace' reads as
#: the very same name
LOSSY_TARGET = 'docs/\ufffd/main.tex'
LOSSY_CITER = 'docs/\udcff/main.tex'


def _lossy_trees():
    """LOSSY_CITER's line 4 links to LOSSY_TARGET:5, which moves to :8: one line from the
    citing line, inside scan()'s self-cite window (|4 - 5| < 3)."""
    cites = ['citer line %d' % i for i in range(1, 12)]
    cites[3] = 'see [main.tex:5](../\ufffd/main.tex)'
    files = {LOSSY_TARGET: _numbered('vol1', 14), LOSSY_CITER: cites}
    tip = dict(files)
    tip[LOSSY_TARGET] = ['inserted %d' % i for i in (1, 2, 3)] + files[LOSSY_TARGET]
    return files, tip


def _nul_trees():
    """CITERS opens with a line longer than the 8000 bytes git sniffs for binary, then cites
    B on a line that holds a NUL: text to git, and its row carries the NUL."""
    files = {B: _numbered('vol1', 14),
             CITERS: ['padding, no cite here. ' * 360,              # 8280 bytes, no NUL
                      'a NUL \0 inside the text: `manuscript/vol_1_foundations/main.tex:5`']}
    tip = dict(files)
    tip[B] = ['inserted %d' % i for i in (1, 2, 3)] + files[B]
    return files, tip


VOL = 'docs/vol/main.tex'
#: a changed citer whose name ends in a carriage return, beside the file named without it
CR_CITER = 'docs/n.md\r'
#: changed citers named by the byte 0xFF (not UTF-8) and in NFD (an e and a combining acute)
FF_CITER = 'docs/\udcff/c.md'
NFD_CITER = 'docs/e\u0301/c.md'
#: a file that keeps still in a directory named by the byte 0xFF, beside LOSSY_TARGET's
FF_FILE = 'docs/\udcff/main.tex'
#: changed files whose own names hold the byte 0xFF, and an e and a combining acute (NFD)
FF_LEAF = 'docs/vol/m\udcffn.tex'
NFD_LEAF = 'docs/vol/cafe\u0301.tex'


def _cr_trees():
    """CR_CITER re-pins its cite of VOL WRONGLY, :9 -> :13 (three lines go in at the top, so
    :9's content is at :12). Beside it, docs/n.md cites A:10, and A never moves: asked for as
    `<rev>:docs/n.md<CR>`, git strips the CR and reads docs/n.md, whose 10 then 'confirms'
    the re-pin (:10's content is at :13)."""
    vol = _numbered('vol', 14)
    files = {VOL: vol, CR_CITER: ['see `docs/vol/main.tex:9`'],
             'docs/n.md': ['see `papers/letter/main.tex:10`'], A: _numbered('letter', 40)}
    tip = dict(files)
    tip[VOL] = ['inserted %d' % i for i in (1, 2, 3)] + vol
    tip[CR_CITER] = ['see `docs/vol/main.tex:13`']
    return files, tip


def _still_repin_trees(citer, target=VOL):
    """`citer` re-pins its cite of `target` WRONGLY onto a line that keeps still, :9 -> :2: three
    lines go in above :5, so :9's content is at :12 and :2 holds what it held. Read without
    the re-pin's base number, the cite holds."""
    vol = _numbered('vol', 14)
    files = {target: vol, citer: ['see `%s:9`' % target]}
    tip = {target: vol[:4] + ['inserted %d' % i for i in (1, 2, 3)] + vol[4:],
           citer: ['see `%s:2`' % target]}
    return files, tip


def _ff_link_trees():
    """docs/links.md links one cite into the directory named by the byte 0xFF, whose main.tex
    keeps still, and one into the directory named U+FFFD, whose main.tex moves: one SHIFTED."""
    files = {LOSSY_TARGET: _numbered('vol1', 14), FF_FILE: _numbered('vol1', 14),
             'docs/links.md': ['see [main.tex:5](\udcff/main.tex)', 'and [main.tex:5](\ufffd/main.tex)']}
    tip = dict(files)
    tip[LOSSY_TARGET] = ['inserted %d' % i for i in (1, 2, 3)] + files[LOSSY_TARGET]
    return files, tip


def _shift_trees(target, text=None):
    """docs/c.md holds `text` (by default a plain cite of `target`:5), and three lines go in at
    the top of `target`: one SHIFTED."""
    vol = _numbered('vol', 14)
    files = {target: vol, 'docs/c.md': [text or 'see `%s:5`' % target]}
    tip = dict(files)
    tip[target] = ['inserted %d' % i for i in (1, 2, 3)] + vol
    return files, tip


def _cut_link_trees():
    """docs/c/c.md links a cite of main.tex:5 to ../x/main.tex, which moves, past link text that
    holds 70 cut-off characters, 140 bytes: 71 characters as 'replace' read them, inside the 120
    a link may span. docs/y/main.tex, the same name, keeps still beside it."""
    vol = _numbered('vol', 14)
    files = {'docs/x/main.tex': vol, 'docs/y/main.tex': vol,
             'docs/c/c.md': ['see [main.tex:5 ' + '\udce2\udc80' * 70 + '](../x/main.tex)']}
    tip = dict(files)
    tip['docs/x/main.tex'] = ['inserted %d' % i for i in (1, 2, 3)] + vol
    return files, tip


def _moving_trees():
    """The moving-ref probe's fixture, built so that each read scan() makes of either rev runs: B
    moves under an explicit cite (the changed list, the tree listing, B's blob and diff, the
    citer grep); a bare cite only the Letter is long enough for (each same-named file's
    has-line test reads the tip, and docs/added/main.tex, which only the tip holds, is read
    from the tip alone); and docs/repin.md, which changed, re-pins its cite of B correctly (its
    own diff). One SHIFTED, the explicit cite."""
    keys = ['explicit-B', 'bare-has-line-A']
    files, tip = _files(keys), _files(keys, [B])
    files['docs/repin.md'] = ['see `%s:9`' % B]
    tip['docs/repin.md'] = ['see `%s:12`' % B]
    tip['docs/added/main.tex'] = _numbered('added', 5)
    return files, tip


def _path_rev_trees():
    """The path-rev probe's fixture: docs/c.md cites VOL:5, three lines go in at the top of VOL,
    and the tip also holds a directory `x` with one file of its own in it."""
    files, tip = _shift_trees(VOL)
    tip['x/note.md'] = ['a file of its own']
    return files, tip


def path_rev_verdict(named=True):
    """What scan() makes of the tip named `<tip>:x` -- 'ABORT' when the name is refused, else the
    exit code and the SHIFTED count -- or, named=False, of the tip by its ID. git reads `<tip>:x`
    as the directory `x`, a tree: every base file gone, one new, and a citer grep of that tree,
    which holds no cite -- a clean."""
    base_files, tip_files = _path_rev_trees()
    with two_trees(base_files, tip_files) as (repo, base, tip):
        try:
            res = scan(repo, base, tip + ':x' if named else tip)
        except GateError:
            return 'ABORT'
    pinned = [f for f in res['pinned'] if f.kind in ROT]
    return 'exit %d, SHIFTED=%d' % (1 if pinned else 0, len(pinned))


#: The reflog probe's ref, and the tip it is named by: an unclosed reflog date, which git refuses
#: as typed. Its date is a whole day between the ref's two entries, so no clock or time zone moves it.
REFLOG = 'refs/fixture/log'
REFLOG_TYPO = REFLOG + '@{2000-01-05'
#: A reflog date a month before the ref's log: git reads it only with a warning ("log for ... only
#: goes back to"), as the log's oldest entry -- here the base.
REFLOG_EARLY = REFLOG + '@{1999-12-01}'


def reflog_rev_verdict(name=REFLOG_TYPO):
    """What scan() makes of the tip named `name` -- 'ABORT' when the name is refused, else the exit
    code and the SHIFTED count -- where REFLOG's reflog holds the base from 2000-01-01 and the tip
    from 2000-01-10 (docs/c.md cites VOL:5, and three lines go in at the top of VOL). git refuses
    REFLOG_TYPO as typed; asked for as `<name>^{}`, it reads `2000-01-05^{` as the date and names
    the base: no changed files, a clean. It reads REFLOG_EARLY only with a warning, as the log's
    oldest entry, the base: a clean too. `<ref>@{2000-01-11}` names the tip."""
    base_files, tip_files = _shift_trees(VOL)
    with two_trees(base_files, tip_files) as (repo, base, tip):
        for to, when in ((base, '2000-01-01T00:00:00Z'), (tip, '2000-01-10T00:00:00Z')):
            repo.env.update(FIXTURE_IDENTITY, GIT_COMMITTER_DATE=when)
            if repo.raw('-c', 'core.logAllRefUpdates=always', '-c', 'core.hooksPath=/dev/null',
                        'update-ref', REFLOG, to)[0] != 0:
                raise FixtureError('`git update-ref` failed in %s: %s' % (repo.cwd, repo.err or 'no output'))
        try:
            res = scan(repo, base, name)
        except GateError:
            return 'ABORT'
    pinned = [f for f in res['pinned'] if f.kind in ROT]
    return 'exit %d, SHIFTED=%d' % (1 if pinned else 0, len(pinned))


def _git_bool(value):
    """`value` as git_config_bool() reads it: True or False, or None where git refuses it (and
    then exits on its own). A text boolean in any case, or an integer as git_parse_int() reads
    it: strtoimax(), base 0, after C whitespace and a sign, at least one digit, then a k, m or g
    factor and nothing else, within an int. Where gits differ, this takes the reading of the git
    that reads the value, since the other exits: git 2.39 refuses INT_MIN (-2147483648, -2g,
    -0x80000000), which git 2.53 reads as true; and a git built against glibc 2.38 or later, whose
    strtoimax() reads C23's `0b` prefix, can read `0b1` as true, where macOS's gits refuse it."""
    t = value.lower()
    if t in ('true', 'yes', 'on'):
        return True
    if t in ('false', 'no', 'off', ''):
        return False
    m = re.fullmatch(r'[ \t\n\v\f\r]*([-+]?)(0[xX][0-9a-fA-F]+|0[bB][01]+|0[0-7]*|[1-9][0-9]*)([kKmMgG]?)',
                     value)
    if not m:
        return None
    sign, digits, unit = m.groups()
    if digits[:2] in ('0x', '0X'):
        n = int(digits[2:], 16)
    elif digits[:2] in ('0b', '0B'):
        n = int(digits[2:], 2)
    else:
        n = int(digits, 8 if digits[0] == '0' else 10)
    n <<= {'': 0, 'k': 10, 'm': 20, 'g': 30}[unit.lower()]
    return None if n > (2 ** 31 if sign == '-' else 2 ** 31 - 1) else n != 0


def _pinned(a):
    """(pin, k) for a git call's arguments `a`: what its own `-c` options set
    core.precomposeUnicode to, read as git reads them -- the key in any case, the value as
    git_config_bool() reads it (_git_bool(); a value git refuses counts as not on, and git then
    exits on its own), the last one winning -- or None; and the index of the command, before
    which every argument is git's own option (after it, `grep -c` counts). `--config-env` is not
    read: no call of the gate's passes it."""
    pin, k = None, 0
    while k < len(a) and isinstance(a[k], str) and a[k].startswith('-'):
        if a[k] in ('-c', '-C') and k + 1 < len(a):
            key, eq, value = a[k + 1].partition('=') if a[k] == '-c' else ('', '', '')
            if key.lower() == 'core.precomposeunicode':
                pin = not eq or _git_bool(value) is True
            k += 2
        else:
            k += 1
    return pin, k


def _composed(arg):
    """`arg` as a model of how git on macOS recomposes an argument (iconv, from UTF-8-MAC): NFC,
    except that a character NFC would change on its own is kept, as git keeps U+212B, U+2126,
    U+212A, U+F900 and U+0958. Apple's conversion is not NFC: git does not recompose a letter
    followed by two marks as NFC does (a, U+0327, U+0301 does not become NFC's U+00E1 U+0327),
    and this model does. It is checked against git 2.39.5 and 2.53.0 only on what the probes and
    tests hand it -- those five characters, a letter with one combining mark, Hangul jamo -- in
    the test file's emulation table."""
    parts, run = [], ''
    for c in arg:
        if unicodedata.normalize('NFC', c) == c:
            run += c
        else:
            parts += [unicodedata.normalize('NFC', run), c]
            run = ''
    return ''.join(parts) + unicodedata.normalize('NFC', run)


class Recomposing(Repo):
    """A fixture repo whose git calls see their arguments as git on macOS sees them with
    core.precomposeUnicode set where every command reads it before its arguments (~/.gitconfig):
    each command's arguments recomposed by _composed()'s model of git, unless the call's own `-c`
    options turn the key off (_pinned()). Set in the repo's own config -- HOSTILE's place, and
    `git init`'s on macOS -- the key reaches rev-parse only after its arguments, so there git
    recomposes less than this, never more: an OFF pin dropped from the citer grep or `git
    diff-tree`, the two calls a probe hands a name in NFD, is caught. No probe types a rev in
    NFD: resolve()'s two readings carry their own `-c` and are pinned by the test file (its
    twin-ref, argv and read-once tests), not here -- this model recomposes rev-parse with or
    without an ON pin, so it cannot see one dropped. git compiles the recomposition only for
    macOS, so a probe of a name in NFD is armed only through this where git never recomposes
    (Linux, CI): drop either pin and its probe fails there too. An argument that is not UTF-8 is left
    as it is, as git leaves it, and stdin is never recomposed."""

    @classmethod
    def over(cls, repo):
        recomposing = cls(cwd=repo.cwd, scrub_env=True)
        recomposing.env = dict(repo.env)
        return recomposing

    def raw(self, *a, stdin=None):
        pin, k = _pinned(a)
        if pin is not False:
            a = a[:k] + tuple(_composed(x) if isinstance(x, str) and not re.search('[\udc80-\udcff]', x)
                              else x for x in a[k:])
        return super().raw(*a, stdin=stdin)


class RefThatMoves(Recomposing):
    """A fixture repo whose base and tip are named by refs, and whose tip ref moves back to the
    base -- a fetch or a push, mid-run -- just before the scan's first git call that is not
    `rev-parse`. Any call that names either ref, in its arguments or on its stdin, other than
    resolve()'s own read of each before the move (one `rev-parse ... <ref>` apiece, the ref as
    typed -- or `<ref>^{}`, under MUTATE rev-suffix: the refs are ASCII; the peel that follows
    names the ID), sets `read_by_name`: it read a rev that need not be the one scanned, whether
    or not its answer changed. A second read of a ref before the move, in either form, and a name
    resolved again after it, are such reads too."""
    BASE, TIP = 'refs/fixture/base', 'refs/fixture/tip'
    to = None
    read_by_name = False

    @classmethod
    def over(cls, repo, base, tip):
        mover = cls(cwd=repo.cwd, scrub_env=True)
        mover.env = dict(repo.env)
        mover.move(cls.BASE, base)
        mover.move(cls.TIP, tip)
        mover.to, mover.resolved = base, set()
        return mover, cls.BASE, cls.TIP

    def move(self, ref, to):
        if super().raw('-c', 'core.hooksPath=/dev/null', 'update-ref', ref, to)[0] != 0:
            raise FixtureError('`git update-ref` failed in %s: %s' % (self.cwd, self.err or 'no output'))

    def raw(self, *a, stdin=None):
        if self.to and 'rev-parse' not in a:
            to, self.to = self.to, None
            self.move(self.TIP, to)
        refs = (self.BASE, self.TIP)
        last = a[-1] if a and isinstance(a[-1], str) else ''
        ref = last[:-len('^{}')] if last.endswith('^{}') else last
        own = self.to is not None and 'rev-parse' in a and ref in refs and ref not in self.resolved
        if own:
            self.resolved.add(ref)
        elif any(any(isinstance(x, str) and r in x for x in a) or r.encode() in (stdin or b'') for r in refs):
            self.read_by_name = True
        return super().raw(*a, stdin=stdin)


#: A citer row that git grep shapes, or hides, from config, attributes or the path itself --
#: or that a looser parse would misread -- a citer, file or line that a path or text git frames,
#: decodes or recomposes would read as another, and a tip each git call would read anew. Each
#: fixture plants `keys` and moves `moved` (or is `trees()`, base and tip files, where a probe
#: needs files of its own; `moving`: the base and tip are refs and the tip's moves,
#: RefThatMoves, and a git call that reads either by name is part of the verdict); the run must
#: read every text citer row back as the fixture wrote it and exit 1 (GREP_WANT). `how` is
#: what goes wrong without the rule; `rule` the MUTATE key that switches it off; `unpinned`
#: the verdict with that one rule off and every other kept -- how a call without it reads
#: this trigger alone. A verdict includes what the reader read back: the column case changes
#: its verdict by misreading the text, though its exit code and report stay the same. (The
#: pre-fix tool, `git grep -nIF <leaf> <tip> --`, already had -n, -I and -F but none of the
#: other rules, and on most of these fixtures it crashed on HOSTILE's colour codes before it
#: reached their own trigger.) Each runs through Recomposing, git as macOS runs it, so the
#: probes of a name in NFD are armed on every platform.
GREP = collections.OrderedDict([
    ('colour config', Odd(['explicit-B'], [B], _with(('grep.column', 'false')),
        '`color.ui` / `color.grep = always` wraps the path, the line number and the leaf in ANSI codes',
        'grep-config-unpinned', 'ABORT: unparseable row')),
    ('column config', Odd(['explicit-B'], [B], _with(('color.ui', 'never'), ('color.grep', 'never')),
        '`grep.column = true` adds a field, read as the start of the text',
        'grep-config-unpinned', 'exit 1, SHIFTED=1, AMBIGUOUS=0, text misread')),
    ('citer path holding a colon', Odd(['colon-citer-B'], [B], HOSTILE,
        'the path is split at its colon', 'grep-no-z', 'ABORT: unparseable row')),
    ('citer path not ASCII', Odd(['accent-link-B'], [B], HOSTILE,
        'the path comes back C-quoted, and the link resolved against it pins nothing',
        'grep-no-z', 'exit 0, SHIFTED=0, AMBIGUOUS=1, path misread')),
    ('changed file named -x', Odd(['dash-leaf'], [DASH], HOSTILE,
        'git reads the leaf as an option', 'grep-no-e', 'ABORT: exit 129')),
    ('checked-out submodule', Odd(['explicit-B'], [B], HOSTILE,
        "`submodule.recurse = true` reads the submodule's own files as citers here",
        'grep-recurses', 'exit 1, SHIFTED=2, AMBIGUOUS=0, path misread', True)),
    ('citer declared binary', Odd(['explicit-B'], [B], HOSTILE,
        'grepping a COMMIT, git looks gitattributes up, and -I skips the citer they declare binary',
        'grep-commit', 'exit 0, SHIFTED=0, AMBIGUOUS=0, citer not read', False, CITERS + ' binary')),
    ('diff.default.binary config', Odd(['explicit-B'], [B], _with(('diff.default.binary', 'true')),
        '`diff.default.binary = true` makes every file binary, and -I skips them all',
        'grep-binary-config', 'exit 0, SHIFTED=0, AMBIGUOUS=0, citer not read')),
    ('binary file naming the leaf', Odd(['explicit-B', 'binary-B'], [B], HOSTILE,
        'without -I, git prints `Binary file <rev>:<path> matches`, a row no strict parse reads',
        'grep-binary', 'ABORT: unparseable row')),
    ('changed file named like a pattern', Odd(['bracket-leaf'], [BRACKET], HOSTILE,
        'without -F the leaf is a pattern, whose `[1]` matches a `1` and not its own name',
        'grep-no-F', 'exit 0, SHIFTED=0, AMBIGUOUS=0, citer not read')),
    ('line-number config', Odd(['explicit-B'], [B], HOSTILE,
        "`grep.lineNumber = false`, git's own default, prints a row with no line number",
        'grep-no-n', 'ABORT: unparseable row')),
    ('citer path not UTF-8', Odd([], [LOSSY_TARGET], HOSTILE,
        "decoded with 'replace', the path reads as the changed file's (its directory named U+FFFD), "
        'and the self-cite skip drops the cite', 'grep-path-lossy',
        'exit 0, SHIFTED=0, AMBIGUOUS=0, path misread', trees=_lossy_trees)),
    ('citer line holding a NUL', Odd([], [B], HOSTILE,
        'a parse that stops the text at a NUL finds no newline after it', 'grep-text-no-nul',
        'ABORT: unparseable row', trees=_nul_trees)),
    ('changed citer named with a CR', Odd([], [VOL], HOSTILE,
        'asked for as `<rev>:<path>`, git strips the carriage return and reads the file beside it, '
        "whose number 'confirms' the wrong re-pin", 'load-by-name',
        'exit 0, SHIFTED=0, AMBIGUOUS=0', trees=_cr_trees)),
    ('changed citer not UTF-8', Odd([], [VOL], HOSTILE,
        "decoded with 'replace', the changed path is not the citer path git grep returns, so the "
        're-pin is never read and the wrong one holds', 'paths-lossy',
        'exit 0, SHIFTED=0, AMBIGUOUS=0', trees=lambda: _still_repin_trees(FF_CITER))),
    ('citer link not UTF-8', Odd([], [LOSSY_TARGET], HOSTILE,
        "decoded with 'replace', a link into the directory named by the byte 0xFF lands in the one "
        'named U+FFFD', 'grep-text-lossy',
        'exit 1, SHIFTED=2, AMBIGUOUS=0, text misread', trees=_ff_link_trees)),
    ('changed citer named in NFD', Odd([], [VOL], HOSTILE,
        'git on macOS recomposes the path argument of `git diff-tree` to NFC, the diff comes back '
        'empty, and the re-pin loses its number', 'diff-precomposed',
        'exit 0, SHIFTED=0, AMBIGUOUS=0', trees=lambda: _still_repin_trees(NFD_CITER))),
    ('changed file named not UTF-8', Odd([], [FF_LEAF], HOSTILE,
        "a blob decoded with 'replace' does not hold the leaf of a file whose name is not UTF-8, so "
        "the re-pin's base number is never found and the wrong one holds", 'blob-lossy',
        'exit 0, SHIFTED=0, AMBIGUOUS=0', trees=lambda: _still_repin_trees('docs/c.md', FF_LEAF))),
    ('cite gap holding a cut-off character', Odd([], [VOL], HOSTILE,
        'counted byte by byte, two cut-off characters between the path and its `:NN` exceed the '
        'three a cite allows, and the cite is never collected', 'gap-per-byte',
        'exit 0, SHIFTED=0, AMBIGUOUS=0',
        trees=lambda: _shift_trees(VOL, 'see docs/vol/main.tex\udce2\udc80\udce2\udc80:5'))),
    ('link text holding cut-off characters', Odd([], ['docs/x/main.tex'], HOSTILE,
        'counted byte by byte, the link text runs past the 120 characters a link may span, and the '
        'cite falls to its shared bare name', 'link-per-byte',
        'exit 0, SHIFTED=0, AMBIGUOUS=1', trees=_cut_link_trees)),
    ('changed file named in NFD', Odd([], [NFD_LEAF], HOSTILE,
        'git on macOS recomposes the leaf the citer grep looks for to NFC, which no cite of the file '
        'holds', 'grep-precomposed',
        'exit 0, SHIFTED=0, AMBIGUOUS=0, citer not read', trees=lambda: _shift_trees(NFD_LEAF))),
    ('tip named by a ref that moves', Odd(['explicit-B', 'bare-has-line-A'], [B], HOSTILE,
        'every git call reads the revs anew by name, so a ref that moves mid-run hands the scan '
        'another commit -- here the tip moves back to the base, and the changed list comes back '
        'empty (on macOS, so can a name typed in NFD)', 'revs-as-typed',
        'exit 0, SHIFTED=0, AMBIGUOUS=0, text misread, a rev read by name', trees=_moving_trees,
        moving=True)),
])
GREP_WANT = 'exit 1, SHIFTED=1, AMBIGUOUS=0'


def grep_case_verdict(name):
    """What scan() makes of GREP[name]'s fixture: 'ABORT: <cause>' when a citer grep failed,
    else the exit code and counts -- plus `<field> misread` when a row citer_lines() read
    back is not the line the fixture wrote, or `citer not read` when it read none, and `a rev
    read by name` when a git call of the scan read the base or a moving tip by its name. A file
    with a NUL in its first 8000 bytes is binary: no row of it is wanted. An unparseable row
    is ABORT, never a skip."""
    c = GREP[name]
    misread = None
    base_files, written = c.trees() if c.trees else (_files(c.keys), _files(c.keys, c.moved))
    with two_trees(base_files, written, config=c.config, submodule=c.submodule,
                   attributes=c.attributes) as (repo, base, tip):
        if c.moving:
            repo, base, tip = RefThatMoves.over(repo, base, tip)
        else:
            repo = Recomposing.over(repo)
        res = scan(repo, base, tip)
        by_name = getattr(repo, 'read_by_name', False)
        for leaf in sorted({p.rsplit('/', 1)[-1] for p in c.moved}):
            read = citer_lines(repo, leaf, grep_rev(repo, res['tip']))[0]
            want = [(p, i, l) for p, ls in written.items() if '\0' not in '\n'.join(ls)[:8000]
                    for i, l in enumerate(ls, 1) if leaf in l]
            if want and not read:
                misread = misread or 'citer not read'
                continue
            for field, n in (('path', 1), ('line', 2), ('text', 3)):
                if sorted(r[:n] for r in read) != sorted(w[:n] for w in want):
                    misread = misread or field + ' misread'
                    break
    if res['grep_errors']:
        e = res['grep_errors'][0][1]
        return 'ABORT: ' + ('unparseable row' if e.startswith('unparseable') else e.split(':', 1)[0])
    pinned = [f for f in res['pinned'] if f.kind in ROT]
    amb = [f for f in res['ambiguous'] if f.kind in ROT]
    return 'exit %d, SHIFTED=%d, AMBIGUOUS=%d%s%s' % (1 if pinned else 0, len(pinned), len(amb),
                                                      ', ' + misread if misread else '',
                                                      ', a rev read by name' if by_name else '')


#: The shapes an ill-formed sequence takes, each counted in the characters 'replace' makes of it
#: (one U+FFFD per maximal subpart: one or two). Every byte 80-ff alone and before 80 -- a lone
#: continuation byte, a byte no character starts with, a lead cut off -- every byte c0-ff before
#: each byte at an edge of a continuation range (CUT_EDGES: 80, 8f, 90, 9f, a0, bf, c0), and each
#: lead of a four-byte character (f0-f4) before its lowest second byte and then 80, bf or c0. A
#: shape UTF-8 reads as a character (c2 80, say) holds no byte BAD_UNIT reads, and is left out.
CUT_EDGES = (0x80, 0x8f, 0x90, 0x9f, 0xa0, 0xbf, 0xc0)
CUT_OFF = tuple(dict.fromkeys(
    s for s in ([bytes([b]) for b in range(0x80, 0x100)] + [bytes([b, 0x80]) for b in range(0x80, 0x100)]
                + [bytes([b, e]) for b in range(0xc0, 0x100) for e in CUT_EDGES]
                + [bytes([b, s2, e]) for b, s2 in ((0xf0, 0x90), (0xf1, 0x80), (0xf2, 0x80), (0xf3, 0x80),
                                                    (0xf4, 0x80)) for e in (0x80, 0xbf, 0xc0)])
    if all('\udc80' <= c <= '\udcff' for c in s.decode('utf-8', 'surrogateescape'))))


def bad_unit_verdict():
    """'as replace' when this Python's `re` reads each shape in CUT_OFF as the characters
    'replace' made of it -- one, or two -- at the bounds of a cite's gap (three characters fit,
    four do not) and of a link's text (120 fit, 121 do not), else the first shape and bound it
    misreads. BAD_UNIT is an atomic group, new in Python 3.11. The matching fixes CPython made
    after 3.11.0 (gh-100061, gh-106052, in 3.11.5) were to possessive quantifiers, which BAD_UNIT
    does not use, and no CPython is known to misread it; but a `re` that did would collect or drop
    cites beside such bytes without a word, so every run asks.
    First it asks whether the group reads e2 80 as one character, and whether it holds at the top
    level; then, inside each pattern's own repetition -- BAD_UNIT beside GAP_ALT up to three times,
    beside LINK_ALT up to 120 -- whether it reads one e2 80 as one character there (the group's
    own match must be the pair), whether it holds there, and only then whether it reads e2 80 as
    one character at every turn of the repetition, on a run of `bound` of them: a `re` that
    backtracked into the group would split e2 80 to match a second 80, and on that run, or the
    121-character link below, re-split every run of such bytes every way and never finish. Asked
    first, as 568cd4e90 asked it, the long run hung on a `re` that in such a repetition both
    backtracks into the group and tries its alternatives last-first; asked after the two short
    probes it meets only a group they found atomic on the repetition's first turn, and returns at
    once for every `re` that treats the group alike on every turn. It cannot ask every context the
    patterns put the group in: a `re` that backtracked into it only inside LINK_TAIL's own pattern,
    before its `]` -- where atomicity changes no answer, only the time -- would pass these and hang
    on the long link, and so would one that kept the group atomic on a repetition's first turn and
    backtracked into it, alternatives last-first, on a later one (568cd4e90's order hung on that one
    too). The shapes ask what CPython compiles BAD_UNIT's classes to,
    range tests and literals: a fault in a range test shows at its ends, and CUT_OFF asks both sides
    of every end; every lead and every lone byte is asked one by one, so only a byte dropped from
    inside a continuation range (a second or a third byte's) is not asked about."""
    if not re.fullmatch(BAD_UNIT, '\udce2\udc80'):
        return 'BAD_UNIT does not read e2 80 as one character here'
    if re.fullmatch(BAD_UNIT + r'\udc80', '\udce2\udc80'):
        return 'BAD_UNIT is not atomic here: e2 80 was split to match a second 80'
    for alt, bound in ((GAP_ALT, 3), (LINK_ALT, 120)):
        rep = r'(?:%s|%s){0,%d}' % (BAD_UNIT, alt, bound)
        one = re.fullmatch(r'(?:(%s)|%s){0,%d}' % (BAD_UNIT, alt, bound), '\udce2\udc80')
        if not one or one.group(1) != '\udce2\udc80':
            return 'BAD_UNIT does not read e2 80 as one character in a repetition of up to %d here' % bound
        if re.fullmatch(rep + r'\udc80', '\udce2\udc80'):
            return ('BAD_UNIT is not atomic in a repetition of up to %d here: e2 80 was split to match '
                    'a second 80' % bound)
        if not re.fullmatch(rep, '\udce2\udc80' * bound):            # linear now: the group holds here
            return 'BAD_UNIT does not read e2 80 as one character in a repetition of up to %d here' % bound
    for raw in CUT_OFF:
        u, units = raw.decode('utf-8', 'surrogateescape'), len(raw.decode('utf-8', 'replace'))
        for n, fits in ((3 // units, True), (3 // units + 1, False)):
            if bool(re.search(PAT_TMPL % re.escape('main.tex'), 'see docs/main.tex' + u * n + ':5')) != fits:
                return 'a cite gap of %d x %s %s' % (n, raw.hex(), 'dropped' if fits else 'collected')
        for n, fits in ((120 // units, True), (120 // units + 1, False)):
            linked = LINK_TAIL.match('[main.tex:5' + u * n + '](x/main.tex)', len('[main.tex:5')) is not None
            if linked != fits:
                return 'a link text of %d x %s %s' % (n, raw.hex(), 'not read' if fits else 'read')
    return 'as replace'


def unfit_re():
    """Why the patterns cannot be trusted here (bad_unit_verdict()), or ''. The check cannot tell
    a `re` that misreads BAD_UNIT from a BAD_UNIT, PAT_TMPL or LINK_TAIL edited to misread: both
    read the shapes wrong. So it blames neither: the real run's liveness, --selftest and
    --mutation-receipt each exit 2 on it, as on a fixture that cannot be built, saying that no
    verdict was reached and naming both."""
    v = bad_unit_verdict()
    return '' if v == 'as replace' else (
        "this Python's re, or this build's own patterns, do not read ill-formed bytes as 'replace' "
        "did (%s) -- no verdict: a fault in re, or a defect in BAD_UNIT, PAT_TMPL or LINK_TAIL" % v)


def run_gate(out=print):
    ok = True

    def say(good, label, detail):
        nonlocal ok
        ok = ok and good
        out(f"  [{'PASS' if good else 'FAIL'}] {label}: {detail}")

    def rot(d):
        return {k for k, v in d.items() if v in ROT}

    # --- B (the short volume main) moves; A, its long same-named sibling, does not
    pinned, amb, rc, _ = fixture_scan(ALL, moved=[B])
    say('explicit-B' in rot(pinned), 'can-it-fire: an explicit-path cite to B is SHIFTED when B moves',
        f"{pinned.get('explicit-B', 'NOT FLAGGED -- THE CHECKER IS DEAD')}, exit {rc}")
    say('explicit-A' not in pinned and 'explicit-A' not in amb,
        'negative control: an explicit-path cite to same-named file A does NOT fire when B moves',
        'not tested against B' if 'explicit-A' not in pinned else 'FLAGGED -- the path text was ignored')
    diff = sorted(rot(pinned) ^ B_PINNED)
    say(not diff, 'every spelling that pins B fires (suffix, no-manuscript, abbreviation, repo root, '
        'absolute through the umbrella dir, same-line, both link forms)', f'{len(rot(pinned) & B_PINNED)}/{len(B_PINNED)}'
        + (f' -- MISMATCH on {diff}' if diff else ''))
    say(rot(amb) == AMBIG, 'a bare basename shared by 3 files is AMBIGUOUS-BASENAME, never SHIFTED -- '
        'even from beside B', f'{sorted(rot(amb))} advisory, {sorted(AMBIG & rot(pinned))} gating')
    quiet = {'elided-A', 'sibling-repo', 'bare-has-line-A', 'suffix-collision', 'unique'}
    say(not quiet & (set(pinned) | set(amb)), 'cites that cannot mean B are not reported at all '
        '(elided path to A, sibling repo, line only A has, `domain.tex`, another basename)',
        f'{sorted(quiet & (set(pinned) | set(amb))) or "none reported"}')

    # --- the mirror image: A moves, B does not
    pinned, amb, rc, _ = fixture_scan(ALL, moved=[A])
    say(rot(pinned) == A_PINNED, 'mirror: when A moves, exactly the cites that pin A fire '
        '(explicit, elided, and the bare cite only A has the line for)',
        f'{sorted(rot(pinned))}, exit {rc}')
    say('explicit-B' not in pinned, 'mirror negative control: the explicit-path cite to B stays silent',
        'not tested against A' if 'explicit-B' not in pinned else 'FLAGGED')

    # --- the reported defect in miniature: explicit-to-A + bare cites, B moves
    pinned, amb, rc, res = fixture_scan(['explicit-A', 'bare-ambiguous'], moved=[B])
    say(rc == 0 and not pinned and rot(amb) == {'bare-ambiguous'} and res['found'] == 2,
        'replay of the measured false positive: 2 cites found, SHIFTED=0, run passes, 1 advisory',
        f"found={res['found']} SHIFTED={len(rot(pinned))} advisory={sorted(rot(amb))} exit {rc}")

    # --- an honest zero: the only changed file is one nobody cites
    pinned, amb, rc, res = fixture_scan([], moved=[UNIQUE])
    say(res['found'] == 0 and not res['grep_errors'] and rc == 0,
        'a changed file that NO line cites is an honest zero, not evidence of a broken finder',
        f"found={res['found']} grep-errors={len(res['grep_errors'])} exit {rc}")

    # --- pre-existing behaviour: a unique basename still fires on the name alone
    pinned, amb, rc, _ = fixture_scan(ALL, moved=[UNIQUE])
    say(rot(pinned) == {'unique'} and not amb, 'a bare cite of a UNIQUE basename still fires on the name alone',
        f'{sorted(rot(pinned))}, exit {rc}')

    # --- which number, which line: one branch, every way a citer can respond
    got, _ = repin_scan()
    for key, (_, _, want, label) in REPINS.items():
        say(got.get(key, []) == want, label, f"{key}: {got.get(key, 'not reported')}")
    got, rc = repin_scan(['correct', 'prose', 'moved', 'two', 'blank-right', 'tie-near', 'tie-far', 'untouched'])
    say(rc == 0, 'a branch whose citers carry only correct re-pins passes the run', f'exit {rc}')
    for key in ('wrong', 'gone', 'past-tip-end', 'bare-narrowed'):
        got, rc = repin_scan([key])
        say(rc == 1, f'the {key} row alone fails the run: {got.get(key, "not reported")} gates', f'exit {rc}')
    got, rc = repin_scan(['correct'], repo_cls=DiffThatFails)
    say(rc == 2, 'a `git diff-tree` error voids the run rather than costing every re-pin its number',
        f'exit {rc}')
    got, _ = repin_scan(['frozen'], repo_cls=DiffThatLies)
    say(got.get('frozen') == [(9, 9, 'SHIFTED', 0)], 'a hunk address is confirmed equal: a diff that '
        'lies yields no address, and the verdict stands', f"{got.get('frozen', 'not reported')}")

    # --- an object that cannot be read aborts the run; it is never a file that is not there
    for name, c in LOST.items():
        v = lost_object_verdict(name)
        say(v == 'ABORT', f'a damaged {name} aborts the run ({c.how})', v)
    v = diff_context_verdict()
    say(v == 'ABORT', 'a `-U0` diff that comes back with context lines (GIT_DIFF_OPTS) voids the run '
        'instead of passing a wrong re-pin', v)

    # --- a rev git reads as a path must read as a commit: a directory would be scanned as the repo
    v = path_rev_verdict()
    say(v == 'ABORT', 'a tip named as a path in a tree (`<tip>:x`, the tip holding a directory `x`) is '
        'refused, not scanned as git reads it: that directory, a clean', v)

    # --- a rev name is read as typed: git would take a `^{}` asked with it into an open reflog date
    v = reflog_rev_verdict(REFLOG_TYPO)
    say(v == 'ABORT', 'a tip named by an unclosed reflog date (`%s`, which git refuses as typed) is '
        'refused, not read with a `^{}` taken into the date: the base, a clean' % REFLOG_TYPO, v)

    # --- a rev git reads only with a warning is refused: git guesses, and the guess is scanned
    v = reflog_rev_verdict(REFLOG_EARLY)
    say(v == 'ABORT', 'a tip named by a reflog date before the log (`%s`, which git reads only with a '
        'warning, as the log\'s oldest entry) is refused, not read as git guesses: the base, a clean'
        % REFLOG_EARLY, v)

    # --- this Python and the patterns read ill-formed bytes as 'replace' did (BAD_UNIT is atomic)
    v = bad_unit_verdict()
    say(v == 'as replace', "this Python's re and the gate's patterns read ill-formed bytes as 'replace' "
        "did, each of CUT_OFF's %d shapes as one character or two: three fit a cite's gap and 120 a "
        "link's text, four and 121 do not" % len(CUT_OFF), v)

    # --- every citer row is read whole, whatever git config or the path itself would make of it
    for name, c in GREP.items():
        v = grep_case_verdict(name)
        say(v == GREP_WANT, f'a {name}: every citer row read whole, the cite fires (without its rule: {c.how})', v)
    return ok


@guarded
def mutation_receipt():
    print('[inbound-cites] MUTATION RECEIPT -- each rule, switched off, must change the verdict')
    why = unfit_re()
    if why:
        print('[inbound-cites] ABORT: ' + why)
        return 2
    results = []
    alive = run_gate(out=lambda line: None)                # M5 and M33 want a gate dead that was not

    def probe(mut, keys, moved):
        MUTATE.add(mut)
        try:
            pinned, amb, rc, _ = fixture_scan(keys, moved)
        finally:
            MUTATE.discard(mut)
        return {k for k, v in pinned.items() if v in ROT}, {k for k, v in amb.items() if v in ROT}

    pinned, _ = probe('basename-only', ALL, [B])
    results.append(('M1 revert to the pre-fix rule (every same-named changed file is an addressee): '
                    'the negative control must FIRE', 'explicit-A' in pinned))
    pinned, amb = probe('no-uniqueness', ALL, [B])
    results.append(('M2 drop the uniqueness rule: the ambiguous bare cites must become gating SHIFTED',
                    AMBIG <= pinned and not amb))
    pinned, amb = probe('no-has-line', ALL, [A])
    results.append(('M3 drop the has-line test: the bare cite only A is long enough to hold must fall '
                    'from pinned to ambiguous', 'bare-has-line-A' in amb and 'bare-has-line-A' not in pinned))
    pinned, amb = probe('address-nothing', ALL, [B])
    results.append(('M4 blind the resolver: can-it-fire must go silent', not pinned and not amb))
    MUTATE.add('address-nothing')
    try:
        dead = not run_gate(out=lambda line: None)
    finally:
        MUTATE.discard('address-nothing')
    results.append(('M5 ...and the gate must report itself dead rather than pass (it passes unmutated)',
                    dead and alive))

    def repin(mut, key, keys=None, repo_cls=Repo):
        MUTATE.update(mut.split('+'))
        try:
            return repin_scan(keys, repo_cls)[0].get(key, [])
        finally:
            MUTATE.difference_update(mut.split('+'))

    def repin_exit(mut, keys):
        MUTATE.add(mut)
        try:
            return repin_scan(keys)[1]
        finally:
            MUTATE.discard(mut)

    def kinds(rows):
        return {row[2] for row in rows}

    def addresses(rows):
        return {row[3] for row in rows}

    results.append(('M6 drop the re-pin rule: the correct re-pin must read SHIFTED again -- the reported defect',
                    kinds(repin('no-repin', 'correct')) == {'SHIFTED'}))
    results.append(('M7 accept any re-pin without comparing the lines: the wrong re-pin must pass',
                    kinds(repin('repin-no-compare', 'wrong')) == {'RE-PINNED'}))
    results.append(('M8 give every cite on a line the first number: the second of two re-pins must fail',
                    {'SHIFTED'} <= kinds(repin('first-cite-only', 'two'))))
    results.append(('M9 drop numberless pairing: the re-pin on a citer that also moved must fail',
                    kinds(repin('no-numberless-pairing', 'moved')) == {'SHIFTED'}))
    results.append(('M10 drop hunk pairing: the re-pin on a reworded line must fail',
                    kinds(repin('no-hunk-pairing', 'prose')) == {'SHIFTED'}))
    results.append(('M11 read has-line at one number: at the new one both bare re-pins past the base end must '
                    'fall silent, and at the old one the wrong bare re-pin must stop gating',
                    not repin('has-line-at-tip', 'bare-past-end') and not repin('has-line-at-tip', 'bare-wrong')
                    and repin_exit('has-line-at-held', ['bare-narrowed']) == 0))
    results.append(('M12 take equal text as proof: the re-pin onto a look-alike must pass',
                    kinds(repin('no-diff-check', 'lookalike')) == {'RE-PINNED'}))
    results.append(('M13 drop the unconfirmed verdict: the re-pin away from gone content must stop failing',
                    kinds(repin('no-unconfirmed', 'gone')) == {'EDITED-IN-PLACE'}))
    results.append(('M14 ignore where the replacement landed: the re-pin onto the rewritten row must fail',
                    kinds(repin('no-landing', 'rewritten')) == {'UNCONFIRMED-RE-PIN'}))
    results.append(('M15 revert to the first identical line: the repeated line must report :4 and the '
                    'line taken out :3', addresses(repin('first-identical', 'repeated')) == {4}
                    and addresses(repin('first-identical', 'taken-out')) == {3}))
    results.append(('M16 stop looking in other hunks: the moved block must lose its address',
                    addresses(repin('no-block-move', 'block')) == {0}))
    results.append(('M17 drop the agreeing run: the moved block must land on the added look-alike at :6',
                    addresses(repin('no-agreeing-run', 'block')) == {6}))
    results.append(('M18 drop the confirmation: a diff that lies must report the wrong address :9',
                    addresses(repin('no-confirm', 'frozen', ['frozen'], DiffThatLies)) == {9}))
    results.append(('M19 drop the fallback for a number dead at base: both such re-pins must vanish',
                    not repin('no-dead-fallback', 'dead-at-base') and not repin('no-dead-fallback', 'dead-bare')))
    results.append(('M20 drop the retarget rule: both #915 shapes must read as rot -- the false positives '
                    'measured there', kinds(repin('no-retarget', 'retargeted')) == {'SHIFTED'}
                    and kinds(repin('no-retarget', 'base-end-plus-one')) == {'SHIFTED'}
                    and kinds(repin('no-retarget', 'retargeted-gone-added')) == {'UNCONFIRMED-RE-PIN'}))
    results.append(('M21 read no address as agreement: the re-pin onto a look-alike of a deleted line must '
                    'pass -- the regression this rule closes',
                    kinds(repin('no-address-agrees', 'lookalike-gone')) == {'RE-PINNED'}))
    results.append(('M22 stop asking the diff about a blank line: the correct blank re-pin must fail and '
                    'the wrong one lose its address', kinds(repin('no-blank-address', 'blank-right')) == {'SHIFTED'}
                    and addresses(repin('no-blank-address', 'blank-wrong')) == {0}))
    results.append(('M23 ask only for the single address: both sides of a tie must fail -- the false '
                    'positive a bare `== new` makes', kinds(repin('no-tie-sides', 'tie-near')) == {'SHIFTED'}
                    and kinds(repin('no-tie-sides', 'tie-far')) == {'SHIFTED'}))
    results.append(('M24 drop the tie rule: a cite left on a tied line must be handed its first side as an '
                    'address', addresses(repin('no-tie', 'tie-frozen')) == {6}))
    results.append(('M25 let rivals pair in file order: a row must pass on the strength of its sibling',
                    kinds(repin('no-lone-guard', 'deleted-sibling')) == {'RE-PINNED'}
                    and kinds(repin('no-lone-guard', 'row-id')) == {'RE-PINNED'}))
    results.append(('M26 drop exact pairing: rows swapped whole over a target swap must read as two repairs',
                    kinds(repin('no-exact-pairing', 'swap')) == {'RE-PINNED'}))
    results.append(('M27 drop both: reversed rows with their numbers intact must change verdict',
                    repin('no-lone-guard+no-exact-pairing', 'reversal') != REPINS['reversal'][2]))
    results.append(('M28 drop the same-length guard: a hunk that grew must pair its first line',
                    kinds(repin('no-same-length', 'longer')) == {'RE-PINNED'}))
    results.append(('M29 pair a base line twice: the new line beside a re-pin must take its number',
                    len(repin('no-taken', 'taken')) == 2))
    results.append(('M30 count the final newline as a line: :25 must stop being out of range, and :17 must '
                    'stop being past the base end', kinds(repin('phantom-line', 'tip-end-plus-one')) == {'UNCONFIRMED-RE-PIN'}
                    and kinds(repin('phantom-line', 'base-end-plus-one')) == {'SHIFTED'}))
    results.append(('M31 confirm an address byte for byte: the line that lost its indent must lose its address',
                    addresses(repin('confirm-raw', 'indented')) == {0}))
    MUTATE.add('no-diff-errors')
    try:
        rc = repin_scan(['correct'], DiffThatFails)[1]
    finally:
        MUTATE.discard('no-diff-errors')
    results.append(('M32 stop recording `git diff-tree` errors: the run must give a verdict, and the correct '
                    're-pin, its number lost, must read as rot', rc == 1))
    global ROT
    for kind in ROT:
        kept, ROT = ROT, tuple(k for k in ROT if k != kind)
        try:
            dead = not run_gate(out=lambda line: None)
        finally:
            ROT = kept
        results.append(('M33 take %s out of the gating verdicts: the gate must report itself dead (it passes '
                        'unmutated)' % kind, dead and alive))
    results.append(('M34 let a still-line retarget start from a line that did not stay put: gone content, a '
                    'deleted line and tied content must all read RETARGETED',
                    all(kinds(repin('retarget-unseen', key)) == {'RETARGETED'}
                        for key in ('retargeted-gone', 'taken-out-onto-still', 'tie-onto-still'))))
    results.append(('M35 take any text past the base end as added: the line a block move carried there '
                    'must read RETARGETED', kinds(repin('retarget-moved-text', 'retargeted-new')) == {'RETARGETED'}))
    results.append(('M36 take a line outside every hunk as added: the line pushed past the base end must read '
                    'RETARGETED', kinds(repin('retarget-outside-hunk', 'moved-past-end')) == {'RETARGETED'}))
    results.append(('M37 let content that moved to another line retarget onto added text: the wrong re-pin '
                    'must read RETARGETED', kinds(repin('retarget-moved-content', 'moved-onto-added')) == {'RETARGETED'}))
    results.append(('M38 read no single address as "did not move" past the base end: a tie and a taken-out '
                    'look-alike must both read RETARGETED',
                    kinds(repin('retarget-no-address', 'tie-onto-added')) == {'RETARGETED'}
                    and kinds(repin('retarget-no-address', 'taken-out-onto-added')) == {'RETARGETED'}))
    results.append(('M39 count a blank cited line as gone: its re-pin onto added text must read RETARGETED',
                    kinds(repin('blank-retargets', 'blank-onto-added')) == {'RETARGETED'}))

    for k, (name, c) in enumerate(LOST.items(), 40):
        MUTATE.add(c.rule)
        try:
            v = lost_object_verdict(name)
        finally:
            MUTATE.discard(c.rule)
        whole = lost_object_verdict(name, damaged=False)
        results.append((f'M{k} read a damaged {name} as if whole or absent ({c.rule}): the run must print the wrong '
                        f'verdict the abort exists to prevent, {c.false_verdict} -- got {v}; the fixture whole '
                        f'must exit {c.whole} -- got {whole}',
                        v == c.false_verdict and whole.startswith('exit %d,' % c.whole)))
    MUTATE.add('diff-context-ok')
    try:
        v = diff_context_verdict()
    finally:
        MUTATE.discard('diff-context-ok')
    whole = diff_context_verdict(inject=False)
    results.append((f'M{40 + len(LOST)} read a `-U0` diff with context lines as if clean (diff-context-ok): the '
                    f'wrong re-pin must pass, exit 0 -- got {v}; without GIT_DIFF_OPTS it must fail, exit 1 -- '
                    f'got {whole}', v == 'exit 0' and whole == 'exit 1'))
    for k, (name, c) in enumerate(GREP.items(), 41 + len(LOST)):
        MUTATE.add(c.rule)
        try:
            v = grep_case_verdict(name)
        finally:
            MUTATE.discard(c.rule)
        whole = grep_case_verdict(name)
        results.append((f'M{k} read the citer rows of a {name} with one rule off ({c.rule}): with only that rule '
                        f'off the run must read {c.unpinned} -- got {v}; with it on they must read whole and fire '
                        f'-- got {whole}',
                        v == c.unpinned and whole == GREP_WANT))
    MUTATE.add('rev-path-ok')
    try:
        v = path_rev_verdict()
    finally:
        MUTATE.discard('rev-path-ok')
    whole = path_rev_verdict(named=False)
    results.append((f'M{41 + len(LOST) + len(GREP)} read a tip named as a path as any rev (rev-path-ok): '
                    f'`<tip>:x` must read as the directory `x`, a clean exit 0, SHIFTED=0 -- got {v}; '
                    f'named by its ID the tip must exit 1, SHIFTED=1 -- got {whole}',
                    v == 'exit 0, SHIFTED=0' and whole == 'exit 1, SHIFTED=1'))
    MUTATE.add('rev-suffix')
    try:
        v = reflog_rev_verdict(REFLOG_TYPO)
    finally:
        MUTATE.discard('rev-suffix')
    whole = reflog_rev_verdict(REFLOG + '@{2000-01-11}')
    results.append((f'M{42 + len(LOST) + len(GREP)} ask for a rev name with `^{{}}` in one call (rev-suffix): '
                    f'`{REFLOG_TYPO}` must read as the base, a clean exit 0, SHIFTED=0 -- got {v}; '
                    f'`{REFLOG}@{{2000-01-11}}` must name the tip, exit 1, SHIFTED=1 -- got {whole}',
                    v == 'exit 0, SHIFTED=0' and whole == 'exit 1, SHIFTED=1'))
    MUTATE.add('rev-warning-ok')
    try:
        v = reflog_rev_verdict(REFLOG_EARLY)
    finally:
        MUTATE.discard('rev-warning-ok')
    results.append((f'M{43 + len(LOST) + len(GREP)} take a rev git reads only with a warning (rev-warning-ok): '
                    f'`{REFLOG_EARLY}` must read as the base, a clean exit 0, SHIFTED=0 -- got {v}; '
                    f'`{REFLOG}@{{2000-01-11}}` must name the tip, exit 1, SHIFTED=1 -- got {whole}',
                    v == 'exit 0, SHIFTED=0' and whole == 'exit 1, SHIFTED=1'))

    allgood = True
    for label, tripped in results:
        print(f"  [{'OK' if tripped else 'BROKEN'}] {label} -> "
              f"{'probe holds (good)' if tripped else 'probe FAILS (BAD)'}")
        allgood = allgood and tripped
    if not allgood:
        print('[inbound-cites] MUTATION RECEIPT FAILED')
        return 1
    print('[inbound-cites] MUTATION RECEIPT OK: every perturbation trips and every probe holds.')
    return 0


@guarded
def selftest():
    print('[inbound-cites] SELF-TEST -- can-it-fire + negative controls (throwaway repo, real git)')
    why = unfit_re()
    if why:
        print('[inbound-cites] ABORT: ' + why)
        return 2
    if not run_gate():
        print('[inbound-cites] SELF-TEST FAILED')
        return 1
    print('[inbound-cites] SELF-TEST OK')
    return 0


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(selftest())
    if '--mutation-receipt' in sys.argv:
        sys.exit(mutation_receipt())
    args = [a for a in sys.argv[1:] if a != '-v']
    if len(args) != 2:
        # 2, not sys.exit(<str>)'s 1: an empty `$(git merge-base ...)` in the Makefile
        # leaves one argument, and that is a gate that could not run, not a verdict.
        print('usage: verify-inbound-cite-shift.py <base> <tip> [-v] | --selftest | --mutation-receipt',
              file=sys.stderr)
        sys.exit(2)
    sys.exit(main(args[0], args[1], '-v' in sys.argv))
