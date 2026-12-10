# Releasing Wick-translate

This repository is an independent fork of Lanntern/Wick. Release artifacts must use Wick-translate's own name,
identifiers, repository URLs and source bundle. Do not reuse the original Wick Scoop, WinGet or Homebrew package
identifiers or publish an update feed under the original maintainer's account.

## Before a release

1. Update \`__version__\` in \`wick/__init__.py\`.
2. Add release notes in \`docs/releases/vX.Y.Z.md\`. Label the changes as Wick-translate changes, not as an
   official Wick release.
3. Run the checks listed in [CONTRIBUTING.md](../CONTRIBUTING.md), then open a pull request to \`main\`.
4. Confirm that Linux, Windows, Windows GUI, lint and macOS checks pass. Verify that the Windows installer installs
   and uninstalls cleanly, and that it only removes Wick-translate's registry keys and data.

## Building and publishing

After the change is merged to \`main\`:

1. Create and push a version tag, for example \`git tag v1.0.0 && git push origin v1.0.0\`.
2. The **Test and build** workflow builds the Windows portable app, Windows installer and MCP package. The macOS
   job builds the Apple-silicon app when a Mac runner is available.
3. Review the generated draft release and its checksums. Confirm that the source tag and corresponding source
   for bundled GPL/LGPL components are available before publishing.
4. Publish the release only after verifying the artifacts on clean Windows and macOS systems.

Windows artifacts are named \`Wick-translate-windows.zip\`, \`Wick-translate-setup.exe\` and
\`Wick-translate.mcpb\`. The macOS disk image is \`Wick-translate-macos-arm64.dmg\` when its build succeeds.

## Package managers

Scoop, WinGet and Homebrew feeds are intentionally not published yet. The fork does not currently have independent
package identifiers, manifests or package-manager update infrastructure. Until those exist and are tested,
install only from this repository's own releases or build from source.
