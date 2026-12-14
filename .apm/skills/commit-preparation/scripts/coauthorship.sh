#!/usr/bin/env bash
# Read or replace the user preference independently of identity configuration.
set -eu
directory="${XDG_CONFIG_HOME:-$HOME/.config}/mai"
file="$directory/coauthorship"
case "$#:${1:-}" in
  0:)
    if [[ ! -e "$file" ]]; then
      echo unset
      exit 0
    fi
    value=$(cat -- "$file")
    case "$value" in
      enabled=yes|enabled=no) echo "${value#enabled=}" ;;
      *) echo invalid ;;
    esac
    ;;
  1:yes|1:no)
    umask 077
    mkdir -p -- "$directory"
    temporary=$(mktemp "$directory/.coauthorship.XXXXXXXX")
    trap 'rm -f -- "$temporary"' EXIT
    printf 'enabled=%s\n' "$1" > "$temporary"
    mv -- "$temporary" "$file"
    bash "$0"
    ;;
  *) echo 'usage: coauthorship.sh [yes|no]' >&2; exit 2 ;;
esac
