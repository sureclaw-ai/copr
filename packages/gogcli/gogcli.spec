%global debug_package %{nil}

Name:           gogcli
Version:        0.52.0
Release:        2%{?dist}
Summary:        Google Workspace CLI for the terminal

License:        MIT
URL:            https://github.com/openclaw/gogcli
Source0:        %{name}-%{version}.tar.gz
Source1:        %{name}-%{version}-vendor.tar.gz

# Copr builds a single SRPM on Fedora and rebuilds it unchanged on every target
# chroot, so the BuildRequires baked into the SRPM header is evaluated once, in
# the Fedora srpm-builder, where 0%%{?suse_version} is 0. A %%if 0%%{?suse_version}
# conditional therefore never selects the openSUSE branch at chroot build time.
# Use a distro-agnostic boolean dependency instead: Fedora/EL/Azure Linux ship a
# "golang" package (which also provides the "go" capability), while openSUSE
# ships versioned "go" packages that provide "go" but not "golang".
BuildRequires:  (golang >= 1.26 or go >= 1.26)
ExclusiveArch:  aarch64 x86_64

%description
gogcli is a script-friendly CLI for Gmail, Calendar, Drive, Contacts, and
other Google Workspace services.

%prep
%autosetup -n %{name}-%{version} -a1

%build
export CGO_ENABLED=0
# Azure Linux ships the Microsoft build of Go, which defaults to
# GOEXPERIMENT=systemcrypto. That crypto backend requires CGO on Linux and
# breaks our CGO_ENABLED=0 build, so opt out. Harmless on upstream Go (Fedora),
# which ignores this Microsoft-specific variable.
export MS_GO_NOSYSTEMCRYPTO=1
export GOFLAGS="-mod=vendor -trimpath"
VERSION="v%{version}"
COMMIT="$(tr -d '\n' < .copr-commit)"
DATE="$(tr -d '\n' < .copr-date)"
go build \
    -ldflags "\
        -X github.com/steipete/gogcli/internal/cmd.version=${VERSION} \
        -X github.com/steipete/gogcli/internal/cmd.commit=${COMMIT} \
        -X github.com/steipete/gogcli/internal/cmd.date=${DATE}" \
    -o gog \
    ./cmd/gog

%install
install -Dpm0755 gog %{buildroot}%{_bindir}/gog

%check
%{buildroot}%{_bindir}/gog version >/dev/null

%files
%license LICENSE
%doc README.md
%{_bindir}/gog

%changelog
* Fri Dec 25 2026 Codex Automation <noreply@users.noreply.github.com> - 0.52.0-2
- Fix openSUSE Leap 16.0 build: use a distro-agnostic boolean BuildRequires
  "(golang >= 1.26 or go >= 1.26)". The previous %%if 0%%{?suse_version}
  conditional was evaluated in the Fedora srpm-builder, freezing "golang >= 1.26"
  into the SRPM header that every chroot reuses, which openSUSE cannot satisfy.

* Fri Dec 25 2026 Codex Automation <noreply@users.noreply.github.com> - 0.52.0-1
- Update to v0.52.0

* Wed Dec 23 2026 Codex Automation <noreply@users.noreply.github.com> - 0.50.1-1
- Update to v0.50.1

* Mon Dec 21 2026 Codex Automation <noreply@users.noreply.github.com> - 0.50.0-1
- Update to v0.50.0

* Wed Dec 16 2026 Codex Automation <noreply@users.noreply.github.com> - 0.49.0-2
- Require Go >= 1.26 and use the distro-appropriate package name on openSUSE
  Leap 16.0, whose "go" packages do not provide a versioned "golang" capability

* Thu Dec 10 2026 Codex Automation <noreply@users.noreply.github.com> - 0.49.0-1
- Update to v0.49.0

* Sun Dec 06 2026 Codex Automation <noreply@users.noreply.github.com> - 0.48.3-1
- Update to v0.48.3

* Sun Nov 29 2026 Codex Automation <noreply@users.noreply.github.com> - 0.48.2-1
- Update to v0.48.2

* Tue Nov 17 2026 Codex Automation <noreply@users.noreply.github.com> - 0.48.1-1
- Update to v0.48.1

* Fri Nov 06 2026 Codex Automation <noreply@users.noreply.github.com> - 0.48.0-1
- Update to v0.48.0

* Tue Oct 27 2026 Codex Automation <noreply@users.noreply.github.com> - 0.47.1-1
- Update to v0.47.1

* Sat Oct 24 2026 Codex Automation <noreply@users.noreply.github.com> - 0.47.0-1
- Update to v0.47.0

* Thu Oct 22 2026 Codex Automation <noreply@users.noreply.github.com> - 0.46.0-1
- Update to v0.46.0

* Fri Oct 16 2026 Codex Automation <noreply@users.noreply.github.com> - 0.45.0-1
- Update to v0.45.0

* Mon Oct 12 2026 Codex Automation <noreply@users.noreply.github.com> - 0.44.0-1
- Update to v0.44.0

* Thu Oct 01 2026 Codex Automation <noreply@users.noreply.github.com> - 0.43.0-1
- Update to v0.43.0

* Sat Sep 26 2026 Codex Automation <noreply@users.noreply.github.com> - 0.42.0-1
- Update to v0.42.0

