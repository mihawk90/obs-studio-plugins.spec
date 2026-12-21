%bcond debug 1

%if %{without debug}
%global debug_package %{nil}
%endif

%global srcname obs-aitum-stream-suite

Name:           obs-studio-plugin-aitum-stream-suite
Version:        1.2.5
Release:        2%{?dist}
Summary:        OBS Studio plugin to manage multiple stream destinations

License:        GPL-2.0-or-later
URL:            https://aitum.tv/products/stream-suite
Source0:        https://github.com/Aitum/obs-aitum-stream-suite/archive/%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  g++
BuildRequires:  pkgconfig(libobs) >= 32.0.0

BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  libcurl-devel
BuildRequires:  (ffmpeg-devel or ffmpeg-free-devel)

Requires:       obs-studio%{?_isa}
Enhances:       obs-studio%{?_isa}

# this plugin contains both of these
Conflicts:      obs-studio-plugin-aitum-multistream
Conflicts:      obs-studio-plugin-aitum-vertical-canvas


%description
The Aitum Stream Suite plugin for OBS Studio includes both Aitum Multistream as
well as Aitum Vertical. It extends these with various management features such
as a multi chat, stream information, and activity feed docks to manage all setup
stream locations in one place.


%prep
%autosetup -n %{srcname}-%{version} -p1

sed -i '31 a find_package(Qt6GuiPrivate REQUIRED)' CMakeLists.txt


%build
%cmake \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_COMPILE_WARNING_AS_ERROR=OFF
%cmake_build


%install
%cmake_install


%files
%doc README.md
%license LICENSE
%{_libdir}/obs-plugins/*
%{_datadir}/obs/obs-plugins/*
%{_datadir}/obs/obs-studio/themes/*

%changelog
* Mon Dec 21 2026 Tarulia <mihawk.90+git@googlemail.com> - 1.2.5-2
- rebuilt

* Sat Nov 07 2026 Tarulia <mihawk.90+git@googlemail.com> - 1.2.5-1
- new version

* Tue Oct 20 2026 Tarulia <mihawk.90+git@googlemail.com> - 1.2.4-2
- rebuilt

* Tue Sep 22 2026 Tarulia <mihawk.90+git@googlemail.com> - 1.2.4-1
- new version

* Wed Sep 02 2026 Tarulia <mihawk.90+git@googlemail.com> - 1.2.2-2
- rebuilt

* Tue Sep 01 2026 Tarulia <mihawk.90+git@googlemail.com> - 1.2.2-1
- new version

* Wed Jul 15 2026 Tarulia <mihawk.90+git@googlemail.com> - 1.2.0-1
- new version
  - add ffmpeg-devel
  - add themes directory

* Sun Jul 05 2026 Tarulia <mihawk.90+git@googlemail.com> - 1.1.1-2
- rebuilt

* Tue Apr 07 2026 Tarulia <mihawk.90+git@googlemail.com> - 1.1.1-1
- new version

* Mon Mar 23 2026 Tarulia <mihawk.90+git@googlemail.com> - 1.1.0-1
- new version

* Mon Feb 02 2026 Tarulia <mihawk.90+git@googlemail.com> - 0.6.1-2
- move minimum OBS version from Requires to BuildRequires

* Sat Jan 31 2026 Tarulia <mihawk.90+git@googlemail.com> - 0.6.1-1
- initial packaging
