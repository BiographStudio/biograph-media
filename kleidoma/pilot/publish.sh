#!/bin/bash
# Αποθηκεύει τα αποτελέσματα στο ίδιο branch: publish.sh <όνομα> <φάκελος>
set -e
mkdir -p "kleidoma/results/$1" && cp -r "$2"/. "kleidoma/results/$1/"
git config user.name kleidoma-bot && git config user.email kleidoma-bot@users.noreply.github.com
git add kleidoma/results
git diff --cached --quiet && { echo "ίδια αποτελέσματα, τίποτα νέο"; exit 0; }
git commit -qm "kleidoma: αποτελέσματα $1"
for i in 1 2 3 4 5; do git pull -q --rebase origin "$GITHUB_REF_NAME" && git push -q && exit 0; sleep 5; done; exit 1
