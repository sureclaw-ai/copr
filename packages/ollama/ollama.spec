%global debug_package %{nil}
%global __provides_exclude_from ^%{_prefix}/lib/ollama/.*$
%global __requires_exclude_from ^%{_prefix}/lib/ollama/.*$

Name:           ollama
Version:        0.40.26
Release:        1%{?dist}
Summary:        Local LLM runner and API server

License:        MIT
URL:            https://github.com/ollama/ollama
Source0:        %{name}-%{version}-x86_64.tar.zst
Source1:        %{name}-%{version}-aarch64.tar.zst
Source2:        %{name}-%{version}-docs.tar.gz

BuildRequires:  zstd
ExclusiveArch:  aarch64 x86_64

%description
Ollama runs large language models locally and exposes a command-line interface
and local API server.

%prep
%setup -q -T -c -n %{name}-%{version}
tar -xzf %{SOURCE2}
%ifarch x86_64
tar --zstd -xf %{SOURCE0}
%endif
%ifarch aarch64
tar --zstd -xf %{SOURCE1}
%endif

%install
install -Dpm0755 bin/ollama %{buildroot}%{_bindir}/ollama
install -d %{buildroot}%{_prefix}/lib
cp -a lib/ollama %{buildroot}%{_prefix}/lib/
# Upstream binaries can include "$ORIGIN:/build/llama-server-cpu/bin:".
# Terminate the dynamic-string entry after "$ORIGIN" so check-rpaths only sees
# the valid sibling-library lookup path.
find %{buildroot}%{_prefix}/lib/ollama -type f -name '*.so' -exec sh -c '
for file; do
  offsets="$(LC_ALL=C grep -aobF ":/build/llama-server-cpu/bin:" "$file" 2>/dev/null | cut -d: -f1 || true)"
  for offset in $offsets; do
    printf "\000" | dd of="$file" bs=1 seek="$offset" count=1 conv=notrunc status=none
  done
done
' sh {} +

%check
%{buildroot}%{_bindir}/ollama --version >/dev/null

%files
%license LICENSE
%doc README.md
%{_bindir}/ollama
%{_prefix}/lib/ollama/

%changelog
* Fri Dec 25 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.26-1
- Update to v0.40.26

* Sun Dec 20 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.25-1
- Update to v0.40.25

* Sat Dec 19 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.24-1
- Update to v0.40.24

* Thu Dec 17 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.23-1
- Update to v0.40.23

* Sat Dec 12 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.22-1
- Update to v0.40.22

* Sat Dec 05 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.21-1
- Update to v0.40.21

* Sat Nov 28 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.19-1
- Update to v0.40.19

* Tue Nov 24 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.18-1
- Update to v0.40.18

* Sat Nov 21 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.17-1
- Update to v0.40.17

* Tue Nov 10 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.16-1
- Update to v0.40.16

* Fri Nov 06 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.15-1
- Update to v0.40.15

* Wed Nov 04 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.14-1
- Update to v0.40.14

* Thu Oct 29 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.13-1
- Update to v0.40.13

* Wed Oct 28 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.12-1
- Update to v0.40.12

* Sun Oct 25 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.11-1
- Update to v0.40.11

* Sat Oct 24 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.10-1
- Update to v0.40.10

* Fri Oct 23 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.9-1
- Update to v0.40.9

* Thu Oct 22 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.8-1
- Update to v0.40.8

* Wed Oct 21 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.7-1
- Update to v0.40.7

* Sun Oct 18 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.6-1
- Update to v0.40.6

* Fri Oct 16 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.5-1
- Update to v0.40.5

* Wed Oct 14 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.4-1
- Update to v0.40.4

* Mon Oct 12 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.3-1
- Update to v0.40.3

* Fri Oct 09 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.2-1
- Update to v0.40.2

* Thu Oct 08 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.1-1
- Update to v0.40.1

* Wed Oct 07 2026 Codex Automation <noreply@users.noreply.github.com> - 0.40.0-1
- Update to v0.40.0

* Sat Oct 03 2026 Codex Automation <noreply@users.noreply.github.com> - 0.35.1-1
- Update to v0.35.1

* Wed Sep 30 2026 Codex Automation <noreply@users.noreply.github.com> - 0.35.0-1
- Update to v0.35.0

* Thu Sep 24 2026 Codex Automation <noreply@users.noreply.github.com> - 0.34.4-1
- Update to v0.34.4

* Wed Sep 23 2026 Codex Automation <noreply@users.noreply.github.com> - 0.34.3-1
- Update to v0.34.3

* Fri Sep 18 2026 Codex Automation <noreply@users.noreply.github.com> - 0.34.2-1
- Update to v0.34.2

* Wed Sep 16 2026 Codex Automation <noreply@users.noreply.github.com> - 0.34.1-1
- Update to v0.34.1

* Fri Sep 11 2026 Codex Automation <noreply@users.noreply.github.com> - 0.34.0-1
- Update to v0.34.0

* Fri Sep 04 2026 Codex Automation <noreply@users.noreply.github.com> - 0.33.3-1
- Update to v0.33.3

* Sat Aug 29 2026 Codex Automation <noreply@users.noreply.github.com> - 0.33.2-1
- Update to v0.33.2

* Fri Aug 28 2026 Codex Automation <noreply@users.noreply.github.com> - 0.33.1-1
- Update to v0.33.1

