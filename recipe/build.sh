set -ex
export LDFLAGS=${LDFLAGS//-Wl,--as-needed/}
export LDFLAGS=${LDFLAGS//-Wl,-dead_strip_dylibs/}

# the whole umbrella is built once, and every output installs its part;
# MCFLemonSolver needs abLEMON, which conda-forge does not have yet;
# CPLEX and Gurobi are opened at run time by the releases of MILPSolver
# that can, and are not looked for otherwise
mkdir build
cd build
cmake ${CMAKE_ARGS} \
    -DCMAKE_BUILD_TYPE=Release \
    -DBUILD_tests=OFF \
    -DBUILD_MCFLemonSolver=OFF \
    -DBUILD_SHARED_LIBS=ON \
    -DCMAKE_INSTALL_PREFIX=${PREFIX} \
    -DCMAKE_PREFIX_PATH=${PREFIX} \
    -DCMAKE_DISABLE_FIND_PACKAGE_CPLEX=ON \
    -DCMAKE_DISABLE_FIND_PACKAGE_GUROBI=ON \
    -DMILPSolver_CPLEX_RUNTIME=ON \
    -DMILPSolver_GUROBI_RUNTIME=ON \
    -DCMAKE_DISABLE_FIND_PACKAGE_PIPS=ON \
    -DCMAKE_DISABLE_FIND_PACKAGE_Torch=ON \
    -DHiGHS_ROOT=${PREFIX} \
    -DSCIP_ROOT=${PREFIX} \
    -DStOpt_ROOT=${PREFIX} \
    -DqpOASES_ROOT=${PREFIX} \
    -Dproxsuite_ROOT=${PREFIX} \
    -Dosqp_ROOT=${PREFIX} \
    -DCADICAL_ROOT=${PREFIX} \
    -DCMAKE_DISABLE_FIND_PACKAGE_MiniSat=ON \
    ..
cmake --build . --config Release -j ${CPU_COUNT}
