%global debug_package %{nil}

Name:           opencode
Version:        2.7.0
Release:        1%{?dist}
Summary:        Open source AI coding agent for the terminal

License:        MIT
URL:            https://github.com/anomalyco/opencode
Source0:        %{name}-%{version}-x86_64.tar.gz
Source1:        %{name}-%{version}-aarch64.tar.gz
Source2:        %{name}-%{version}-docs.tar.gz

ExclusiveArch:  aarch64 x86_64

%description
OpenCode is an open source AI coding agent for the terminal.

%prep
%setup -q -T -c -n %{name}-%{version}
tar -xzf %{SOURCE2}
%ifarch x86_64
tar -xzf %{SOURCE0}
%endif
%ifarch aarch64
tar -xzf %{SOURCE1}
%endif

%install
install -Dpm0755 opencode %{buildroot}%{_bindir}/opencode

%check
%{buildroot}%{_bindir}/opencode --version >/dev/null

%files
%license LICENSE
%doc README.md
%{_bindir}/opencode

%changelog
* Wed Dec 30 2026 Codex Automation <noreply@users.noreply.github.com> - 2.7.0-1
- Update to v2.7.0

* Wed Dec 23 2026 Codex Automation <noreply@users.noreply.github.com> - 2.6.7-1
- Update to v2.6.7

* Sun Dec 21 2026 Claude Automation <noreply@anthropic.com> - 2.6.6-1
- Pin to v2.6.6, the latest tag with published release binaries (v2.6.7 tag has no release assets yet)

* Mon Dec 21 2026 Codex Automation <noreply@users.noreply.github.com> - 2.6.7-1
- Update to v2.6.7

* Sun Dec 20 2026 Codex Automation <noreply@users.noreply.github.com> - 2.6.5-1
- Update to v2.6.5

* Sat Dec 19 2026 Codex Automation <noreply@users.noreply.github.com> - 2.6.4-1
- Update to v2.6.4

* Thu Dec 10 2026 Codex Automation <noreply@users.noreply.github.com> - 2.5.1-1
- Update to v2.5.1

* Wed Dec 09 2026 Codex Automation <noreply@users.noreply.github.com> - 2.5.0-1
- Update to v2.5.0

* Tue Dec 08 2026 Codex Automation <noreply@users.noreply.github.com> - 2.4.6-1
- Update to v2.4.6

* Sat Dec 05 2026 Codex Automation <noreply@users.noreply.github.com> - 2.4.5-1
- Update to v2.4.5

* Fri Dec 04 2026 Codex Automation <noreply@users.noreply.github.com> - 2.4.4-1
- Update to v2.4.4

* Mon Nov 30 2026 Codex Automation <noreply@users.noreply.github.com> - 2.4.3-1
- Update to v2.4.3

* Thu Nov 26 2026 Codex Automation <noreply@users.noreply.github.com> - 2.4.2-1
- Update to v2.4.2

* Tue Nov 24 2026 Codex Automation <noreply@users.noreply.github.com> - 2.4.1-1
- Update to v2.4.1

* Thu Nov 19 2026 Codex Automation <noreply@users.noreply.github.com> - 2.3.2-1
- Update to v2.3.2

* Sun Nov 15 2026 Codex Automation <noreply@users.noreply.github.com> - 2.3.0-1
- Update to v2.3.0

* Wed Nov 11 2026 Codex Automation <noreply@users.noreply.github.com> - 2.2.7-1
- Update to v2.2.7

* Sat Nov 07 2026 Codex Automation <noreply@users.noreply.github.com> - 2.2.6-1
- Update to v2.2.6

* Sat Oct 31 2026 Codex Automation <noreply@users.noreply.github.com> - 2.2.5-1
- Update to v2.2.5

* Fri Oct 30 2026 Codex Automation <noreply@users.noreply.github.com> - 2.2.2-1
- Update to v2.2.2

* Thu Oct 29 2026 Codex Automation <noreply@users.noreply.github.com> - 2.2.1-1
- Update to v2.2.1

* Wed Oct 28 2026 Codex Automation <noreply@users.noreply.github.com> - 2.2.0-1
- Update to v2.2.0

* Sat Oct 24 2026 Codex Automation <noreply@users.noreply.github.com> - 2.1.4-1
- Update to v2.1.4

* Fri Oct 23 2026 Codex Automation <noreply@users.noreply.github.com> - 2.1.3-1
- Update to v2.1.3

