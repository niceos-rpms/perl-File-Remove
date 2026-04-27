Name:           perl-File-Remove
Version:        1.61
Release:        1%{?dist}
Summary:        Remove files and directories
Summary(ru):    Удаление файлов и директорий

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/File-Remove
Source0:        https://cpan.metacpan.org/authors/id/S/SH/SHLOMIF/File-Remove-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

Requires:       perl

%{?perl_default_filter}

%description
File::Remove provides a set of functions for removing files and directories from
Perl code.

%description -l ru
File::Remove предоставляет набор функций для удаления файлов и директорий из кода
на Perl.

%prep
%autosetup -n File-Remove-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

# RU: Всегда очищаем perl-мусор из buildroot (даже если NO_* предотвращает его создание).
# EN: Always clean Perl packaging trash from buildroot (even if NO_* prevents it from being created).
find %{buildroot} -name perllocal.pod -delete
find %{buildroot} -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 1.61-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
