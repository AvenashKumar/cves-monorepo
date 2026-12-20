#!/usr/bin/env python3
"""Labelled simulation of the workerd shared-heap tenant boundary failure.

This is NOT workerd, NOT a reproduction, and contains no payload. It models
one idea from the Check Point Research disclosure in plain Python: many
tenants share one process heap, and a bounds-check miss in native glue code
(URLPattern group counting) lets one tenant read past its own allocation
into a neighbour's marker. The fixed model checks the bound and refuses.

Run: python3 simulation.py
"""

# A toy shared heap: tenant A's allocation sits next to tenant B's marker.
# In real workerd this is the tcmalloc native heap, outside the V8 cage.
SHARED_HEAP = [
    "tenant-a:nameList[0]=id",
    "tenant-a:nameList[1]=slug",
    "tenant-b:MARKER-SECRET-DO-NOT-READ",
]


def vulnerable_read(index):
    """Model of the bug: loop trusts the regex group count, never checks
    it against the name list length, so it reads one entry too far."""
    name_list_length = 2  # what URLPattern counted
    regex_group_count = 3  # what V8 actually produced (nested group)
    if index < regex_group_count:  # bug: checks the wrong count
        return SHARED_HEAP[index]
    return None


def fixed_read(index):
    """Model of the fix: the read is bounded by the name list itself."""
    name_list_length = 2
    if index < name_list_length:
        return SHARED_HEAP[index]
    return "REJECTED: index past end of name list"


def main():
    print("Labelled simulation only. No workerd code, no payload.")
    print()
    print("Tenant A reads its own entries (both models agree):")
    for i in (0, 1):
        print(f"  index {i}: vulnerable={vulnerable_read(i)!r} fixed={fixed_read(i)!r}")
    print()
    print("Tenant A reads one entry too far (the nested-group mismatch):")
    leaked = vulnerable_read(2)
    print(f"  vulnerable model returned: {leaked!r}")
    print(f"  fixed model returned:      {fixed_read(2)!r}")
    print()
    if leaked and "MARKER" in leaked:
        print("RESULT: vulnerable model crossed the tenant boundary and read")
        print("the neighbour marker. Fixed model refused. That gap, in real")
        print("native code on a shared heap, is the whole vulnerability class.")
    else:
        print("RESULT: simulation did not cross the boundary (unexpected).")


if __name__ == "__main__":
    main()
