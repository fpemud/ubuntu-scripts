prefix=/usr

all:

install:
	install -d -m 0755 "$(DESTDIR)/$(prefix)/bin"

	# sysman
	install -m 0755 sysman/bin/* "$(DESTDIR)/$(prefix)/bin"

	install -d -m 0755 "$(DESTDIR)/$(prefix)/lib64/fpemud-os-sysman"
	cp -r sysman/lib/* "$(DESTDIR)/$(prefix)/lib64/fpemud-os-sysman"
	find "$(DESTDIR)/$(prefix)/lib64/fpemud-os-sysman" -type f | xargs chmod 644
	find "$(DESTDIR)/$(prefix)/lib64/fpemud-os-sysman" -type d | xargs chmod 755

	install -d -m 0755 "$(DESTDIR)/$(prefix)/libexec/fpemud-os-sysman"
	cp -r sysman/libexec/* "$(DESTDIR)/$(prefix)/libexec/fpemud-os-sysman"
	find "$(DESTDIR)/$(prefix)/libexec/fpemud-os-sysman" | xargs chmod 755

	install -d -m 0755 "$(DESTDIR)/$(prefix)/share/fpemud-os-sysman"
	cp -r sysman/data/* "$(DESTDIR)/$(prefix)/share/fpemud-os-sysman"
	find "$(DESTDIR)/$(prefix)/share/fpemud-os-sysman" -type f | xargs chmod 644
	find "$(DESTDIR)/$(prefix)/share/fpemud-os-sysman" -type d | xargs chmod 755

	install -d -m 0755 "$(DESTDIR)/$(prefix)/lib/systemd/system/sysinit.target.wants"
	cp sysman/systemd/* "$(DESTDIR)/$(prefix)/lib/systemd/system"
	find "$(DESTDIR)/$(prefix)/lib/systemd/system" -type f | xargs chmod 644
	ln -sf "../register-coredump-handler.service" "$(DESTDIR)/$(prefix)/lib/systemd/system/sysinit.target.wants/register-coredump-handler.service"

	install -d -m 0755 "$(DESTDIR)/$(prefix)/lib/udev/rules.d"
	cp sysman/udev/*.rules "$(DESTDIR)/$(prefix)/lib/udev/rules.d"
	find "$(DESTDIR)/$(prefix)/lib/udev/rules.d" -type f | xargs chmod 644

	# usrman
	install -m 0755 usrman/bin/* "$(DESTDIR)/$(prefix)/bin"

	install -d -m 0755 "$(DESTDIR)/$(prefix)/lib64/fpemud-os-usrman"
	cp -r usrman/lib/* "$(DESTDIR)/$(prefix)/lib64/fpemud-os-usrman"
	find "$(DESTDIR)/$(prefix)/lib64/fpemud-os-usrman" -type f | xargs chmod 644
	find "$(DESTDIR)/$(prefix)/lib64/fpemud-os-usrman" -type d | xargs chmod 755

	# my-peripherals
	install -m 0755 my-peripherals/bin/* "$(DESTDIR)/$(prefix)/bin"

	# my-session
	install -m 0755 my-session/bin/* "$(DESTDIR)/$(prefix)/bin"

	install -d -m 0755 "$(DESTDIR)/$(prefix)/lib64/my-session"
	cp -r my-session/lib/* "$(DESTDIR)/$(prefix)/lib64/my-session"
	find "$(DESTDIR)/$(prefix)/lib64/my-session" -type f | xargs chmod 644
	find "$(DESTDIR)/$(prefix)/lib64/my-session" -type d | xargs chmod 755

	install -d -m 0755 "$(DESTDIR)/$(prefix)/libexec/my-session"
	cp -r my-session/libexec/* "$(DESTDIR)/$(prefix)/libexec/my-session"
	find "$(DESTDIR)/$(prefix)/libexec/my-session" | xargs chmod 755

	# cmds
	install -m 0755 cmds/* "$(DESTDIR)/$(prefix)/bin"

.PHONY: all install
