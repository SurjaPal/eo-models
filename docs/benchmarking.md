# Benchmark records and reproducibility

The foundation provides a schema, not a production measurement framework. Each benchmark,
optimization or inference contribution implements its own runner using an already available
public or synthetic model and independent dependencies. It does not wait for another issue.

Report exact artifact SHA-256 and model identifier/version, hardware board/CPU architecture/
CPU model/accelerator, available memory bytes (null if unknown), OS/backend versions, precision,
input shape/layout/batch configuration and actual thread settings. Include warmups and measured
iterations. Record milliseconds for mean/median/P95 latency, samples/second for throughput,
bytes for peak process and accelerator memory, percent utilization (define sampling/normalization)
and watts for power. Unsupported/unmeasured metrics stay absent/null, never invented.

Describe timer and synchronization, percentile calculation, repetition counts, preprocessing,
I/O, allocation/loading inclusion, input provenance, concurrency, process scope, thermal/power
settings and peak collection method. GPU operations require synchronization before elapsed time
is recorded. Distinguish whole-process RSS from model allocations and available system memory.
Unknown memory inventory is not a performance measurement; preserve null explicitly.

Energy requires value, J or Wh, measured/estimated kind, source, methodology and measurement
boundaries (e.g. whole board/accelerator, idle subtraction and time interval). Identify estimates
and their assumptions. Do not substitute TDP for measured energy. Timestamp records with timezone.

Physical Raspberry Pi, Jetson and workstation evaluations remain optional hardware runs. Compare
identical model artifacts, shapes and comparable methods. Record unsupported providers clearly.
The reference model's local wall-time example is illustrative, not a hardware ranking or flight
qualification. Its synthetic accuracy is not real-world wildfire accuracy.
