# Changelog

## [0.7.1](https://github.com/kisscool-fr/pysteg/compare/v0.7.0...v0.7.1) (2027-01-02)


### Bug Fixes

* **security:** address security review findings ([#143](https://github.com/kisscool-fr/pysteg/issues/143)) ([4b2ce6e](https://github.com/kisscool-fr/pysteg/commit/4b2ce6e4cbb590cbfd4f717a4684aa1561a4c829))


### Performance Improvements

* **size:** reduce build size by 60% ([e0816f1](https://github.com/kisscool-fr/pysteg/commit/e0816f1ce9ae74f71c3b89dfb18e070f57d8e0c5))

## [0.7.0](https://github.com/kisscool-fr/pysteg/compare/v0.6.0...v0.7.0) (2026-12-10)


### Features

* **design:** rework the main window around an image-first flow ([#118](https://github.com/kisscool-fr/pysteg/issues/118)) ([7665cac](https://github.com/kisscool-fr/pysteg/commit/7665cac79bbc7f9c6c7f67fb9f552a24cfe09660))
* **security:** add zizmor to enhance gh actions security ([#137](https://github.com/kisscool-fr/pysteg/issues/137)) ([e05faa1](https://github.com/kisscool-fr/pysteg/commit/e05faa13a0fdb638538e373b3ef5ceb389b052f2))

## [0.6.0](https://github.com/kisscool-fr/pysteg/compare/v0.5.1...v0.6.0) (2026-12-08)


### Features

* **release:** automate releases with release-please ([#124](https://github.com/kisscool-fr/pysteg/issues/124)) ([53660ef](https://github.com/kisscool-fr/pysteg/commit/53660efffbb09906d3cfdd484297720aa05214cf))


### Bug Fixes

* **dependencies:** exclude PyQt6 6.12.1 ([c7be75b](https://github.com/kisscool-fr/pysteg/commit/c7be75bc335a33d4f071ae5fa1b5f1aa038f5011))
* **dependencies:** exclude PyQt6 6.12.1 ([#134](https://github.com/kisscool-fr/pysteg/issues/134)) ([440f214](https://github.com/kisscool-fr/pysteg/commit/440f214ef52d9fc1c238e2b6a8f9a89f7395ef36))

## [0.5.1](https://github.com/kisscool-fr/pysteg/compare/v0.5.0...v0.5.1) (2026-10-27)


### Features

* **github:** refactor GitHub Actions ([#117](https://github.com/kisscool-fr/pysteg/issues/117))

## [0.5.0](https://github.com/kisscool-fr/pysteg/compare/v0.4.0...v0.5.0) (2026-10-27)


### Features

* **build:** package standalone binaries for Windows, macOS and Linux ([#80](https://github.com/kisscool-fr/pysteg/issues/80))


### Bug Fixes

* **icon:** fix logo icon size ([#104](https://github.com/kisscool-fr/pysteg/issues/104))
* **security:** bump pillow ([#115](https://github.com/kisscool-fr/pysteg/issues/115))

## [0.4.0](https://github.com/kisscool-fr/pysteg/compare/v0.3.0...v0.4.0) (2026-06-17)


### Features

* **output:** add output filename field ([#58](https://github.com/kisscool-fr/pysteg/issues/58))


### Bug Fixes

* **app:** fix app icon ([#60](https://github.com/kisscool-fr/pysteg/issues/60))
* **stegano:** convert input images to RGB to avoid crashes ([#63](https://github.com/kisscool-fr/pysteg/issues/63))


### Code Refactoring

* **mode:** rename modes to HIDE and REVEAL ([#59](https://github.com/kisscool-fr/pysteg/issues/59))

## [0.3.0](https://github.com/kisscool-fr/pysteg/compare/v0.2.1...v0.3.0) (2026-06-10)


### Features

* **crypto:** migrate key derivation from PBKDF2 to Argon2 ([#52](https://github.com/kisscool-fr/pysteg/issues/52))


### Bug Fixes

* **performance:** address a few performance issues ([#56](https://github.com/kisscool-fr/pysteg/issues/56))
* **quality:** address code quality issues ([#57](https://github.com/kisscool-fr/pysteg/issues/57))
* **security:** fix several security issues ([#55](https://github.com/kisscool-fr/pysteg/issues/55))
* **ui:** correctly reset the text field when changing mode ([#53](https://github.com/kisscool-fr/pysteg/issues/53))

## [0.2.1](https://github.com/kisscool-fr/pysteg/compare/v0.2.0...v0.2.1) (2026-06-10)


### Bug Fixes

* **gh-actions:** fix Python setup ([#51](https://github.com/kisscool-fr/pysteg/issues/51))

## 0.2.0 (2026-06-10)


### Features

* **images:** support JPEG, TIFF, BMP and more image formats, with improved hiding techniques
* **no-secret:** add an optional checkbox to hide a message without a secret


### Bug Fixes

* **exception:** handle some runtime exceptions
* **mode:** apply the selected mode correctly
* **reveal:** correctly handle the NoHiddenText error ([#11](https://github.com/kisscool-fr/pysteg/issues/11))


### Code Refactoring

* **security:** upgrade encryption to AES-GCM
