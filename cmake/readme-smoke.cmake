if (NOT DEFINED MCGS_EXECUTABLE)
    message(FATAL_ERROR "MCGS_EXECUTABLE was not provided")
endif()

execute_process(
    COMMAND "${MCGS_EXECUTABLE}" "[clobber_1xn] XOXOXO {B, W}"
    RESULT_VARIABLE result
    OUTPUT_VARIABLE output
    ERROR_VARIABLE error_output
)

if (NOT result EQUAL 0)
    message(FATAL_ERROR "README example failed:\n${output}${error_output}")
endif()

if (NOT output MATCHES "Status: COMPLETED")
    message(FATAL_ERROR
        "README example did not report a completed solve:\n${output}")
endif()

message(STATUS "README example completed successfully")
