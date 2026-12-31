#pragma once
#include <cstdio>
#include <string>

static int failures = 0;
static int total_before = 0;
static int visits = 0;

inline void check(bool ok, const char *what) {
  printf("%s: %s\n", ok ? "ok" : "FAIL", what);
  failures += !ok;
}

// Every fault must name its reason, disarm the trap and leave the relay off
inline void check_fault(const char *reason, const std::string &last_fault, bool armed, bool relay) {
  check(last_fault.find(reason) != std::string::npos && !armed && !relay, reason);
}
