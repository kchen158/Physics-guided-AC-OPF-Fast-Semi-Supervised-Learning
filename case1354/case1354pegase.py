# Copyright (c) 1996-2015 PSERC. All rights reserved.
# Use of this source code is governed by a BSD-style
# license that can be found in the LICENSE file.

"""Power flow data for IEEE 1354 bus test case.
"""

import scipy.io
import numpy as np
from numpy import array
def case1354pegase(mpc):
    """Power flow data for IEEE 1354 bus test case.
    Please see L{caseformat} for details on the case file format.

    This data was converted from IEEE Common Data Format
    (ieee118cdf.txt) on 20-Sep-2004 by cdf2matp, rev. 1.11
    See end of file for warnings generated during conversion.

    Converted from IEEE CDF file from:
    U{http://www.ee.washington.edu/research/pstca/}

    With baseKV data take from the PSAP format file from the same site,
    added manually on 10-Mar-2006.

    08/25/93 UW ARCHIVE           100.0  1961 W IEEE 118 Bus Test Case

    @return: Power flow data for IEEE 118 bus test case.
    """
    ppc = {"version": '2'}

    ##-----  Power Flow Data  -----##
    ## system MVA base
    ppc["baseMVA"] = mpc['baseMVA'][0,0][0,0]

    ppc["bus"] = mpc['bus'][0,0]
    ppc["gen"] = mpc['gen'][0,0]
    ppc["branch"] = mpc['branch'][0,0]
    ppc["gencost"] = mpc['gencost'][0,0]
    ppc["connect_matrix"] = mpc['connect_matrix'][0,0]
    
    return ppc