#!/bin/bash
# Fetches the exact library and font versions the game uses, into app/dl/x (not kept in the repo).
set -e
cd "$(dirname "$0")"; mkdir -p dl/x; cd dl
get(){ f=$(npm pack "$1" --silent | tail -1); mkdir -p "x/$2"; tar xzf "$f" -C "x/$2"; }
get three@0.128.0 three-0.128.0
get three@0.170.0 three-0.170.0
get postprocessing@6.36.4 postprocessing-6.36.4
get n8ao@1.9.4 n8ao-1.9.4
get @fontsource/eb-garamond@6.0.1 fontsource-eb-garamond-6.0.1 || true
get @fontsource/im-fell-english@6.0.0 fontsource-im-fell-english-6.0.0 || true
get @fontsource/saira-condensed@6.0.1 fontsource-saira-condensed-6.0.1 || true
ls x