* Wed Sep 23 2026 Codex Automation <noreply@users.noreply.github.com> - 0.41.0-1
- Update to v0.41.0

* Sat Sep 12 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.0-1
- Update to v0.40.0

* Sun Sep 06 2026 Codex Automation <noreply@users.noreply.github.com> - 0.39.1-1
- Update to v0.39.1

* Fri Sep 04 2026 Codex Automation <noreply@users.noreply.github.com> - 0.39.0-1
- Update to v0.39.0

* Thu Sep 03 2026 Codex Automation <noreply@users.noreply.github.com> - 0.38.3-1
- Update to v0.38.3

* Fri Aug 28 2026 Codex Automation <noreply@users.noreply.github.com> - 0.38.1-1
- Update to v0.38.1

* Wed Aug 26 2026 Codex Automation <noreply@users.noreply.github.com> - 0.38.0-1
- Update to v0.38.0

* Sat Aug 15 2026 Codex Automation <noreply@users.noreply.github.com> - 0.37.0-1
- Update to v0.37.0

* Fri Aug 14 2026 Codex Automation <noreply@users.noreply.github.com> - 0.36.0-1
- Update to v0.36.0

* Mon Aug 10 2026 Codex Automation <noreply@users.noreply.github.com> - 0.35.0-1
- Update to v0.35.0

* Mon Aug 03 2026 Codex Automation <noreply@users.noreply.github.com> - 0.34.2-1
- Update to v0.34.2

* Fri Jul 17 2026 Codex Automation <noreply@users.noreply.github.com> - 0.34.1-1
- Update to v0.34.1

* Sun Jul 12 2026 Codex Automation <noreply@users.noreply.github.com> - 0.34.0-1
- Update to v0.34.0

* Tue Jul 07 2026 Codex Automation <noreply@users.noreply.github.com> - 0.33.0-1
- Update to v0.33.0

* Sat Jul 04 2026 Codex Automation <noreply@users.noreply.github.com> - 0.32.0-1
- Update to v0.32.0

* Sat Jun 27 2026 Codex Automation <noreply@users.noreply.github.com> - 0.31.1-1
- Update to v0.31.1

* Thu Jun 25 2026 Codex Automation <noreply@users.noreply.github.com> - 0.31.0-1
- Update to v0.31.0

* Mon Jun 22 2026 Codex Automation <noreply@users.noreply.github.com> - 0.30.0-1
- Update to v0.30.0

* Sat Jun 20 2026 Codex Automation <noreply@users.noreply.github.com> - 0.29.0-1
- Update to v0.29.0

* Tue Jun 16 2026 Codex Automation <noreply@users.noreply.github.com> - 0.28.0-1
- Update to v0.28.0

* Mon Jun 15 2026 Codex Automation <noreply@users.noreply.github.com> - 0.27.0-1
- Update to v0.27.0

* Sun Jun 14 2026 Codex Automation <noreply@users.noreply.github.com> - 0.26.0-1
- Update to v0.26.0

* Fri Jun 12 2026 Codex Automation <noreply@users.noreply.github.com> - 0.25.0-1
- Update to v0.25.0

* Fri Jun 12 2026 Codex Automation <noreply@users.noreply.github.com> - 0.24.0-1
- Update to v0.24.0

* Tue Jun 09 2026 Codex Automation <noreply@users.noreply.github.com> - 0.23.0-1
- Update to v0.23.0

* Mon Jun 08 2026 Codex Automation <noreply@users.noreply.github.com> - 0.22.0-1
- Update to v0.22.0

* Tue Jun 02 2026 Codex Automation <noreply@users.noreply.github.com> - 0.21.0-1
- Update to v0.21.0

* Sun May 31 2026 Codex Automation <noreply@users.noreply.github.com> - 0.20.0-1
- Update to v0.20.0

* Fri May 29 2026 matt haigh <matthaigh27@gmail.com> - 0.19.0-2
- Opt out of Microsoft Go's systemcrypto GOEXPERIMENT (MS_GO_NOSYSTEMCRYPTO=1)
  so the CGO_ENABLED=0 build succeeds on Azure Linux

* Sat May 23 2026 Codex Automation <noreply@users.noreply.github.com> - 0.19.0-1
- Update to v0.19.0

* Fri May 22 2026 Codex Automation <noreply@users.noreply.github.com> - 0.18.0-1
- Update to v0.18.0

* Sat May 16 2026 Codex Automation <noreply@users.noreply.github.com> - 0.17.0-1
- Update to v0.17.0

* Mon May 11 2026 Codex Automation <noreply@users.noreply.github.com> - 0.16.0-1
- Update to v0.16.0

* Wed May 06 2026 Codex Automation <noreply@users.noreply.github.com> - 0.15.0-1
- Update to v0.15.0

* Tue Apr 28 2026 Codex Automation <noreply@users.noreply.github.com> - 0.14.0-1
- Update to v0.14.0

* Tue Apr 21 2026 Codex Automation <noreply@users.noreply.github.com> - 0.13.0-1
- Update to v0.13.0

* Tue Apr 07 2026 Codex Automation <noreply@users.noreply.github.com> - 0.12.0-1
- Initial COPR packaging for gogcli
