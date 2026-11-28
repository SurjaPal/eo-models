# Independent contribution roadmap

The foundation and synthetic reference are implemented. Fifteen complete independent
contribution drafts are prepared; actual issue links will replace drafts after publication.

- [Implement end-to-end U-Net wildfire segmentation](contribution-issues/01-unet-segmentation.md): `models/wildfire/unet-segmentation/`
- [Implement end-to-end MobileNetV3 wildfire classification](contribution-issues/02-mobilenet-classification.md): `models/wildfire/mobilenet-classification/`
- [Implement end-to-end MobileNetV3 wildfire segmentation](contribution-issues/03-mobilenet-segmentation.md): `models/wildfire/mobilenet-segmentation/`
- [Implement end-to-end SegFormer wildfire segmentation](contribution-issues/04-segformer-segmentation.md): `models/wildfire/segformer-segmentation/`
- [Implement thermal wildfire detection](contribution-issues/05-thermal-detection.md): `models/wildfire/thermal-detection/`
- [Implement optical and thermal wildfire detection through multisensor fusion](contribution-issues/06-optical-thermal-fusion.md): `models/wildfire/optical-thermal-fusion/`
- [Implement burned-area segmentation](contribution-issues/07-burned-area-segmentation.md): `models/wildfire/burned-area-segmentation/`
- [Implement wildfire spread forecasting](contribution-issues/08-spread-forecasting.md): `models/wildfire/spread-forecasting/`
- [Implement wildfire dataset generation using VIIRS observations](contribution-issues/09-viirs-weak-labeling.md): `datasets/wildfire/viirs-weak-labeling/`
- [Implement a model quantization toolkit](contribution-issues/10-quantization.md): `optimization/quantization/`
- [Implement a model pruning toolkit](contribution-issues/11-pruning.md): `optimization/pruning/`
- [Implement a knowledge distillation toolkit](contribution-issues/12-knowledge-distillation.md): `optimization/knowledge-distillation/`
- [Implement memory-efficient EO inference](contribution-issues/13-memory-efficient-inference.md): `inference/memory-efficient-inference/`
- [Implement NVIDIA Jetson inference optimization](contribution-issues/14-jetson-optimization.md): `inference/jetson-optimization/`
- [Implement cross-platform AI inference benchmarking](contribution-issues/15-cross-platform-inference.md): `benchmarks/cross-platform-inference/`

All five thematic milestones may progress simultaneously. No unfinished contribution
is a dependency; model pipelines own every stage and other types bring existing models.
