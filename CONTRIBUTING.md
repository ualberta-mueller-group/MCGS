# Contributing to MCGS

Thank you for helping improve MCGS. Small, focused pull requests are easiest
to review. For architecture and style details, also see
[`docs/development-notes.md`](docs/development-notes.md) and
[`docs/style.md`](docs/style.md).

## Setup

MCGS requires a C++17 compiler, CMake 4.2 or newer, and Git submodules:

```sh
git clone --recursive https://github.com/ualberta-mueller-group/MCGS.git
cd MCGS
```

For an existing clone, initialize the dependency with:

```sh
git submodule update --init
```

## Build and test

```sh
cmake -B build
cmake --build build -j4
cmake --build build -j4 -t test
```

Before opening a pull request, run the standard tests. Changes involving
object ownership, serialization, hashing, or play/undo logic should also be
tested with AddressSanitizer:

```sh
cmake -B build-asan -DASAN=1
cmake --build build-asan -j4 -t test
```

The longer test set is available as the `test_extra` build target.

## Formatting and static analysis

The repository contains formatting and clang-tidy configuration. With the
required tools installed, use the helper targets listed by
`cmake --build build --target help`, including `format`, `format_replace`, and
the clang-tidy targets.

## Pull requests

- Keep changes focused and explain the problem they solve.
- Add or update tests for observable behavior changes.
- Document new command-line or CMake options.
- Include the compiler, configuration, and tests used for verification.
