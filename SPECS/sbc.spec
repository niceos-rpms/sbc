Name:           sbc
Version:        2.1
Release:        1%{?dist}
Summary:        Bluetooth A2DP SBC audio codec
Summary(ru):    Аудиокодек SBC для Bluetooth A2DP
License:        GPL-2.0-only AND LGPL-2.1-or-later
URL:            http://www.bluez.org
Source0:        http://www.kernel.org/pub/linux/bluetooth/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  libsndfile-devel
BuildRequires:  make

%description
SBC (Sub Band Codec) is a low-complexity audio codec used in the Bluetooth
Advanced Audio Distribution Profile (A2DP), but it can also be used standalone.
It uses 4 or 8 subbands and an adaptive bit allocation algorithm together with
adaptive block PCM quantizers.

%description -l ru
SBC (Sub Band Codec) — аудиокодек низкой сложности, используемый в профиле
Bluetooth Advanced Audio Distribution Profile (A2DP), но также пригодный для
самостоятельного использования. Он использует 4 или 8 подполос и адаптивный
алгоритм распределения бит вместе с адаптивными блочными PCM-квантизаторами.

%package -n libsbc
Summary:        SBC codec runtime library
Summary(ru):    Библиотека времени выполнения кодека SBC

%description -n libsbc
Library for SBC (Sub Band Codec), a low-complexity audio codec used in Bluetooth
A2DP, also usable standalone.

%description -l ru -n libsbc
Библиотека кодека SBC (Sub Band Codec) — аудиокодека низкой сложности для Bluetooth
A2DP, пригодного и для самостоятельного использования.

%package devel
Summary:        Development files for sbc
Summary(ru):    Файлы разработки для sbc
Requires:       libsbc%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Header files and pkg-config metadata for developing applications that use sbc.

%description -l ru -n %{name}-devel
Заголовочные файлы и данные pkg-config для разработки приложений, использующих sbc.

%prep
%autosetup -p1 -n %{name}-%{version}

%build
%configure --disable-static
%make_build

%install
%make_install

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%post -n libsbc -p /sbin/ldconfig
%postun -n libsbc -p /sbin/ldconfig

%files
%doc AUTHORS ChangeLog
%{_bindir}/sbc*

%files -n libsbc
%license COPYING
%{_libdir}/libsbc.so.1*

%files devel
%license COPYING
%{_includedir}/sbc
%{_libdir}/pkgconfig/sbc.pc
%{_libdir}/libsbc.so

%changelog
* Thu Jan 29 2026 NiceOS Team <niceos@ncsgp.ru> - 2.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
