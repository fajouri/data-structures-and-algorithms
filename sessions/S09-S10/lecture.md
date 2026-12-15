# Lecturer notes — S09 + S10

## S09: tell a story
Imagine sorting millions of online game scores. A naive algorithm may compare far too many pairs. Divide-and-conquer asks: can we break the problem into manageable pieces?

**Merge sort** divides the list in half until single-element lists remain, then merges two sorted halves. Trace `[8,3,7,2]` into `[8,3]`, `[7,2]`, then `[3,8]` and `[2,7]`, finally `[2,3,7,8]`. Its recurrence `T(n)=2T(n/2)+Θ(n)` gives `Θ(n log n)` time; conventional list-based implementation needs `Θ(n)` auxiliary space. A left-first merge on equal keys is stable.

**Quicksort** chooses a pivot and partitions around it. A consistently unbalanced split leads to `Θ(n²)` time; expected `Θ(n log n)` requires suitable randomization or input assumptions. Three-way quicksort partitions into `<`, `=`, `>` regions, reducing redundant work on duplicate-heavy input. In-place partitioning does not mean zero extra memory: recursion still consumes stack space.

**Three-way invariant:** positions before `lt` are less than pivot, `[lt,i)` equal, `(gt,end]` greater, and `[i,gt]` unknown. Swap/advance according to comparison. Each step shrinks the unknown region, ensuring termination.

Ask students: Why is a stable sort useful for sorting records by multiple keys? Why can a sorted list be a bad case for a poor pivot rule?

## S10: benchmark as an experiment
Use identical copies of each input, fixed random seeds, warm-up, repeated runs, median timing, and record Python version/hardware. Exclude dataset generation from timed sections. Input distributions: random, sorted, reversed, many duplicates. Use `time.perf_counter()`. Keep memory and time metrics distinct. Plot runtime against `n` and optionally `n log₂ n`. Measurements do not prove asymptotic bounds.

**Official A2:** implement heapsort, three-way quicksort, and mergesort; benchmark 10⁴–10⁷ with an agreed resource plan. Demonstrate modest sizes in Colab to avoid runtime failures. No invented graded deadlines, rubrics or weights.

**Engagement prompt:** A social app has a million posts, many with the same popularity score. Which sort would you test first, and what evidence would change your mind?

## References
CLRS (2022), *Introduction to Algorithms*, 4th ed.; Goodrich et al. (2013), *Data Structures and Algorithms in Python*.
