from itertools import cycle, islice, count

# cycle performs a round-robin style iteration. Goes INFINITELY and needs to be bounded!

workers = cycle(["alice", "bob", "carol"])
tasks = ["t1", "t2", "t3", "t4", "t5", "t6", "t7"]

print(next(workers))
print(next(workers))
print(next(workers))
print(next(workers))

# In this case, zip creates (task, worker) pairs automatically, cycling through workers
for task, worker in zip(tasks, workers):
    print(f"{task} -> {worker}")

# t1 -> alice
# t2 -> bob
# t3 -> carol
# t4 -> alice
# t5 -> bob
# t6 -> carol
# t7 -> alice

print(next(zip(tasks, workers)))
print(next(zip(tasks, workers)))

### Iterator Slicing with islice. Returns a lazy iterator

# islice(iterable, stop)              # first `stop` items
# islice(iterable, start, stop)       # from start up to (not including) stop
# islice(iterable, start, stop, step) # with a step
# islice(iterable, 2, None) # from index 2 to the end

it = iter(range(10))
#print(it[2:5]) - TypeError:  'range_iterator' object is not subscriptable

print(list(islice(it, 2, 5))) # Does not consume the whole list. Just what is needed
print(list(it)) # [5, 6, 7, 8, 9]. Consumes the source.

### Bounding Infinite Iterators

# cycle pairs with islice to limit itself.
print(list(islice(cycle("ab"), 5)))      # ['a', 'b', 'a', 'b', 'a']
print(list(islice(count(10), 4)))        # [10, 11, 12, 13]   (count is infinite)
print(list(islice(count(), 0, 10, 3)))   # [0, 3, 6, 9]

print(list(cycle("ab")))

# islice(iterable, start, stop, step) = lazy, forward-only slicing for iterators.
# It pulls only what's asked, advances (consumes) the source as it goes, rejects negative indices,
# and is the canonical way to take a finite chunk out of an infinite iterator like cycle or count.

# When you'd reach for it
# Goal	Use
# Take first N of an infinite/iterator	islice(it, N)
# Skip first N, then take M	islice(it, N, N+M)
# Every k-th element lazily	islice(it, 0, None, k)
# Slice a list	just lst[a:b:c] — don't use islice
# Need random access / re-iteration	convert to list/tuple first