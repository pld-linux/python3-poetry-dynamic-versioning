#
# Conditional build:
%bcond_with	tests	# unit tests (require specific environment?)

Summary:	Plugin for Poetry to enable dynamic versioning based on VCS tags
Summary(pl.UTF-8):	Wtyczka Poetry umożliwiająca dynamiczne wersjonowanie w oparciu o znaczniki VCS
Name:		python3-poetry-dynamic-versioning
Version:	1.9.1
Release:	1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/poetry-dynamic-versioning/
Source0:	https://files.pythonhosted.org/packages/source/p/poetry-dynamic-versioning/poetry_dynamic_versioning-%{version}.tar.gz
# Source0-md5:	fc7354b8ff0fae0e5c78418e0bcf85b0
URL:		https://pypi.org/project/poetry-dynamic-versioning/
BuildRequires:	python3-build
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.7
BuildRequires:	python3-poetry-core >= 1.0.0
%if %{with tests}
BuildRequires:	python3-dunamai >= 1.25.0
BuildRequires:	python3-jinja2 >= 2.11.1
BuildRequires:	python3-jinja2 < 4
BuildRequires:	python3-tomlkit >= 0.4
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
Requires:	python3-modules >= 1:3.7
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This is a Python 3.7+ plugin for Poetry 1.2.0+ and Poetry Core 1.0.0+
to enable dynamic versioning based on tags in your version control
system, powered by Dunamai <https://github.com/mtkennerly/dunamai>.
Many different version control systems are supported, including Git
and Mercurial.

%description -l pl.UTF-8
Wtyczka Pythona 3.7+ dla Poetry 1.2.0+ i Poetry Core 1.0.0+,
umożlwiająca dynamiczne wersjonowanie w oparciu o znaczniki w systemie
kontroli wersji, wspomagane przez Dunamai
<https://github.com/mtkennerly/dunamai>. Obsługiwanych jest wiele
systemów kontroli wersji, w tym Git i Mercurial.

%prep
%setup -q -n poetry_dynamic_versioning-%{version}

%build
%py3_build_pyproject

%if %{with tests}
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
%{__python3} -m pytest tests/test_unit.py
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG.md LICENSE README.md
%attr(755,root,root) %{_bindir}/poetry-dynamic-versioning
%{py3_sitescriptdir}/poetry_dynamic_versioning
%{py3_sitescriptdir}/poetry_dynamic_versioning-%{version}.dist-info
