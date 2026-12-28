#!/bin/bash
# Turns pub/ into ../../play : the version on GitHub Pages, which also installs on a phone or iPad and works offline.
set -e
cd "$(dirname "$0")"; [ -d dl/x ] || bash getlibs.sh; python3 mkapp.py
