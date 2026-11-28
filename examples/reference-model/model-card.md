# Synthetic logistic reference

Original spatial-mean logistic model trained with gradient descent on generated float32
NCHW [N,3,8,8] noise. Labels encode a deliberately separable mean offset. No real imagery,
geographic coverage, sensor response or wildfire labels are involved. Evaluation uses
independent RNG seeds; synthetic scores do not establish wildfire accuracy or generalization.
Classes: 0 negative offset, 1 positive offset. Output: [N,1] class-1 probability.
The generator and original JSON weights are prepared under Apache-2.0; no third-party weights.
There are no geospatial coordinates or nodata; real adapters must explicitly preserve both.
Generated results belong outside Git or under the ignored results directory.
