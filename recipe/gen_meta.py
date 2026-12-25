"""Writes the outputs of meta.yaml, one per module and one per tool.

conda-build needs them spelled out, so they are generated from the tables
below: a new module of SMS++ is one line of LIBS, a new tool one of TOOLS.
Run it from anywhere, it rewrites the meta.yaml next to it.
"""
import os

LIBS = [
    ("libsmspp", "SMS++", [],
     ["libboost-devel", "eigen",
      "netcdf-cxx4 <=4.3.1", "netcdf-cxx4 * nompi_*",
      "libnetcdf", "libnetcdf * nompi_*", "hdf5", "hdf5 * nompi_*",
      "libaec  # [unix]", "openssl  # [unix]", "libcurl  # [unix]", "zlib",
      "getopt-win32  # [win]"]),
    ("libsmspp-bkb", "BinaryKnapsackBlock", ["libsmspp"],
     ["libgomp  # [linux]", "llvm-openmp  # [osx]"]),
    ("libsmspp-mcf", "MCFBlock", ["libsmspp"], []),
    ("libsmspp-cflb", "CapacitatedFacilityLocationBlock",
     ["libsmspp-bkb", "libsmspp-mcf"], []),
    ("libsmspp-mmcf", "MMCFBlock",
     ["libsmspp-bkb", "libsmspp-mcf"], []),
    ("libsmspp-lukfi", "LukFiBlock", ["libsmspp"], []),
    ("libsmspp-ucblock", "UCBlock", ["libsmspp"], []),
    ("libsmspp-stochastic", "StochasticBlock", ["libsmspp"], []),
    ("libsmspp-tssb", "TwoStageStochasticBlock",
     ["libsmspp-stochastic"], []),
    ("libsmspp-mssb", "MultiStageStochasticBlock",
     ["libsmspp-tssb"], []),
    ("libsmspp-sddp", "SDDPBlock", ["libsmspp-stochastic"],
     ["stopt >=5.16  # [unix]",
      "stopt >=6.3 mpi_msmpi_*  # [win and mpi == \"msmpi\"]",
      "stopt >=6.3 mpi_impi_*  # [win and mpi == \"impi-devel\"]",
      "libboost-mpi  # [not win]",
      "libboost-mpi * mpi_{{ mpi_label }}_*  # [win]",
      "{{ mpi }}  # [not win]",
      "msmpi  # [win and mpi == \"msmpi\"]",
      "impi-devel >=2021.18,<2021.19  # [win and mpi == \"impi-devel\"]", "bzip2",
      "libgomp  # [linux]", "llvm-openmp  # [osx]"]),
    ("libsmspp-investment", "InvestmentBlock", ["libsmspp"], []),
    ("libsmspp-svm", "SVMBlock", ["libsmspp"], ["libsvm"]),
    ("libsmspp-sfdcr", "SingleFlowDCRBlock", ["libsmspp"], []),
    # CaDiCaL only: conda-forge has no MiniSat, and no cadical for Windows or
    # ppc64le, where SATBlock drops its SAT backend (see build.sh)
    ("libsmspp-sat", "SATBlock", ["libsmspp"],
     ["cadical  # [unix and not ppc64le]"]),
    ("libsmspp-satellites", "SatellitesBlock", ["libsmspp"], []),
    ("libsmspp-mkab", "MultiKnapsackAssignBlock", ["libsmspp-bkb"], []),
    ("libsmspp-hqp", "HQPBlock", ["libsmspp"], []),
    # HiGHS, SCIP and ProxSuite where meta.yaml says why
    ("libsmspp-milp", "MILPSolver", ["libsmspp"],
     ["highs >=1.10.0,<1.16  # [win or build_platform != target_platform]",
      "highs >=1.10.0  # [not win and build_platform == target_platform]",
      "scip >=9.2.3,<10  # [linux64 or osx]",
      "qpoases", "proxsuite >=0.7  # [not (win and mpi == \"msmpi\")]",
      "libosqp"]),
    ("libsmspp-bundle", "BundleSolver", ["libsmspp-milp"],
     ["bzip2"]),
    ("libsmspp-lds", "LagrangianDualSolver",
     ["libsmspp-milp"], []),
    ("libsmspp-subgrad", "SubGradSolver", ["libsmspp"], []),
    ("libsmspp-frankwolfe", "FrankWolfeSolver", ["libsmspp"], []),
    ("libsmspp-bnx", "BranchAndXSolver", ["libsmspp"], []),
    ("libsmspp-bds", "BendersDecompositionSolver",
     ["libsmspp"], []),
    ("libsmspp-mcfclass", "MCFClassSolver", ["libsmspp-mcf"], []),
    # MCFLemonSolver needs abLEMON, which conda-forge does not have yet
    ("libsmspp-srs", "ScenarioReductionSolver",
     ["libsmspp-tssb"], []),
]