* Wed Oct 21 2026 Codex Automation <noreply@users.noreply.github.com> - 2.1.2-1
- Update to v2.1.2

* Sat Oct 17 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.32-1
- Update to v2.0.32

* Fri Oct 16 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.30-1
- Update to v2.0.30

* Thu Oct 15 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.29-1
- Update to v2.0.29

* Wed Oct 14 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.28-1
- Update to v2.0.28

* Mon Oct 12 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.27-1
- Update to v2.0.27

* Fri Oct 09 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.26-1
- Update to v2.0.26

* Tue Oct 06 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.24-1
- Update to v2.0.24

* Mon Oct 05 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.23-1
- Update to v2.0.23

* Fri Oct 02 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.22-1
- Update to v2.0.22

* Thu Oct 01 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.21-1
- Update to v2.0.21

* Wed Sep 30 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.20-1
- Update to v2.0.20

* Tue Sep 29 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.19-1
- Update to v2.0.19

* Sat Sep 26 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.18-1
- Update to v2.0.18

* Fri Sep 25 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.16-1
- Update to v2.0.16

* Thu Sep 24 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.15-1
- Update to v2.0.15

* Wed Sep 23 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.14-1
- Update to v2.0.14

* Tue Sep 22 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.12-1
- Update to v2.0.12

* Mon Sep 21 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.11-1
- Update to v2.0.11

* Sun Sep 20 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.10-1
- Update to v2.0.10

* Sat Sep 19 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.8-1
- Update to v2.0.8

* Fri Sep 18 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.7-1
- Update to v2.0.7

* Thu Sep 17 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.5-1
- Update to v2.0.5

* Wed Sep 16 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.4-1
- Update to v2.0.4

* Sun Sep 13 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.3-1
- Update to v2.0.3

* Sat Sep 12 2026 Codex Automation <noreply@users.noreply.github.com> - 2.0.0-1
- Update to v2.0.0

* Wed Sep 09 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.30-1
- Update to v1.18.30

* Sat Sep 05 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.29-1
- Update to v1.18.29

* Thu Sep 03 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.27-1
- Update to v1.18.27

* Wed Sep 02 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.26-1
- Update to v1.18.26

* Fri Aug 28 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.25-1
- Update to v1.18.25

* Wed Aug 26 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.23-1
- Update to v1.18.23

* Tue Aug 25 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.22-1
- Update to v1.18.22

* Sat Aug 22 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.21-1
- Update to v1.18.21

* Fri Aug 21 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.19-1
- Update to v1.18.19

* Thu Aug 13 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.18-1
- Update to v1.18.18

* Tue Aug 11 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.16-1
- Update to v1.18.16

* Sat Aug 08 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.15-1
- Update to v1.18.15

* Thu Aug 06 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.14-1
- Update to v1.18.14

* Wed Aug 05 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.13-1
- Update to v1.18.13

* Tue Aug 04 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.12-1
- Update to v1.18.12

* Sun Aug 02 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.11-1
- Update to v1.18.11

* Fri Jul 31 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.10-1
- Update to v1.18.10

* Wed Jul 29 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.9-1
- Update to v1.18.9

* Tue Jul 28 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.7-1
- Update to v1.18.7

* Mon Jul 27 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.6-1
- Update to v1.18.6

* Sat Jul 25 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.5-1
- Update to v1.18.5

* Tue Jul 21 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.4-1
- Update to v1.18.4

* Fri Jul 17 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.3-1
- Update to v1.18.3

* Thu Jul 16 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.2-1
- Update to v1.18.2

* Wed Jul 15 2026 Codex Automation <noreply@users.noreply.github.com> - 1.18.1-1
- Update to v1.18.1

* Tue Jul 14 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.20-1
- Update to v1.17.20

* Fri Jul 10 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.18-1
- Update to v1.17.18

* Wed Jul 08 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.15-1
- Update to v1.17.15

* Tue Jul 07 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.14-1
- Update to v1.17.14

* Thu Jul 02 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.13-1
- Update to v1.17.13

* Wed Jul 01 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.12-1
- Update to v1.17.12

* Fri Jun 26 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.11-1
- Update to v1.17.11

* Thu Jun 25 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.10-1
- Update to v1.17.10

* Sun Jun 21 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.9-1
- Update to v1.17.9

* Thu Jun 18 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.8-1
- Update to v1.17.8

* Mon Jun 15 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.7-1
- Update to v1.17.7

