#!/usr/bin/python3
# -*- coding: utf-8; tab-width: 4; indent-tabs-mode: t -*-

import os
from fm_util import Util
from fm_param import FmConst
from usr_checker import FmUsrChecker
from usr_cleaner import FmUsrCleaner


class FmMain:

    def doShow(self):
        '''
        >>> Example:

        Linux Kernel Core Dump:
            Enabled

        Current Session:
            ID - seat-main, Access - physical, Ui - gui, Business - ecenter

        '''

        FmUsrChecker().basicCheck()

        print("Current Session:")
        # FIXME
        print("")

        return 0

    def doCoreDump(self, bEnable):
        coreDumpEnableFile = os.path.join(FmConst.cfgDir, "enable-coredump")
        if bEnable:
            os.makedirs(os.path.dirname(coreDumpEnableFile), exist_ok=True)
            Util.touchFile(coreDumpEnableFile)
        else:
            Util.forceDelete(coreDumpEnableFile)

    def doCheck(self, bAutoFix):
        FmUsrChecker().fullCheck(bAutoFix, False)
        return 0

    def doClean(self, bPretend):
        FmUsrChecker().basicCheck()
        FmUsrCleaner().clean(bPretend)
        return 0
