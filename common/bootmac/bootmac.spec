Name:           bootmac
Version:        0.7.1
Release:        1
Summary:        Configures the MAC addresses of WLAN and Bluetooth interfaces at boot

License:        GPL-3.0-or-later
URL:            https://gitlab.nura.eco/nura/bootmac
Source:         %{url}/-/archive/v%{version}/bootmac-v%{version}.tar.gz

BuildArch:      noarch

# project declares gcc as a dependency even though it doesn't use it
BuildRequires:  gcc

BuildRequires:  meson
BuildRequires:  systemd-udev
BuildRequires:  systemd-rpm-macros

# bootmac script uses hciconfig
Requires:       bluez-deprecated
Requires:       systemd-udev

%description
%{summary}.

%global debug_package %{nil}

%prep
%autosetup -n bootmac-v%{version}

%build
%meson -Dsystemd_units=true
%meson_build

%install
%meson_install

%post
%systemd_post bootmac@.service

%preun
%systemd_preun bootmac@.service

%postun
%systemd_postun_with_restart bootmac@.service

%files
%license LICENSE
%{_bindir}/bootmac
%{_unitdir}/bootmac@.service
%{_udevrulesdir}/90-bootmac-bluetooth.rules
%{_udevrulesdir}/90-bootmac-wifi.rules

%changelog
%autochangelog
