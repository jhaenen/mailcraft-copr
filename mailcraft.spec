%global app_id io.github.billsecond.mailcraft

# Repackages upstream's prebuilt Linux binaries (from its release CI), unmodified. They are
# already stripped and carry no debug info, so there is no debuginfo package.
%global debug_package %{nil}
%global __strip /bin/true

Name:           mailcraft
Version:        0.19.0
Release:        1%{?dist}
Summary:        Mail, calendar and contacts program in pure Rust

License:        MIT OR Apache-2.0
URL:            https://github.com/UCSLabs/mailcraft
# Both archives go into the SRPM; %%prep unpacks the one for the build architecture.
Source0:        %{url}/releases/download/v%{version}/%{name}-%{version}-linux-x86_64.tar.gz
Source1:        %{url}/releases/download/v%{version}/%{name}-%{version}-linux-aarch64.tar.gz

# Upstream only publishes Linux binaries for these architectures.
ExclusiveArch:  x86_64 aarch64

BuildRequires:  desktop-file-utils
BuildRequires:  appstream

# The binaries only link glibc (>= 2.35) and libgcc_s; windowing and the GPU are dlopen()ed at
# runtime, so list them by hand (same set as upstream's own RPM).
Requires:       libxkbcommon.so.0()(64bit)
Requires:       libxkbcommon-x11.so.0()(64bit)
Requires:       libwayland-client.so.0()(64bit)
Requires:       libX11.so.6()(64bit)
Requires:       libXcursor.so.1()(64bit)
Requires:       libXi.so.6()(64bit)
Requires:       libXrandr.so.2()(64bit)
Requires:       (libvulkan.so.1()(64bit) or libEGL.so.1()(64bit))
Recommends:     mesa-vulkan-drivers
Recommends:     xdg-desktop-portal
Recommends:     xdg-utils

%description
MailCraft is an open-source mail, calendar and contacts program for Microsoft 365,
Outlook.com and IMAP, written in pure Rust. It includes the mailcraft-cli command-line tool.

This is an unofficial package, not made or endorsed by UCS Labs.

%prep
%ifarch x86_64
%setup -q -T -b 0 -n %{name}-%{version}-linux-x86_64
%endif
%ifarch aarch64
%setup -q -T -b 1 -n %{name}-%{version}-linux-aarch64
%endif

%build
# Nothing to build: the binaries are upstream's.

%install
install -Dm755 -t %{buildroot}%{_bindir} bin/mailcraft bin/mailcraft-cli
install -Dm644 -t %{buildroot}%{_datadir}/applications share/applications/%{app_id}.desktop
install -Dm644 -t %{buildroot}%{_datadir}/mime/packages share/mime/packages/%{app_id}.xml
install -Dm644 -t %{buildroot}%{_metainfodir} share/metainfo/%{app_id}.metainfo.xml

for s in 16 24 32 48 64 128 256 512; do
  install -Dm644 -t %{buildroot}%{_datadir}/icons/hicolor/${s}x${s}/apps \
    share/icons/hicolor/${s}x${s}/apps/%{app_id}.png
done
install -Dm644 -t %{buildroot}%{_datadir}/icons/hicolor/scalable/apps \
  share/icons/hicolor/scalable/apps/%{app_id}.svg

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{app_id}.desktop
appstreamcli validate --no-net --explain %{buildroot}%{_metainfodir}/%{app_id}.metainfo.xml
%{buildroot}%{_bindir}/mailcraft-cli --version

%files
%license share/doc/mailcraft/LICENSE-MIT share/doc/mailcraft/LICENSE-APACHE
%license share/doc/mailcraft/LICENSE-en_US-dictionary.txt share/doc/mailcraft/NOTICE
%doc share/doc/mailcraft/README.md
%{_bindir}/mailcraft
%{_bindir}/mailcraft-cli
%{_datadir}/applications/%{app_id}.desktop
%{_datadir}/mime/packages/%{app_id}.xml
%{_metainfodir}/%{app_id}.metainfo.xml
%{_datadir}/icons/hicolor/*/apps/%{app_id}.*

%changelog
* Thu Dec 24 2026 MailCraft COPR bot <jasper@haenenweb.nl> - 0.19.0-1
- Update to 0.19.0

* Wed Dec 16 2026 blackhawk <jasper@haenenweb.nl> - 0.18.0-1
- Initial package
