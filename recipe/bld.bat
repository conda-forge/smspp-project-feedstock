:: the whole umbrella is built once, and every output installs its part;
:: MCFLemonSolver needs abLEMON, which conda-forge does not have yet;
:: CPLEX and Gurobi are opened at run time by the releases of MILPSolver
:: that can, and are not looked for otherwise; SCIP is left out, see
:: meta.yaml
mkdir build
cd build
cmake %CMAKE_ARGS% ^
    -DOpenMP_RUNTIME_MSVC="llvm" ^
    -DBUILD_tests=OFF ^
    -DBUILD_MCFLemonSolver=OFF ^
    -DBUILD_SHARED_LIBS=OFF ^
    -DCMAKE_INSTALL_PREFIX=%LIBRARY_PREFIX% ^
    -DCMAKE_PREFIX_PATH=%LIBRARY_PREFIX% ^
    -DCMAKE_DISABLE_FIND_PACKAGE_CPLEX=ON ^
    -DCMAKE_DISABLE_FIND_PACKAGE_GUROBI=ON ^
    -DMILPSolver_CPLEX_RUNTIME=ON ^
    -DMILPSolver_GUROBI_RUNTIME=ON ^
    -DCMAKE_DISABLE_FIND_PACKAGE_SCIP=ON ^
    -DCMAKE_DISABLE_FIND_PACKAGE_PIPS=ON ^
    -DCMAKE_DISABLE_FIND_PACKAGE_Torch=ON ^
    -DHiGHS_ROOT=%LIBRARY_PREFIX% ^
    -DStOpt_ROOT=%LIBRARY_PREFIX% ^
    -DqpOASES_ROOT=%LIBRARY_PREFIX% ^
    -Dproxsuite_ROOT=%LIBRARY_PREFIX% ^
    -Dosqp_ROOT=%LIBRARY_PREFIX% ^
    -DCMAKE_DISABLE_FIND_PACKAGE_CaDiCaL=ON ^
    -DCMAKE_DISABLE_FIND_PACKAGE_MiniSat=ON ^
    ..
if %ERRORLEVEL% neq 0 (type CMakeError.log && exit 1)

cmake --build . --config Release -j%CPU_COUNT%
if %ERRORLEVEL% neq 0 exit %ERRORLEVEL%
