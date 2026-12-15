# Combined S09–S10 slide source

## 1. Sorting showdown

S09 + S10 | 90 minutes each
Merge sort • 3-way quicksort • benchmarking

**Speaker notes:** Ask: How would you sort a million game scores?

## 2. The challenge

Fast? Stable? Memory-efficient?
Input distribution changes the winner.

**Speaker notes:** Let students predict which algorithm handles repeated values best.

## 3. Divide and conquer

Split → solve smaller problems → combine

**Speaker notes:** Connect to recursion and the recurrence ideas from S02.

## 4. Merge sort: split

[8, 3, 7, 2] → [8, 3] + [7, 2]
→ [8] [3] [7] [2]

**Speaker notes:** Trace each split and ask students to narrate.

## 5. Merge sort: merge

[3] + [8] → [3, 8]
[2] + [7] → [2, 7]
→ [2, 3, 7, 8]

**Speaker notes:** Explain that the merge step uses two pointers.

## 6. Merge sort costs

T(n)=2T(n/2)+Θ(n)
Time Θ(n log n); auxiliary memory Θ(n)
Stable with left-first ties

**Speaker notes:** Explain why recursion has logarithmic depth.

## 7. Quicksort: the pivot

Partition around a pivot; recursively sort partitions
Poor pivots can cause Θ(n²) time

**Speaker notes:** Demonstrate already sorted input with a first-element pivot.

## 8. Three-way partition

< pivot | == pivot | > pivot
Especially effective with many duplicates

**Speaker notes:** Use colors or student volunteers for the three regions.

## 9. Dutch national flag

lt, i, gt pointers
< : swap left; = : advance; > : swap right

**Speaker notes:** Trace [4,2,4,1,4] with pivot 4.

## 10. Sort comparison

Merge: stable, Θ(n log n), Θ(n) extra
3-way quick: typically fast, worst Θ(n²), in-place partition

**Speaker notes:** Clarify recursion stack and pivot selection assumptions.

## 11. S09 challenge

Trace [5,1,5,2,5,3]
Which algorithm benefits from duplicates?

**Speaker notes:** Students work in pairs, then explain.

## 12. S09 checkpoint

Explain stability, worst case, and memory trade-off

**Speaker notes:** Transition: theory predicts growth; experiments measure actual runtime.

## 13. S10: scientific benchmarking

Same data, repeat runs, record environment
Measure time and memory separately

**Speaker notes:** Ask: why is one timing not convincing?

## 14. Four input families

Random | sorted | reverse | duplicate-heavy
Use fixed seeds

**Speaker notes:** Show how input characteristics affect algorithms.

## 15. Timing correctly

Warm-up; perf_counter(); median of repeats
Avoid measuring input generation

**Speaker notes:** Explain variability, CPU load, and garbage collection.

## 16. Scale responsibly

Official A2 sizes: 10⁴–10⁷
Start small; increase only with adequate RAM/time

**Speaker notes:** Large tests are not mandatory in shared Colab classroom runtime.

## 17. Normalize results

Plot time against n log₂(n)
A graph supports evidence, not a proof

**Speaker notes:** Explain why constant factors and hardware matter.

## 18. A2 studio

Heapsort + mergesort + 3-way quicksort
Benchmark and interpret findings

**Speaker notes:** Do not invent submission dates or grade weights.

## 19. Exit ticket

What would you choose for stable records?
What if almost every key is identical?

**Speaker notes:** Ask students to defend their choices with complexity and observations.