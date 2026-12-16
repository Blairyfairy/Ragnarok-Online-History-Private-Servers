#!/usr/bin/env bash
set -eu

echo "This repository contains clean-room examples."
echo "NPC scripts are interpreted by the target emulator and are not compiled with this script."
echo
echo "The C and C++ comparison files are illustrative native-language examples:"
echo "  gcc examples/language_comparisons/c_vs_script.c -o /tmp/c_example"
echo "  g++ examples/language_comparisons/cpp_vs_script.cpp -o /tmp/cpp_example"
