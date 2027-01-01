%global debug_package %{nil}

Name:           wacli
Version:        0.31.0
Release:        2%{?dist}
Summary:        WhatsApp CLI for sync, search, and send

License:        MIT
URL:            https://github.com/openclaw/wacli
Source0:        %{name}-%{version}.tar.gz
Source1:        %{name}-%{version}-vendor.tar.gz

BuildRequires:  gcc
# openSUSE ships the Go toolchain as versioned "go" packages that do not
# provide a versioned "golang" capability, so select the right name per distro.
# The vendored go.mod requires Go 1.26 ("go mod tidy" raises the go directive to
# satisfy the module graph regardless of GO_VERSION_COMPAT), so require >= 1.26.
%if 0%{?suse_version}
BuildRequires:  go >= 1.26
%else
BuildRequires:  golang >= 1.26
%endif
ExclusiveArch:  aarch64 x86_64

%description
wacli is a command-line interface for WhatsApp built on top of the WhatsApp
Web protocol. It supports local message sync, offline search, and sending
messages from the terminal.

%prep
%autosetup -n %{name}-%{version} -a1

%build
export CGO_ENABLED=1
export CGO_CFLAGS="${CGO_CFLAGS:+${CGO_CFLAGS} }-Wno-error=missing-braces"
export GOFLAGS="-mod=vendor -trimpath"
export GOWORK=off
go build \
    -tags sqlite_fts5 \
    -ldflags "-X main.version=%{version}" \
    -o wacli \
    ./cmd/wacli

%install
install -Dpm0755 wacli %{buildroot}%{_bindir}/wacli

%check
%{buildroot}%{_bindir}/wacli --version >/dev/null

%files
%license LICENSE
%doc README.md
%{_bindir}/wacli

%changelog
* Sat Jan 02 2027 Claude Automation <noreply@anthropic.com> - 0.31.0-2
- Require Go >= 1.26 and use the distro-appropriate package name on openSUSE
  Leap 16.0, whose "go" packages do not provide a versioned "golang" capability
  (matches the gogcli fix); the vendored go.mod requires Go 1.26

* Fri Dec 25 2026 Codex Automation <noreply@users.noreply.github.com> - 0.31.0-1
- Update to v0.31.0

* Wed Dec 23 2026 Codex Automation <noreply@users.noreply.github.com> - 0.30.2-1
- Update to v0.30.2

* Mon Dec 21 2026 Codex Automation <noreply@users.noreply.github.com> - 0.29.0-1
- Update to v0.29.0

* Wed Dec 09 2026 Codex Automation <noreply@users.noreply.github.com> - 0.28.0-1
- Update to v0.28.0

* Sun Dec 06 2026 Codex Automation <noreply@users.noreply.github.com> - 0.27.0-1
- Update to v0.27.0

* Tue Nov 17 2026 Codex Automation <noreply@users.noreply.github.com> - 0.26.1-1
- Update to v0.26.1

* Fri Nov 06 2026 Codex Automation <noreply@users.noreply.github.com> - 0.26.0-1
- Update to v0.26.0

* Tue Oct 27 2026 Codex Automation <noreply@users.noreply.github.com> - 0.25.1-1
- Update to v0.25.1

* Sat Oct 24 2026 Codex Automation <noreply@users.noreply.github.com> - 0.25.0-1
- Update to v0.25.0

* Thu Oct 22 2026 Codex Automation <noreply@users.noreply.github.com> - 0.24.0-1
- Update to v0.24.0

* Fri Oct 16 2026 Codex Automation <noreply@users.noreply.github.com> - 0.22.0-1
- Update to v0.22.0

* Mon Oct 12 2026 Codex Automation <noreply@users.noreply.github.com> - 0.21.0-1
- Update to v0.21.0

* Thu Oct 01 2026 Codex Automation <noreply@users.noreply.github.com> - 0.20.0-1
- Update to v0.20.0

* Fri Sep 25 2026 Codex Automation <noreply@users.noreply.github.com> - 0.19.0-1
- Update to v0.19.0

* Wed Sep 23 2026 Codex Automation <noreply@users.noreply.github.com> - 0.18.3-1
- Update to v0.18.3

* Sat Sep 12 2026 Codex Automation <noreply@users.noreply.github.com> - 0.18.2-1
- Update to v0.18.2

* Tue Sep 08 2026 Codex Automation <noreply@users.noreply.github.com> - 0.18.1-1
- Update to v0.18.1

* Sun Sep 06 2026 Codex Automation <noreply@users.noreply.github.com> - 0.17.2-1
- Update to v0.17.2

* Sat Aug 15 2026 Codex Automation <noreply@users.noreply.github.com> - 0.17.1-1
- Update to v0.17.1

* Fri Aug 14 2026 Codex Automation <noreply@users.noreply.github.com> - 0.17.0-1
- Update to v0.17.0

* Thu Aug 06 2026 Codex Automation <noreply@users.noreply.github.com> - 0.16.0-1
- Update to v0.16.0

* Mon Aug 03 2026 Codex Automation <noreply@users.noreply.github.com> - 0.15.2-1
- Update to v0.15.2

* Fri Jul 24 2026 Codex Automation <noreply@users.noreply.github.com> - 0.15.0-1
- Update to v0.15.0

* Mon Jul 20 2026 Codex Automation <noreply@users.noreply.github.com> - 0.14.0-1
- Update to v0.14.0

* Sat Jul 18 2026 Codex Automation <noreply@users.noreply.github.com> - 0.13.0-1
- Update to v0.13.0

* Tue Jul 07 2026 Codex Automation <noreply@users.noreply.github.com> - 0.12.0-1
- Update to v0.12.0

* Fri Jul 03 2026 Codex Automation <noreply@users.noreply.github.com> - 0.11.2-1
- Update to v0.11.2

* Thu Jun 11 2026 Codex Automation <noreply@users.noreply.github.com> - 0.11.1-1
- Update to v0.11.1

* Sat May 23 2026 Codex Automation <noreply@users.noreply.github.com> - 0.11.0-1
- Update to v0.11.0

* Thu May 21 2026 Codex Automation <noreply@users.noreply.github.com> - 0.10.0-1
- Update to v0.10.0

* Mon May 18 2026 Codex Automation <noreply@users.noreply.github.com> - 0.9.2-1
- Update to v0.9.2

* Sat May 16 2026 Codex Automation <noreply@users.noreply.github.com> - 0.9.1-1
- Update to v0.9.1

* Fri May 08 2026 Codex Automation <noreply@users.noreply.github.com> - 0.8.1-1
- Update to v0.8.1

* Thu May 07 2026 Codex Automation <noreply@users.noreply.github.com> - 0.8.0-1
- Update to v0.8.0

* Thu Apr 16 2026 Codex Automation <noreply@users.noreply.github.com> - 0.6.0-1
- Initial COPR packaging for wacli
