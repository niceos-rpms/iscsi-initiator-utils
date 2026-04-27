%global open_iscsi_version 2.1
%global open_iscsi_build   10

%global _hardened_build 1
%global __provides_exclude_from ^%{python3_sitearch}/.*\\.so$
%global _dbroot %{_sharedstatedir}/iscsi

Name:           iscsi-initiator-utils
Version:        6.%{open_iscsi_version}.%{open_iscsi_build}
Release:        1%{?dist}
Summary:        iSCSI initiator utilities
Summary(ru):    Утилиты для работы с iSCSI-инициатором
License:        GPL-2.0-or-later
URL:            https://github.com/open-iscsi/open-iscsi
Source0:        open-iscsi-2.1.11.tar.gz
Source4:        04-iscsi
Source5:        iscsi-tmpfiles.conf

Patch01:        https://src.fedoraproject.org/rpms/iscsi-initiator-utils/raw/rawhide/f/0001-meson-don-t-hide-things-with-Wno-all.patch
Patch02:        https://src.fedoraproject.org/rpms/iscsi-initiator-utils/raw/rawhide/f/0002-Currently-when-iscsi.service-is-installed-it-creates.patch
Patch03:        https://src.fedoraproject.org/rpms/iscsi-initiator-utils/raw/rawhide/f/0003-Use-DBROOT-in-iscsi-starter.-Include-iscsi-starter-i.patch
Patch04:        https://src.fedoraproject.org/rpms/iscsi-initiator-utils/raw/rawhide/f/0004-fix-systemctl-path-in-iscsi-starter.service.patch
Patch05:        https://src.fedoraproject.org/rpms/iscsi-initiator-utils/raw/rawhide/f/0005-improved-onboot-and-shutdown-services.patch
Patch06:        https://src.fedoraproject.org/rpms/iscsi-initiator-utils/raw/rawhide/f/0006-iscsid.conf-Fedora-Red-Hat-defaults.patch
Patch07:        https://src.fedoraproject.org/rpms/iscsi-initiator-utils/raw/rawhide/f/0007-Disable-Data-Digests.patch
Patch08:        https://src.fedoraproject.org/rpms/iscsi-initiator-utils/raw/rawhide/f/0008-Revert-iscsiadm-return-error-when-login-fails.patch
Patch09:        https://src.fedoraproject.org/rpms/iscsi-initiator-utils/raw/rawhide/f/0009-Coverity-scan-fixes.patch

Patch101:       https://src.fedoraproject.org/rpms/iscsi-initiator-utils/raw/rawhide/f/0101-libiscsi.patch
Patch102:       https://src.fedoraproject.org/rpms/iscsi-initiator-utils/raw/rawhide/f/0102-libiscsi-introduce-sessions-API.patch
Patch104:       https://src.fedoraproject.org/rpms/iscsi-initiator-utils/raw/rawhide/f/0104-libiscsi-build-fixes.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: Старый NetworkManager ожидает dispatcher-скрипты в другом месте.
# EN: Older NetworkManager expects dispatcher scripts in a different path.
Conflicts:      NetworkManager < 1.20

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  bison
BuildRequires:  doxygen
BuildRequires:  flex
BuildRequires:  gcc
BuildRequires:  git
BuildRequires:  isns-utils-devel
BuildRequires:  kmod-devel
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  openssl-devel
BuildRequires:  pkgconfig
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  systemd-devel
BuildRequires:  util-linux-devel

Requires:       %{name}-iscsiuio >= %{version}-%{release}
Requires(post): systemd
Requires(preun): systemd
Requires(postun): systemd

ExclusiveArch:  %{ix86} x86_64 ia64 aarch64 riscv64

%description
iSCSI initiator utilities for connecting to remote storage over the network.
Includes tools for configuring and managing iSCSI sessions.

%description -l ru
Утилиты инициатора iSCSI для подключения к удалённым дискам по сети. Включают
инструменты для настройки и управления iSCSI-соединениями.

%package iscsiuio
Summary:        iSCSI UIO userspace utilities
Summary(ru):    Утилиты iSCSI UIO (Userspace I/O)
License:        BSD-4-Clause
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-iscsiuio
Utilities and support components for iSCSI UIO (Userspace I/O) used by
iscsi-initiator-utils.

%description -l ru -n %{name}-iscsiuio
Утилиты и вспомогательные компоненты для iSCSI UIO (Userspace I/O), используемые
в составе iscsi-initiator-utils.

%package devel
Summary:        Development files for iSCSI initiator libraries
Summary(ru):    Файлы разработки для библиотек iSCSI-инициатора
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
Headers and development files for building software that uses the iSCSI initiator
libraries.

%description -l ru -n %{name}-devel
Заголовки и файлы разработки для сборки ПО, использующего библиотеки iSCSI-инициатора.