* Sun Jun 14 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.6-1
- Update to v1.17.6

* Fri Jun 12 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.4-1
- Update to v1.17.4

* Thu Jun 11 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.3-1
- Update to v1.17.3

* Wed Jun 10 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.1-1
- Update to v1.17.1

* Wed Jun 10 2026 Codex Automation <noreply@users.noreply.github.com> - 1.17.0-1
- Update to v1.17.0

* Sat Jun 06 2026 Codex Automation <noreply@users.noreply.github.com> - 1.16.2-1
- Update to v1.16.2

* Fri Jun 05 2026 Codex Automation <noreply@users.noreply.github.com> - 1.16.0-1
- Update to v1.16.0

* Sun May 31 2026 Codex Automation <noreply@users.noreply.github.com> - 1.15.13-1
- Update to v1.15.13

* Fri May 29 2026 Codex Automation <noreply@users.noreply.github.com> - 1.15.12-1
- Update to v1.15.12

* Wed May 27 2026 Codex Automation <noreply@users.noreply.github.com> - 1.15.11-1
- Update to v1.15.11

* Sat May 23 2026 Codex Automation <noreply@users.noreply.github.com> - 1.15.10-1
- Update to v1.15.10

* Fri May 22 2026 Codex Automation <noreply@users.noreply.github.com> - 1.15.7-1
- Update to v1.15.7

* Thu May 21 2026 Codex Automation <noreply@users.noreply.github.com> - 1.15.6-1
- Update to v1.15.6

* Tue May 19 2026 Codex Automation <noreply@users.noreply.github.com> - 1.15.5-1
- Update to v1.15.5

* Mon May 18 2026 Codex Automation <noreply@users.noreply.github.com> - 1.15.4-1
- Update to v1.15.4

* Sun May 17 2026 Codex Automation <noreply@users.noreply.github.com> - 1.15.3-1
- Update to v1.15.3

* Fri May 15 2026 Codex Automation <noreply@users.noreply.github.com> - 1.15.0-1
- Update to v1.15.0

* Thu May 14 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.50-1
- Update to v1.14.50

* Mon May 11 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.48-1
- Update to v1.14.48

* Sun May 10 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.46-1
- Update to v1.14.46

* Fri May 08 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.41-1
- Update to v1.14.41

* Thu May 07 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.40-1
- Update to v1.14.40

* Wed May 06 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.39-1
- Update to v1.14.39

* Tue May 05 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.35-1
- Update to v1.14.35

* Sun May 03 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.33-1
- Update to v1.14.33

* Sat May 02 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.31-1
- Update to v1.14.31

* Thu Apr 30 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.30-1
- Update to v1.14.30

* Wed Apr 29 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.29-1
- Update to v1.14.29

* Tue Apr 28 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.28-1
- Update to v1.14.28

* Mon Apr 27 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.27-1
- Update to v1.14.27

* Sun Apr 26 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.25-1
- Update to v1.14.25

* Sat Apr 25 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.24-1
- Update to v1.14.24

* Fri Apr 24 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.22-1
- Update to v1.14.22

* Wed Apr 22 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.20-1
- Update to v1.14.20

* Tue Apr 21 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.19-1
- Update to v1.14.19

* Mon Apr 20 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.18-1
- Update to v1.14.18

* Sun Apr 19 2026 Codex Automation <noreply@users.noreply.github.com> - 1.14.17-1
- Update to v1.14.17

* Sat Apr 18 2026 Codex Automation <noreply@users.noreply.github.com> - 1.4.11-1
- Update to v1.4.11

* Thu Apr 16 2026 Codex Automation <noreply@users.noreply.github.com> - 1.4.7-1
- Update to v1.4.7

* Thu Apr 16 2026 Codex Automation <noreply@users.noreply.github.com> - 1.4.6-1
- Update to v1.4.6

* Wed Apr 15 2026 Codex Automation <noreply@users.noreply.github.com> - 1.4.4-1
- Update to v1.4.4

* Fri Apr 10 2026 Codex Automation <noreply@users.noreply.github.com> - 1.4.3-1
- Update to v1.4.3

* Wed Apr 08 2026 Codex Automation <noreply@users.noreply.github.com> - 1.4.0-1
- Update to v1.4.0

* Tue Apr 07 2026 Codex Automation <noreply@users.noreply.github.com> - 1.3.17-1
- Initial COPR packaging for OpenCode
