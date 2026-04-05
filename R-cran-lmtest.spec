%define		fversion	%(echo %{version} |tr r -)
%define		modulename	lmtest
Summary:	Testing linear regression models
Name:		R-cran-%{modulename}
Version:	0.9r40
Release:	1
License:	GPL v2+
Group:		Applications/Math
Source0:	https://cran.r-project.org/src/contrib/%{modulename}_%{fversion}.tar.gz
# Source0-md5:	f3ae15407707b219b2bdc5c72405d21b
URL:		https://cran.r-project.org/package=%{modulename}
BuildRequires:	R
BuildRequires:	R-cran-zoo
Requires:	R
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Testing linear regression models.

%prep
%setup -q -c

%build
R CMD build --no-build-vignettes %{modulename}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_libdir}/R/library
R CMD INSTALL %{modulename} --library=$RPM_BUILD_ROOT%{_libdir}/R/library

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc %{modulename}/DESCRIPTION
%{_libdir}/R/library/%{modulename}
