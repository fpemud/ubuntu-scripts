#!/usr/bin/python3
# -*- coding: utf-8; tab-width: 4; indent-tabs-mode: t -*-

import os
import sys
import glob
import mrget
import shutil
import pathlib
import subprocess


class Util:

    @staticmethod
    def forceDelete(path):
        if os.path.islink(path):
            os.remove(path)
        elif os.path.isfile(path):
            os.remove(path)
        elif os.path.isdir(path):
            shutil.rmtree(path)
        elif os.path.lexists(path):
            os.remove(path)             # other type of file, such as device node
        else:
            pass                        # path does not exist, do nothing

    @staticmethod
    def die(message):
        print(message, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    selfDir = os.path.dirname(os.path.realpath(__file__))
    imageFullfn = os.path.join(selfDir, "disk.img")

    if len(sys.argv) < 3:
        Util.die('Usage: %s <assist-disk-path> <test-type> (test type should be "install" or "run")' % (sys.argv[0]))
    testFullfn = sys.argv[1]
    testType = sys.argv[2]

    if testType == "install":
        subprocess.check_call(["dd", "if=/dev/zero", "of=%s" % (imageFullfn), "bs=%d" % (1024 * 1024), "count=%d" % (4096), "conv=spars"])

        vmCmd = """
            qemu-system-x86_64 \
                -no-user-config \
                -nodefaults \
                -machine q35,usb=on,accel=kvm \
                -cpu host \
                -smp 2,sockets=1,cores=2,threads=1 \
                -m 4096M \
                -rtc base=localtime \
                -device isa-fdc \
                -blockdev 'driver=file,filename=%s,node-name=main-disk,cache.no-flush=on' \
                -device ide-hd,bus=ide.0,unit=0,drive=main-disk \
                -blockdev 'driver=file,filename=%s,node-name=usb-disk,cache.no-flush=on' \
                -device usb-storage,drive=usb-disk \
                -device VGA \
                -vnc unix:/var/cache/portage/stage4/stage4-mswin_7/vm-display.socket \
                -device usb-tablet \
                -boot order=n
        """ % (imageFullfn, testFullfn)

        subprocess.check_call(vmCmd, shell=True)

        sys.exit(0)

    if testType == "run":
        if not os.path.exists(imageFullfn):
            Util.die("Image file does not exist.")

        vmCmd = """
            qemu-system-x86_64 \
                -no-user-config \
                -nodefaults \
                -machine q35,usb=on,accel=kvm \
                -cpu host \
                -smp 2,sockets=1,cores=2,threads=1 \
                -m 4096M \
                -rtc base=localtime \
                -device isa-fdc \
                -blockdev 'driver=file,filename=%s,node-name=main-disk,cache.no-flush=on' \
                -device ide-hd,bus=ide.0,unit=0,drive=main-disk \
                -device VGA \
                -vnc unix:/var/cache/portage/stage4/stage4-mswin_7/vm-display.socket \
                -device usb-tablet
        """ % (imageFullfn, testFullfn)

        subprocess.check_call(vmCmd, shell=True)

        sys.exit(0)
    
    Util.die('Test type should be "install" or "run")')