* Fri Aug 21 2026 Codex Automation <noreply@users.noreply.github.com> - 0.32.15-1
- Update to v0.32.15

* Mon Aug 17 2026 Codex Automation <noreply@users.noreply.github.com> - 0.32.14-1
- Update to v0.32.14

* Sat Aug 15 2026 Codex Automation <noreply@users.noreply.github.com> - 0.32.13-1
- Update to v0.32.13

* Wed Aug 12 2026 Codex Automation <noreply@users.noreply.github.com> - 0.32.9-1
- Update to v0.32.9

* Tue Aug 11 2026 Codex Automation <noreply@users.noreply.github.com> - 0.32.7-1
- Update to v0.32.7

* Thu Aug 06 2026 Codex Automation <noreply@users.noreply.github.com> - 0.32.6-1
- Update to v0.32.6

* Tue Jul 28 2026 Codex Automation <noreply@users.noreply.github.com> - 0.32.5-1
- Update to v0.32.5

* Sun Jul 26 2026 Codex Automation <noreply@users.noreply.github.com> - 0.32.4-1
- Update to v0.32.4

* Fri Jul 24 2026 Codex Automation <noreply@users.noreply.github.com> - 0.32.3-1
- Update to v0.32.3

* Fri Jul 17 2026 Codex Automation <noreply@users.noreply.github.com> - 0.32.1-1
- Update to v0.32.1

* Tue Jul 14 2026 Codex Automation <noreply@users.noreply.github.com> - 0.32.0-1
- Update to v0.32.0

* Thu Jul 09 2026 Codex Automation <noreply@users.noreply.github.com> - 0.31.2-1
- Update to v0.31.2

* Wed Jul 01 2026 Codex Automation <noreply@users.noreply.github.com> - 0.31.1-1
- Update to v0.31.1

* Sat Jun 27 2026 Codex Automation <noreply@users.noreply.github.com> - 0.30.11-1
- Update to v0.30.11

* Thu Jun 18 2026 Codex Automation <noreply@users.noreply.github.com> - 0.30.10-1
- Update to v0.30.10

* Wed Jun 17 2026 Codex Automation <noreply@users.noreply.github.com> - 0.30.9-1
- Update to v0.30.9

* Fri Jun 12 2026 Codex Automation <noreply@users.noreply.github.com> - 0.30.8-1
- Update to v0.30.8

* Thu Jun 11 2026 matt haigh <matthaigh27@gmail.com> - 0.30.7-2
- Rebuild to recover failed Copr repository generation on fedora-rawhide-aarch64

* Tue Jun 09 2026 Codex Automation <noreply@users.noreply.github.com> - 0.30.7-1
- Update to v0.30.7

* Sat Jun 06 2026 Codex Automation <noreply@users.noreply.github.com> - 0.30.6-1
- Update to v0.30.6

* Fri Jun 05 2026 Codex Automation <noreply@users.noreply.github.com> - 0.30.5-1
- Update to v0.30.5

* Thu Jun 04 2026 Codex Automation <noreply@users.noreply.github.com> - 0.30.4-1
- Update to v0.30.4

* Thu Jun 04 2026 Codex Automation <noreply@users.noreply.github.com> - 0.30.2-2
- Normalize bundled shared-library RUNPATHs

* Wed Jun 03 2026 Codex Automation <noreply@users.noreply.github.com> - 0.30.2-1
- Update to v0.30.2

* Tue Jun 02 2026 Codex Automation <noreply@users.noreply.github.com> - 0.30.0-1
- Update to v0.30.0

* Fri May 15 2026 Codex Automation <noreply@users.noreply.github.com> - 0.24.0-1
- Update to v0.24.0

* Thu May 14 2026 Codex Automation <noreply@users.noreply.github.com> - 0.23.4-1
- Update to v0.23.4

* Wed May 13 2026 Codex Automation <noreply@users.noreply.github.com> - 0.23.3-1
- Update to v0.23.3

* Fri May 08 2026 Codex Automation <noreply@users.noreply.github.com> - 0.23.2-1
- Update to v0.23.2

* Wed May 06 2026 Codex Automation <noreply@users.noreply.github.com> - 0.23.1-1
- Update to v0.23.1

* Sun May 03 2026 Codex Automation <noreply@users.noreply.github.com> - 0.23.0-1
- Update to v0.23.0

* Thu Apr 30 2026 Codex Automation <noreply@users.noreply.github.com> - 0.22.1-1
- Update to v0.22.1

* Wed Apr 29 2026 Codex Automation <noreply@users.noreply.github.com> - 0.22.0-1
- Update to v0.22.0

* Fri Apr 24 2026 Codex Automation <noreply@users.noreply.github.com> - 0.21.2-1
- Update to v0.21.2

* Wed Apr 22 2026 Codex Automation <noreply@users.noreply.github.com> - 0.21.1-1
- Update to v0.21.1

* Fri Apr 17 2026 Codex Automation <noreply@users.noreply.github.com> - 0.21.0-1
- Update to v0.21.0

* Tue Apr 14 2026 Codex Automation <noreply@users.noreply.github.com> - 0.20.7-1
- Update to v0.20.7

* Mon Apr 13 2026 Codex Automation <noreply@users.noreply.github.com> - 0.20.6-1
- Update to v0.20.6

* Sun Apr 12 2026 Codex Automation <noreply@users.noreply.github.com> - 0.20.5-1
- Initial COPR packaging for Ollama