# what an output that links MPI needs at run time, beyond its own modules
# on Windows the libboost-mpi of the same MPI: build 0 of 1.90 has no label
# and no dependency on an MPI but links msmpi.dll, and with Intel MPI only
# 2021.18 has a libboost-mpi 1.90 of its own
MPI_RUN = ['libboost-mpi * mpi_{{ mpi_label }}_*  # [win]',
           '{{ mpi }}  # [unix]',
           'msmpi  # [win and mpi == "msmpi"]',
           'impi_rt  # [win and mpi == "impi-devel"]']
MPI_LIBS = {"libsmspp-sddp"}

# what an output needs at run time beyond the run_exports of its host: the
# netcdf-cxx4 of the host, since 4.3.2 has no libnetcdf-cxx4.so.1
RUN = {"libsmspp": ["netcdf-cxx4 <=4.3.1"]}

SOLVERS = ["libsmspp-lds", "libsmspp-bundle",
           "libsmspp-milp"]
EX = "${PREFIX}/share/SMS++_tools"
TOOLS = [
    ("smspp-ucblock", ["ucblock_solver"], ["libsmspp-ucblock"] + SOLVERS,
     [f"ucblock_solver {EX}/ucblock_solver/examples/Bus_Test.nc4"]),
    ("smspp-tssb", ["tssb_solver"],
     ["libsmspp-ucblock", "libsmspp-mssb", "libsmspp-bds"] + SOLVERS,
     [f"tssb_solver {EX}/tssb_solver/examples/toy_tssb.nc4"]),
    ("smspp-mssb", ["mssb_solver"],
     ["libsmspp-ucblock", "libsmspp-mssb"] + SOLVERS, []),
    ("smspp-sddp", ["sddp_solver"], ["libsmspp-ucblock", "libsmspp-sddp"] + SOLVERS,
     [f"sddp_solver -p {EX}/sddp_solver/examples/ SDDPBlock.nc4"]),
    ("smspp-investment", ["investmentblock_solver", "design_converter"],
     ["libsmspp-investment", "libsmspp-ucblock", "libsmspp-sddp",
      "libsmspp-mssb"] + SOLVERS,
     [f"investmentblock_solver {EX}/investmentblock_solver/examples/InvestmentBlockBus.nc4"]),
    ("smspp-svm", ["svm_solver"], ["libsmspp-svm"] + SOLVERS, []),
    ("smspp-mcf", ["mcfblock_solver"],
     ["libsmspp-mcf", "libsmspp-mcfclass", "libsmspp-milp"],
     [f"mcfblock_solver {EX}/mcfblock_solver/examples/example.dmx"]),
    ("smspp-bkb", ["bkblock_solver"],
     ["libsmspp-bkb", "libsmspp-milp"],
     [f"bkblock_solver {EX}/bkblock_solver/examples/example.txt"]),
    ("smspp-cflb", ["cflblock_solver"],
     ["libsmspp-cflb", "libsmspp-bnx"] + SOLVERS,
     [f"cflblock_solver {EX}/cflblock_solver/examples/example.txt"]),
    ("smspp-mmcf", ["mmcfblock_solver"], ["libsmspp-mmcf"] + SOLVERS,
     [f"mmcfblock_solver {EX}/mmcfblock_solver/examples/small.std"]),
    ("smspp-sfdcr", ["sfdcrblock_solver"],
     ["libsmspp-sfdcr", "libsmspp-milp"], []),
    ("smspp-tools", ["block_solver", "chgcfg"],
     ["libsmspp-investment", "libsmspp-ucblock", "libsmspp-sddp",
      "libsmspp-tssb", "libsmspp-mmcf", "libsmspp-mcfclass"] + SOLVERS, []),
]

# the tools that take no --help, but only their two arguments
NO_HELP = {"design_converter"}

# the libraries are linked without --as-needed, so every one of them has
# among its DSOs the libraries of all the modules it needs, and the external
# libraries of them, which its requirements must then all list
REQS = {name: reqs for name, _, _, reqs in LIBS}
NEEDS = {name: needs for name, _, needs, _ in LIBS}


def closure(needs):
    out, todo = [], list(needs)
    while todo:
        n = todo.pop(0)
        if n not in out:
            out.append(n)
            todo += NEEDS[n]
    return out


def externals(needs, own=()):
    out, seen, todo = list(own), set(), list(needs)
    while todo:
        n = todo.pop(0)
        if n in seen:
            continue
        seen.add(n)
        out += REQS[n]
        todo += NEEDS[n]
    return list(dict.fromkeys(out))


META = os.path.join(os.path.dirname(os.path.abspath(__file__)), "meta.yaml")
head, tail = open(META).read().split("outputs:\n", 1)
about = tail[tail.index("about:\n"):]

