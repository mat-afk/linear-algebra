#!/usr/bin/env bash

ASSIG="assignments/$1"
shift

if [[ ! -d $ASSIG ]]; then
    echo "Error: assignment not found."
    exit 1
fi

FILE="$ASSIG/main.pdf"

if [[ ! -f $FILE ]]; then
    echo "Error: assignment does not have a 'main.pdf' report."
    exit 1
fi

xdg-open $FILE &
