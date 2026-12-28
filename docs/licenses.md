# Dependency licenses

The initial workspace depends only on packages that ship with the Flutter
SDK. Versions are pinned by `environment/app/pubspec.lock`.

| Package | Version | Source | License |
| --- | --- | --- | --- |
| flutter (SDK) | 3.27.3 | github.com/flutter/flutter | BSD-3-Clause |
| flutter_test (SDK) | 3.27.3 | github.com/flutter/flutter | BSD-3-Clause |
| dart (SDK) | 3.6.1 | github.com/dart-lang/sdk | BSD-3-Clause |
| material_color_utilities | transitive (SDK-pinned) | pub.dev | Apache-2.0 |
| meta | transitive (SDK-pinned) | pub.dev | BSD-3-Clause |
| collection | transitive (SDK-pinned) | pub.dev | MIT |
| vector_math | transitive (SDK-pinned) | pub.dev | BSD-3-Clause |
| test_api | transitive (SDK-pinned) | pub.dev | BSD-3-Clause |
| matcher | transitive (SDK-pinned) | pub.dev | BSD-3-Clause |

All transitive licenses are permissive (BSD/MIT/Apache-2.0) and permit use,
modification and redistribution, including for AI training and evaluation, as
long as the license notices are retained.

No paid, proprietary, or non-commercial-only content is used. No assets under
`environment/app` are copied from a third party.

The docker base image `ghcr.io/cirruslabs/flutter:3.27.3` is a community image
of the Flutter SDK; the SDK license (BSD-3-Clause) applies.
