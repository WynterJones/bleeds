# bleeds — Maintained Justfile

set shell := ["bash", "-cu"]

[default]
help:
    @just --list --unsorted

check:
    blood check

lint:
    blood lint

test:
    blood test

fuzz:
    blood test --fuzz 200 -k fuzz

build:
    blood build -o ./bleeds

ready:
    bd ready --lanes

eval:
    python3 evals/run-eval.py --save evals/scorecard.json

site:
    node scripts/build-site.mjs

install: build
    mkdir -p ~/.local/bin
    cp ./bleeds ~/.local/bin/bleeds
    chmod +x ~/.local/bin/bleeds
