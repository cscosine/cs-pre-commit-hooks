cmake_minimum_required(VERSION 3.25)
project(sample VERSION 0.1.0 LANGUAGES CXX)

# Add the sources of a target, public headers and private sources.
function(sample_add_sources target)
  cs_target_sources(
    ${target}
    PUBLIC include/sample/first_header.hpp include/sample/second_header.hpp
    PRIVATE src/first_source_file.cpp src/second_source_file.cpp
  )
endfunction()
