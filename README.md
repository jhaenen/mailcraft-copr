# MailCraft for Fedora (COPR)

[![COPR build status](https://copr.fedorainfracloud.org/coprs/blackhawk/MailCraft/package/mailcraft/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/blackhawk/MailCraft/package/mailcraft/)

Unofficial Fedora packages of [MailCraft](https://github.com/UCSLabs/mailcraft), built in
[blackhawk/MailCraft](https://copr.fedorainfracloud.org/coprs/blackhawk/MailCraft/).

```sh
sudo dnf copr enable blackhawk/MailCraft
sudo dnf install mailcraft
```

This package is not made or endorsed by UCS Labs. "MailCraft" and the UCS Labs name and logos
are trademarks of UCS Care Group Limited. Report packaging problems here, and problems with
MailCraft itself [upstream](https://github.com/UCSLabs/mailcraft/issues).

## How it updates

- `.github/workflows/update.yml` runs daily. When upstream has a newer release it bumps
  `mailcraft.spec` and pushes; the push triggers a COPR rebuild through the GitHub webhook.
- The same workflow fails (and GitHub emails) while the latest COPR build is failed.
- COPR builds the SRPM with `.copr/Makefile` (make_srpm method).

## What is in the package

Upstream's own Linux release archives (`mailcraft-<version>-linux-{x86_64,aarch64}.tar.gz`),
repackaged with the binaries unmodified, not compiled on COPR.