%package -n python3-%{name}
Summary:        Python 3 modules for iSCSI initiator utilities
Summary(ru):    Модули Python 3 для утилит iSCSI-инициатора
Requires:       %{name} = %{version}-%{release}

%description -n python3-%{name}
Python 3 bindings/modules used to interact with iSCSI initiator utilities
programmatically.

%description -l ru -n python3-%{name}
Модули/биндинги Python 3 для программного управления утилитами iSCSI-инициатора.

%prep
%setup -n open-iscsi-2.1.11

%patch -P01 -p1
%patch -P02 -p1
%patch -P03 -p1
%patch -P04 -p1
%patch -P05 -p1
%patch -P06 -p1
%patch -P07 -p1
%patch -P08 -p1
%patch -P09 -p1
%patch -P101 -p1
%patch -P102 -p1
%patch -P104 -p1

%build
# avoid undefined references linking failures
%undefine _ld_as_needed

%meson -Diqn_prefix=iqn.1994-05.com.redhat -Discsi_sbindir=/usr/bin
%meson_build

make libopeniscsiusr

# старый iscsiuio — требует autotools
(cd iscsiuio && autoreconf -i)

# линковка с правильными флагами
%make_build \
  LDFLAGS="-Wl,-rpath,$(pwd)/NiceSOFT-linux-build -L$(pwd)/NiceSOFT-linux-build" \
  DBROOT=/var/lib/iscsi \
  libiscsi


pushd libiscsi
%if %{with python2}
  %py2_build
%endif
%if %{with python3}
  %py3_build
