#!python


def counting_sort(numbers):
    """Sort given numbers (integers) by counting occurrences of each number,
    then looping over counts and copying that many numbers into output list.
    Running time: O(n + k), where n=len(numbers), k=max(numbers)-min(numbers)+1.
    Memory usage: O(k) extra space for counts."""
    if len(numbers) <= 1:
        return

    min_value = min(numbers)
    max_value = max(numbers)
    counts = [0] * (max_value - min_value + 1)

    for number in numbers:
        counts[number - min_value] += 1

    index = 0
    for value_offset, count in enumerate(counts):
        value = min_value + value_offset
        for _ in range(count):
            numbers[index] = value
            index += 1


def bucket_sort(numbers, num_buckets=10):
    """Sort given numbers by distributing into buckets representing subranges,
    then sorting each bucket and concatenating all buckets in sorted order.
    Running time: O(n + b + sum(sort(bucket_i))) where b is number of buckets;
    approximately O(n) on near-uniform data and O(n^2) in worst-case skew.
    Memory usage: O(n + b) extra space for buckets."""
    if len(numbers) <= 1:
        return

    if num_buckets <= 0:
        raise ValueError('num_buckets must be positive')

    min_value = min(numbers)
    max_value = max(numbers)
    if min_value == max_value:
        return

    buckets = [[] for _ in range(num_buckets)]
    value_range = max_value - min_value + 1

    for number in numbers:
        bucket_index = (number - min_value) * num_buckets // value_range
        if bucket_index == num_buckets:
            bucket_index -= 1
        buckets[bucket_index].append(number)

    index = 0
    for bucket in buckets:
        bucket.sort()
        for value in bucket:
            numbers[index] = value
            index += 1