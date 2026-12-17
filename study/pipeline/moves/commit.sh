#!/bin/bash
# usage: commit.sh "<commit msg file>" "<notes entry file>" path1 path2 ...
set -e
cd /workspace/Veilforge-Attacks
MSG=$1; NOTE=$2; shift 2
mkdir -p study/pipeline/moves
cp /workspace/fx-moves/mlib.py /workspace/fx-moves/[a-e].py /workspace/fx-moves/review.py /workspace/fx-moves/index_moves.py /workspace/fx-moves/commit.sh /workspace/fx-moves/qa_moves.py study/pipeline/moves/ 2>/dev/null || true
python3 /workspace/fx-moves/index_moves.py
cat "$NOTE" >> NOTES.md
git add -- "$@" study/pipeline/moves README.md NOTES.md
git commit -q -F "$MSG" -- "$@" study/pipeline/moves README.md NOTES.md
git fetch -q origin
if ! git merge-base --is-ancestor origin/main HEAD; then git pull --rebase --autostash -q origin main; fi
git push -q origin HEAD:main
git log --oneline -1
