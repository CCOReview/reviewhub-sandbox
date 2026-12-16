# Latency samples

Record each completed request duration as a nonnegative integer number of milliseconds. Keep measured zeros. An empty batch has no measurements. Do not report any percentile for it.

For a nonempty batch of N samples, sort the durations in ascending order. Use the nearest-rank convention for the 95th percentile. Select the value at one-based position ceil(95 × N / 100), without interpolation. For one sample return the sample itself. For [0, 3, 9] report 9 ms.