%endif
touch -r libiscsi.doxy html/*
popd

%install
%meson_install

# RU: Структура %{_sharedstatedir}/iscsi (для %ghost и корректных прав).
# EN: %{_sharedstatedir}/iscsi layout (for %ghost entries and correct permissions).
install -d %{buildroot}%{_sharedstatedir}/iscsi
install -d %{buildroot}%{_sharedstatedir}/iscsi/nodes
install -d %{buildroot}%{_sharedstatedir}/iscsi/send_targets
install -d %{buildroot}%{_sharedstatedir}/iscsi/static
install -d %{buildroot}%{_sharedstatedir}/iscsi/isns
install -d %{buildroot}%{_sharedstatedir}/iscsi/slp
install -d %{buildroot}%{_sharedstatedir}/iscsi/ifaces

# RU: Для %ghost.
# EN: For %ghost.
install -d %{buildroot}%{_rundir}/lock/iscsi
touch %{buildroot}%{_rundir}/lock/iscsi/lock

# RU: Удаляем лишнее/неиспользуемое, приходящее из чужих окружений.
# EN: Remove unused extras that may come from other environments.
rm -f %{buildroot}%{_sysconfdir}/iscsi/initiatorname.iscsi
rm -f %{buildroot}%{_sysconfdir}/udev/rules.d/50-iscsi-firmware-login.rules
rm -f %{buildroot}%{_libdir}/systemd/system-generators/ibft-rule-generator
rm -f %{buildroot}%{_bindir}/brcm_iscsiuio
rm -f %{buildroot}%{_bindir}/iscsi-gen-initiatorname
rm -f %{buildroot}%{_bindir}/iscsi_discovery
rm -f %{buildroot}%{_bindir}/iscsi_fw_login
rm -f %{buildroot}%{_bindir}/iscsi_offload
rm -f %{buildroot}%{_mandir}/man8/iscsi-gen-initiatorname.8
rm -f %{buildroot}%{_mandir}/man8/iscsi_discovery.8
rm -f %{buildroot}%{_mandir}/man8/iscsi_fw_login.8
rm -f %{buildroot}%{_sharedstatedir}/iscsi/ifaces/iface.example

install -d %{buildroot}%{_libexecdir}
install -m 0755 etc/systemd/iscsi-mark-root-nodes %{buildroot}%{_libexecdir}/iscsi-mark-root-nodes

# RU: Скрипт dispatcher для NetworkManager.
# EN: NetworkManager dispatcher script.
install -d %{buildroot}%{_prefix}/lib/NetworkManager/dispatcher.d
install -m 0755 %{SOURCE4} %{buildroot}%{_prefix}/lib/NetworkManager/dispatcher.d/04-iscsi

# RU: tmpfiles.
# EN: tmpfiles.
install -d %{buildroot}%{_tmpfilesdir}
install -m 0644 %{SOURCE5} %{buildroot}%{_tmpfilesdir}/iscsi.conf

# RU: libiscsi + заголовок (libiscsi всё ещё нужен некоторым потребителям).
# EN: libiscsi + header (libiscsi is still needed by some consumers).
install -d %{buildroot}%{_libdir}
install -m 0755 libiscsi/libiscsi.so.0 %{buildroot}%{_libdir}/libiscsi.so.0
ln -sf libiscsi.so.0 %{buildroot}%{_libdir}/libiscsi.so
install -d %{buildroot}%{_includedir}
install -m 0644 libiscsi/libiscsi.h %{buildroot}%{_includedir}/libiscsi.h

# RU: Python3 bindings для libiscsi.
# EN: Python 3 bindings for libiscsi.
pushd libiscsi
install -d %{buildroot}%{python3_sitearch}
%py3_install
popd

find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%{_fixperms} %{buildroot}/*

%post
# RU: Пакет содержит разделяемые библиотеки; ldconfig нужен, но %post -p конфликтует с systemd-скриплетами.
# EN: Package ships shared libraries; ldconfig is needed, but %post -p conflicts with systemd scriptlets.
if [ -x /sbin/ldconfig ]; then /sbin/ldconfig || :; fi
%systemd_post iscsi.service iscsi-starter.service iscsid.service iscsid.socket iscsi-onboot.service iscsi-init.service iscsi-shutdown.service

%preun
%systemd_preun iscsi.service iscsi-starter.service iscsid.service iscsid.socket iscsi-onboot.service iscsi-init.service iscsi-shutdown.service

%postun
%systemd_postun iscsi.service iscsi-starter.service iscsid.service iscsid.socket iscsi-onboot.service iscsi-init.service iscsi-shutdown.service
# RU: Обновляем кэш линкера после удаления библиотек.
# EN: Refresh linker cache after library removal.
if [ -x /sbin/ldconfig ]; then /sbin/ldconfig || :; fi

%post iscsiuio
%systemd_post iscsiuio.service iscsiuio.socket

%preun iscsiuio
%systemd_preun iscsiuio.service iscsiuio.socket

%postun iscsiuio
%systemd_postun iscsiuio.service iscsiuio.socket

%triggerun -- %{name} < 6.2.1.4-8
# RU: Для апгрейдов со старых версий до появления iscsi-starter.service.
# EN: For upgrades from older versions before iscsi-starter.service existed.
systemctl --no-reload preset iscsi.service iscsi-starter.service &>/dev/null || :

%files
%doc README
%dir %{_sharedstatedir}/iscsi
%dir %{_sharedstatedir}/iscsi/ifaces
%dir %{_sharedstatedir}/iscsi/isns
%dir %{_sharedstatedir}/iscsi/nodes
%dir %{_sharedstatedir}/iscsi/send_targets
%dir %{_sharedstatedir}/iscsi/slp
%dir %{_sharedstatedir}/iscsi/static
%ghost %dir %attr(0700,root,root) %{_rundir}/lock/iscsi
%ghost %attr(0600,root,root) %{_rundir}/lock/iscsi/lock
%{_unitdir}/iscsi.service
%{_unitdir}/iscsi-starter.service
%{_unitdir}/iscsi-onboot.service
%{_unitdir}/iscsi-init.service
%{_unitdir}/iscsi-shutdown.service
%{_unitdir}/iscsid.service
%{_unitdir}/iscsid.socket
%{_libexecdir}/iscsi-mark-root-nodes
%{_prefix}/lib/NetworkManager
%{_tmpfilesdir}/iscsi.conf
%dir %{_sysconfdir}/iscsi
%attr(0600,root,root) %config(noreplace) %{_sysconfdir}/iscsi/iscsid.conf
%{_bindir}/iscsi-iname
%{_bindir}/iscsiadm
%{_bindir}/iscsid
%{_bindir}/iscsistart
%attr(0755,root,root) %{_libdir}/libiscsi.so.0
%attr(0755,root,root) %{_libdir}/libopeniscsiusr.so.*
%{_mandir}/man8/iscsi-iname.8.gz
%{_mandir}/man8/iscsiadm.8.gz
%{_mandir}/man8/iscsid.8.gz
%{_mandir}/man8/iscsistart.8.gz

%files iscsiuio
%{_bindir}/iscsiuio
%{_unitdir}/iscsiuio.service
%{_unitdir}/iscsiuio.socket
%config(noreplace) %{_sysconfdir}/logrotate.d/iscsiuiolog
%{_mandir}/man8/iscsiuio.8.gz

%files devel
%doc libiscsi/html
%{_includedir}/libiscsi.h
%{_includedir}/libopeniscsiusr.h
%{_includedir}/libopeniscsiusr_common.h
%{_includedir}/libopeniscsiusr_iface.h
%{_includedir}/libopeniscsiusr_node.h
%{_includedir}/libopeniscsiusr_session.h
%{_libdir}/libiscsi.so
%{_libdir}/libopeniscsiusr.so
%{_libdir}/pkgconfig/libopeniscsiusr.pc
%{_mandir}/man3/*

%files -n python3-%{name}
%{python3_sitearch}/*

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 6.2.1.10-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
