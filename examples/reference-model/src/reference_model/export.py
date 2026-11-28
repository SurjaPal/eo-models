"""Portable JSON weights by default; explicit optional ONNX opset-17 export."""

from pathlib import Path

from reference_model.model import TinyClassifier


def export_json(model: TinyClassifier, path: str | Path) -> None:
    model.save(path)


def export_onnx(model: TinyClassifier, path: str | Path) -> None:
    import onnx
    from onnx import TensorProto, helper, numpy_helper

    graph = helper.make_graph(
        [
            helper.make_node("ReduceMean", ["image"], ["features"], axes=[2, 3], keepdims=0),
            helper.make_node("MatMul", ["features", "weights"], ["linear"]),
            helper.make_node("Add", ["linear", "bias"], ["logits"]),
            helper.make_node("Sigmoid", ["logits"], ["probability"]),
        ],
        "tiny-logistic",
        [helper.make_tensor_value_info("image", TensorProto.FLOAT, ["batch", 3, 8, 8])],
        [helper.make_tensor_value_info("probability", TensorProto.FLOAT, ["batch", 1])],
        [
            numpy_helper.from_array(model.weights, "weights"),
            numpy_helper.from_array(model.bias, "bias"),
        ],
    )
    artifact = helper.make_model(graph, opset_imports=[helper.make_opsetid("", 17)], ir_version=9)
    onnx.checker.check_model(artifact)
    onnx.save(artifact, str(path))
