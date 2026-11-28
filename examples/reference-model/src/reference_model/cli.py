"""Train, evaluate, infer, export and measure a complete synthetic contribution."""

import argparse
import json
import platform
import statistics
import time
from datetime import UTC, datetime
from pathlib import Path

import numpy as np

from reference_model.dataset import generate
from reference_model.evaluate import evaluate
from reference_model.export import export_json
from reference_model.train import train


def run(output_dir: Path, seed: int = 7, steps: int = 100) -> None:
    # Foundation is optional for library inference, required only for standardized records.
    from eo_models.core.artifacts import sha256_file
    from eo_models.core.metadata import BenchmarkMetadata, DatasetMetadata, ModelMetadata
    from eo_models.core.validation import save_record

    output_dir.mkdir(parents=True, exist_ok=True)
    model = train(seed=seed, steps=steps)
    artifact = output_dir / "model.json"
    export_json(model, artifact)
    evaluation = evaluate(model, seed=seed + 1)
    image, _ = generate(2, seed + 2)
    image = image[:1]
    for _ in range(3):
        model.predict(image)
    timings = []
    for _ in range(20):
        start = time.perf_counter_ns()
        output = model.predict(image)
        timings.append((time.perf_counter_ns() - start) / 1e6)
    (output_dir / "prediction.json").write_text(json.dumps(output.tolist()) + "\n")
    (output_dir / "evaluation.json").write_text(json.dumps(evaluation, indent=2) + "\n")
    identifier = "reference.synthetic-logistic"
    metadata = ModelMetadata.model_validate(
        dict(
            schema_version="1.0",
            identifier=identifier,
            name="Synthetic logistic classifier",
            version="1.0.0",
            architecture="spatial mean + linear sigmoid",
            application_domain="synthetic demonstration",
            task="classification",
            description="Original toy model; not trained on EO data.",
            license="Apache-2.0",
            training_datasets=[
                dict(
                    name="generated-toy", version="1.0", location="dataset.py", license="Apache-2.0"
                )
            ],
            artifact=dict(
                location="model.json", format="tiny-logistic-v1", sha256=sha256_file(artifact)
            ),
            input=dict(
                sensor="synthetic",
                modality="synthetic",
                bands=["b0", "b1", "b2"],
                shape=[None, 3, 8, 8],
                layout="NCHW",
                channel_axis=1,
                dtype="float32",
                normalization=dict(method="none", description="Generator values; no scaling"),
            ),
            output=dict(
                shape=[None, 1],
                format="probability",
                layout="NC",
                semantics="Probability of synthetic class 1; threshold 0.5, not wildfire.",
                classes=[
                    dict(id=0, name="negative", description="Negative generator offset"),
                    dict(id=1, name="positive", description="Positive generator offset"),
                ],
            ),
            supported_backends=["numpy"],
            hardware_architectures=["arm64", "amd64"],
            precisions=["float32"],
            evaluation_metrics=evaluation,
            benchmark_references=["benchmark.json"],
            known_limitations=[
                "Toy separable data; synthetic accuracy is not real-world wildfire accuracy."
            ],
        )
    )
    save_record(metadata, output_dir / "metadata.yaml")
    dataset = DatasetMetadata.model_validate(
        dict(
            schema_version="1.0",
            identifier="generated-toy",
            version="1.0",
            source_url="https://github.com/leotrek/eo-models/tree/main/examples/reference-model",
            license="Apache-2.0",
            sensor="synthetic",
            acquisition_dates=dict(description="Generated data; no acquisition dates"),
            geographic_coverage=dict(description="No real geographic coverage"),
            bands=["b0", "b1", "b2"],
            spatial_resolution=None,
            label_type="classification",
            label_generation_methodology="Balanced alternating labels shift normal noise by +/-0.8",
            split_methodology=f"Independent RNG seeds: training {seed}, evaluation {seed + 1}",
            known_limitations=["No physical sensor model or wildfire labels"],
            citations=["Original eo-models synthetic generator; no third-party dataset"],
        )
    )
    save_record(dataset, output_dir / "dataset.yaml")
    record = BenchmarkMetadata.model_validate(
        dict(
            schema_version="1.0",
            model_identifier=identifier,
            model_version="1.0.0",
            artifact_sha256=metadata.artifact.sha256,
            hardware_identifier=platform.machine(),
            cpu_architecture=platform.machine(),
            cpu_model=platform.processor() or platform.machine(),
            gpu=None,
            available_memory_bytes=None,
            operating_system=platform.platform(),
            backend="numpy",
            backend_version=np.__version__,
            precision="float32",
            input_shape=list(image.shape),
            batch_size=1,
            threads=dict(environment={}),
            warmup_iterations=3,
            measured_iterations=20,
            mean_latency_ms=statistics.mean(timings),
            median_latency_ms=statistics.median(timings),
            p95_latency_ms=float(np.percentile(timings, 95)),
            throughput_samples_per_second=1000 / statistics.mean(timings),
            methodology="Illustrative synchronous perf_counter_ns wall time of predict including "
            "input checks/allocations, excluding load/warmup/serialization. NumPy "
            "thread configuration unmanaged; memory, power and energy unmeasured.",
            timestamp=datetime.now(UTC),
        )
    )
    save_record(record, output_dir / "benchmark.json")
    (output_dir / "training-config.json").write_text(
        json.dumps(
            dict(
                seed=seed,
                steps=steps,
                learning_rate=0.5,
                train_samples=64,
                evaluation_samples=32,
                numpy_version=np.__version__,
            ),
            indent=2,
        )
        + "\n"
    )
    print(f"Wrote independently generated artifacts and validated records to {output_dir}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("results/demo"))
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--steps", type=int, default=100)
    args = parser.parse_args()
    run(args.output_dir, args.seed, args.steps)


if __name__ == "__main__":
    main()
