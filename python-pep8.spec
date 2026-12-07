# Created by pyp2rpm-2.0.0
%global pypi_name pep8
%define version 1.7.1

Name:           python-%{pypi_name}
Version:        %{version}
Release:        4
Group:          Development/Python
Summary:        pep8 is a tool to check your Python code against some of the style conventions in PEP 8.

License:        MIT
URL:            https://pep8.readthedocs.io/en/release-1.7.x/
Source0:        https://files.pythonhosted.org/packages/01/a0/64ba19519db49e4094d82599412a9660dee8c26a7addbbb1bf17927ceefe/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch
BuildRequires:	pkgconfig(python)
BuildRequires:	python-setuptools


%description
pep8 is a tool to check your Python code against some of the style conventions in PEP 8.
It provides a plugin architecture so adding new checks is easy.
It offers parseable output which allows you to Jump to error location in your editor.

%prep
%setup -q -n %{pypi_name}-%{version}

%build
python setup.py build

%install
python setup.py install --skip-build --root %{buildroot}


%files
%doc  CONTRIBUTING.rst README.rst CHANGES.txt
%{_bindir}/pep8
#{python_sitelib}/*/*
#{python_sitelib}/pep8.py
%{python_sitelib}/__pycache__/pep8.cpython-*.*
%{python_sitelib}/pep8-%{version}-py*.*.egg-info/PKG-INFO
%{python_sitelib}/pep8-%{version}-py*.*.egg-info/
%{python_sitelib}/pep8.py

