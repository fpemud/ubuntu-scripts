#!/usr/bin/python3
# -*- coding: utf-8; tab-width: 4; indent-tabs-mode: t -*-

import sys
import mrget
import strict_hwcfg
sys.path.append('/usr/lib64/fpemud-os-sysman')
from fm_util import InfoPrinter
from helper_pkg_warehouse import PkgWarehouse
from helper_pkg_warehouse import PkgMerger


p = InfoPrinter(indent=int(sys.argv[1]))
curPythonVer = sys.argv[2]
curRubyVer = sys.argv[3]

mrget.init(system_or_user=True)

p.incIndent()
pkgwh = PkgWarehouse()
bBuild = False

if curPythonVer != "":
    assert pkgwh.pythonGetCurrentVersion() == curPythonVer  # FIXME: will python version be auto raised?
    newVer = pkgwh.pythonGetValidNewestVersion(curPythonVer)
    if newVer != curPythonVer:
        p.printInfo("- Updating Python to %s..." % (newVer))
        pkgwh.pythonUpdateToVersion(newVer)
        pkgwh.pythonRefreshTargetUseFlags()
        bBuild = True
    else:
        p.printInfo("- Python is up to date.")

if curRubyVer != "":
    assert pkgwh.rubyGetCurrentVersion() == curRubyVer  # FIXME: will ruby version be auto raised?
    newVer = pkgwh.rubyGetValidNewestVersion(curRubyVer)
    if newVer != curRubyVer:
        p.printInfo("- Updating Ruby to %s..." % (newVer))
        pkgwh.rubyUpdateToVersion(newVer)
        pkgwh.rubyRefreshTargetUseFlags()
        bBuild = True
    else:
        p.printInfo("- Ruby is up to date.")

if bBuild:
    p.printInfo("- Updating @world again...")
    maintPkgSets = pkgwh.getMaintPkgSets()
    PkgMerger(strict_hwcfg.probe()).doEmerge("-1 -uDN --with-bdeps=y @world @preserved-rebuild %s" % (" ".join(maintPkgSets)))

print("")