o = []
w = o.append
w("outputs:\n")
w("  # written by gen_meta.py: edit its tables, not these lines\n")
w("  # the library of each module, installed from the build of the umbrella\n")
for name, module, needs, reqs in LIBS:
    w(f"  - name: {name}\n")
    w("    script: install-module.sh  # [unix]\n")
    w("    script: install-module.bat  # [win]\n")
    w("    build:\n")
    w("      string: mpi_{{ mpi_label }}_h{{ PKG_HASH }}_{{ build }}\n")
    w("      script_env:\n")
    w(f"        - SMSPP_MODULES={module}\n")
    w("      run_exports:\n")
    w(f"        - {{{{ pin_subpackage('{name}', max_pin='x.x.x') }}}}\n")
    w("    requirements:\n")
    w("      build:\n")
    w("        - {{ compiler('cxx') }}\n")
    w("        - {{ stdlib('c') }}\n")
    w("        - cmake >=3.21\n")
    w("      host:\n")
    for n in closure(needs):
        w(f"        - {{{{ pin_subpackage('{n}', exact=True) }}}}\n")
    for r in externals(needs, reqs):
        w(f"        - {r}\n")
    if needs or name in MPI_LIBS or name in RUN:
        w("      run:\n")
        for n in closure(needs):
            w(f"        - {{{{ pin_subpackage('{n}', exact=True) }}}}\n")
        if name in MPI_LIBS:
            for r in MPI_RUN:
                w(f"        - {r}\n")
        for r in RUN.get(name, []):
            w(f"        - {r}\n")
    w("    test:\n")
    w("      commands:\n")
    w(f"        - test -f ${{PREFIX}}/lib/cmake/{module}/{module}Config.cmake  # [unix]\n")
    w(f"        - if not exist %LIBRARY_PREFIX%\\lib\\cmake\\{module}\\{module}Config.cmake exit 1  # [win]\n")
    w("\n")
w("  # the command-line tools, each with its configuration and examples\n")
for name, dirs, needs, cmds in TOOLS:
    w(f"  - name: {name}\n")
    w("    script: install-module.sh  # [unix]\n")
    w("    script: install-module.bat  # [win]\n")
    w("    build:\n")
    w("      string: mpi_{{ mpi_label }}_h{{ PKG_HASH }}_{{ build }}\n")
    w("      script_env:\n")
    w(f"        - SMSPP_MODULES={' '.join('tools/' + d for d in dirs)}\n")
    w("    requirements:\n")
    w("      build:\n")
    w("        - {{ compiler('cxx') }}\n")
    w("        - {{ stdlib('c') }}\n")
    w("        - cmake >=3.21\n")
    w("      host:\n")
    for n in closure(needs):
        w(f"        - {{{{ pin_subpackage('{n}', exact=True) }}}}\n")
    for r in externals(needs):
        w(f"        - {r}\n")
    w("      run:\n")
    for n in closure(needs):
        w(f"        - {{{{ pin_subpackage('{n}', exact=True) }}}}\n")
    w("    test:\n")
    w("      commands:\n")
    for d in dirs:
        if d not in NO_HELP:
            w(f"        - smspp_{d} --help\n")
    for c in cmds:
        c = "smspp_" + c
        w(f"        - {c}  # [unix]\n")
        win = c.replace("${PREFIX}/share/SMS++_tools",
                        "%PREFIX%\\Library\\share\\SMS++_tools").replace("/", "\\")
        w(f"        - {win}  # [win]\n")
    w("\n")
w("  # everything, the libraries and the tools\n")
w("  - name: smspp-project\n")
w("    build:\n")
w("      string: mpi_{{ mpi_label }}_h{{ PKG_HASH }}_{{ build }}\n")
w("    requirements:\n")
w("      host:\n")
w("        - {{ mpi }}  # [not (win and mpi == \"impi-devel\")]\n")
w("        - impi-devel >=2021.18,<2021.19  # [win and mpi == \"impi-devel\"]\n")
w("      run:\n")
for name, *_ in LIBS + TOOLS:
    w(f"        - {{{{ pin_subpackage('{name}', exact=True) }}}}\n")
w("    test:\n")
w("      commands:\n")
w("        - smspp_ucblock_solver --help\n")
w("        - smspp_investmentblock_solver --help\n")
for c in [f"smspp_ucblock_solver {EX}/ucblock_solver/examples/Bus_Test.nc4",
          f"smspp_investmentblock_solver {EX}/investmentblock_solver/examples/"
          "InvestmentBlockBus.nc4"]:
    w(f"        - {c}  # [unix]\n")
    win = c.replace("${PREFIX}/share/SMS++_tools",
                    "%PREFIX%\\Library\\share\\SMS++_tools").replace("/", "\\")
    w(f"        - {win}  # [win]\n")
w("\n")

open(META, "w").write(head + "".join(o) + about)
print(len(LIBS) + len(TOOLS) + 1, "outputs")
