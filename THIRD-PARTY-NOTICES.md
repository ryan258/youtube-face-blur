# Third-party notices

Thumbnail Face Blur includes a browser distribution of face-api.js and pretrained weights. The upstream notices and license terms for the distributed components appear below. Thumbnail Face Blur's own source is covered by the repository [MIT License](LICENSE).

## face-api.js and model weights

face-api.js 0.22.2 is copyright © 2018 Vincent Mühler and distributed under the [MIT license](licenses/face-api-MIT.txt). The local browser bundle was reformatted from the [official minified distribution](https://github.com/justadudewhohacks/face-api.js/blob/8609b25a15f417398a4d2b95dc91985cd1e0c0c3/dist/face-api.min.js). A comparison of parsed JavaScript trees verified that the reformatted file preserves the original syntax tree. The upstream Git blob is `93ca07ec67cccef74d80e67aad293252a2ee0388`. [Release 0.22.2](https://github.com/justadudewhohacks/face-api.js/releases/tag/0.22.2)

The [Tiny Face Detector files](https://github.com/justadudewhohacks/face-api.js/tree/8609b25a15f417398a4d2b95dc91985cd1e0c0c3/weights) come from the same upstream release tree under its MIT license. The release documents the Tiny Face Detector as a compact model trained on a custom set of about 14,000 images labeled with bounding boxes. The upstream release tree provides no separate license alongside the weights. [Upstream model documentation](https://github.com/justadudewhohacks/face-api.js/blob/0.22.2/README.md#tiny-face-detector)

| Local model file | Matching upstream Git blob |
| --- | --- |
| `models/tiny_face_detector_model-shard1` | `a3f113a54220f9bda6b5e9a805fa657a13a0cd21` |
| `models/tiny_face_detector_model-weights_manifest.json` | `7d3b222d04af27b6238f07b631e7c8c5f470b81f` |
| `models/face_landmark_68_model-shard1` (unused in Thumbnail Face Blur) | `fcaca474f001923870e24940a926d9f01b4ac9e9` |
| `models/face_landmark_68_model-weights_manifest.json` (unused in Thumbnail Face Blur) | `0fe27075f26c5ca65afa82254f01d85ff4fd6511` |

## Dependencies included in the browser distribution

The [upstream lockfile](https://github.com/justadudewhohacks/face-api.js/blob/0.22.2/package-lock.json) records these dependencies. The browser bundle includes TensorFlow.js Core, TypeScript runtime helpers, and Seedrandom.

- **TensorFlow.js Core 1.7.0.** Copyright 2020 Google LLC. All Rights Reserved. Distributed under [Apache License 2.0](licenses/tfjs-core-Apache-2.0.txt). The attribution is present in the upstream unminified bundle. [TensorFlow.js source](https://github.com/tensorflow/tfjs/tree/tfjs-v1.7.0/tfjs-core)
- **tslib 1.11.1.** Copyright © Microsoft Corporation. This release is distributed under [Apache License 2.0](licenses/tslib-Apache-2.0.txt). Its [copyright notice](licenses/tslib-CopyrightNotice.txt) is reproduced from the release. [tslib source](https://github.com/microsoft/tslib/tree/1.11.1)
- **Seedrandom 2.4.3.** Copyright 2014 David Bau. Distributed under the [MIT license](licenses/seedrandom-MIT.txt). Its Alea implementation includes a [separate MIT attribution](licenses/seedrandom-Alea-MIT.txt) for the original work by Johannes Baagøe. [Seedrandom source](https://github.com/davidbau/seedrandom/tree/2.4.3)
