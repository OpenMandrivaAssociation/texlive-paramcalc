%global tl_name paramcalc
%global tl_revision 77518

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0
Release:	%{tl_revision}.1
Summary:	Compute params to fit conditions
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/paramcalc
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/paramcalc.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/paramcalc.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/paramcalc.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Sometimes one wants to compute font size or letter spacing so that text
fits a desired length, or some unit length so that a picture fits some
desired size, for instance. This package implements macros to compute
such parameters to fit a condition.

