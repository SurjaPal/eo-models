"""Independent reference smoke, roundtrip and error tests; no external data."""

import json

import numpy as np
import pytest
from reference_model.dataset import generate
from reference_model.evaluate import evaluate
from reference_model.export import export_json, export_onnx
from reference_model.model import TinyClassifier
from reference_model.predict import predict
from reference_model.train import train


def test_training_roundtrip(tmp_path):
    model = train()
    images, _ = generate(seed=8)
    assert evaluate(model)["synthetic_accuracy"] > 0.95
    np.testing.assert_array_equal(model.weights, train().weights)
    artifact = tmp_path / "model.json"
    export_json(model, artifact)
    np.testing.assert_array_equal(predict(artifact, images), model.predict(images))
    with pytest.raises(ValueError):
        model.predict(images.astype(np.float64))
    with pytest.raises(ValueError):
        model.predict(images[:, :2])
    with pytest.raises(ValueError):
        train(steps=0)
    artifact.write_text(json.dumps(dict(format="tiny-logistic-v1", weights=[], bias=[])))
    with pytest.raises(ValueError):
        TinyClassifier.load(artifact)


@pytest.mark.optional
def test_onnx_parity(tmp_path):
    pytest.importorskip("onnx")
    ort = pytest.importorskip("onnxruntime")
    path = tmp_path / "model.onnx"
    model = train()
    export_onnx(model, path)
    session = ort.InferenceSession(str(path), providers=["CPUExecutionProvider"])
    inputs, _ = generate(4)
    np.testing.assert_allclose(
        session.run(None, {"image": inputs})[0], model.predict(inputs), rtol=1e-5, atol=1e-6
    )
