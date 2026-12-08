# Changelog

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
