%define	major 3
%define	libname %mklibname ctemplate %{major}
%define	develname %mklibname ctemplate -d

Name:		ctemplate
Version:	2.4
Release:	1
Summary:	Simple but powerful template language for C++
Group:		System/Libraries
License:	BSD
URL:		https://github.com/olafvdspek/ctemplate
Source0:	https://github.com/OlafvdSpek/ctemplate/archive/refs/tags/ctemplate-%{version}.tar.gz#/%{name}-%{name}-%{version}.tar.gz
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	slibtool
BuildRequires:	python
BuildRequires:	make

%description
The ctemplate package contains a library implementing a simple but
powerful template language for C++.  It emphasizes separating logic
from presentation: it is impossible to embed application logic in this
template language.  This limits the power of the template language
without limiting the power of the template *system*.  Indeed, Google's
"main" web search uses this system exclusively for formatting output.

%package -n	%{libname}
Summary:	Simple but powerful template language for C++
Group:		System/Libraries

%description -n	%{libname}
The ctemplate package contains a library implementing a simple but
powerful template language for C++.  It emphasizes separating logic
from presentation: it is impossible to embed application logic in this
template language.  This limits the power of the template language
without limiting the power of the template *system*.  Indeed, Google's
"main" web search uses this system exclusively for formatting output.

%package -n	%{develname}
Summary:	Development files for the %{name} library
Group:		Development/C
Provides:	%{name}-devel = %{EVRD}
Requires:	%{libname} = %{EVRD}

%description -n	%{develname}
The ctemplate-devel package contains static and debug libraries and header
files for developing applications that use the ctemplate package.

%prep
%setup -qn %{name}-%{name}-%{version}
%build
export PTHREAD_LIBS="-lpthread"
# The tag archive does not ship src/config.h.in. %%configure runs automake
# before autoconf, and automake stops when that file is missing.
slibtoolize --force
aclocal -Im4
autoheader
%configure
%make

%check
%__make check

%install
%__rm -rf %{buildroot}
%makeinstall_std
# AC_INIT still says 2.3, so the installed doc directory is not ctemplate-2.4.
rm -rf %{buildroot}%{_docdir}

%files -n %{libname}
%license COPYING
%{_libdir}/*.so.%{major}*

%files -n %{develname}
%doc AUTHORS ChangeLog NEWS README README.md
%doc doc/*.html doc/*.css
%{_includedir}/ctemplate/*
%{_bindir}/diff_tpl_auto_escape
%{_bindir}/make_tpl_varnames_h
%{_bindir}/template-converter
%{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc
%if %{mdvver} < 201200
%{_libdir}/*.la
%endif

