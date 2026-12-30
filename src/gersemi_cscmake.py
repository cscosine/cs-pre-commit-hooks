"""gersemi extension: the signatures of the csCMake commands, so that gersemi lays out their keyword arguments.

gersemi loads it as ``extensions: [cscmake]`` (the module ``gersemi_cscmake``), installed with the ``gersemi-cscmake``
hook of this repository (README). A new or changed public ``cs_*`` command of csCMake updates its entry here, in a
release of this repository made before the csCMake release that uses it.
"""

_TARGET_SCOPES = ["PUBLIC", "PRIVATE", "INTERFACE"]

command_definitions = {
    "cs_initialize_project": {
        "one_value_keywords": [
            "NAMESPACE",
            "CXX_STANDARD",
            "DEFAULT_CONFIG_MAPPED",
            "MAPPED_TO",
            "CUSTOM_CONFIG",
            "BASED_ON",
            "POSTFIX",
            "INSTALL_RPATH",
            "POSITION_INDEPENDENT_CODE",
            "VERSION_COMPATIBILITY",
            "COVERAGE_MINIMUM_LINES",
            "COVERAGE_MINIMUM_BRANCHES",
        ],
        "multi_value_keywords": ["DEFAULT_CONFIG", "DEFAULT_COMPILE_PROFILES"],
    },
    "cs_add_library": {
        "front_positional_arguments": ["name"],
        "options": [
            "STATIC",
            "SHARED",
            "MODULE",
            "OBJECT",
            "INTERFACE",
            "IMPORTED",
            "ALIAS",
            "GLOBAL",
            "EXCLUDE_FROM_ALL",
        ],
    },
    "cs_add_executable": {
        "front_positional_arguments": ["name"],
        "options": ["WIN32", "MACOSX_BUNDLE", "EXCLUDE_FROM_ALL", "IMPORTED", "ALIAS", "GLOBAL"],
    },
    "cs_target_sources": {
        "front_positional_arguments": ["target"],
        "multi_value_keywords": [
            *_TARGET_SCOPES,
            "PRIVATE_INSTALL",
            "PUBLIC_INSTALL",
            "INTERFACE_INSTALL",
            "PRIVATE_INSTALL_ABSOLUTE_PATH",
            "PUBLIC_INSTALL_ABSOLUTE_PATH",
            "INTERFACE_INSTALL_ABSOLUTE_PATH",
        ],
    },
    "cs_target_link_libraries": {
        "front_positional_arguments": ["target"],
        "multi_value_keywords": _TARGET_SCOPES,
    },
    "cs_find_package": {
        "front_positional_arguments": ["target", "propagation", "package"],
        "options": ["EXACT", "QUIET", "REQUIRED", "CONFIG", "MODULE", "NO_MODULE", "GLOBAL", "NO_POLICY_SCOPE"],
        "multi_value_keywords": ["COMPONENTS", "OPTIONAL_COMPONENTS"],
    },
    "cs_install_target": {
        "front_positional_arguments": ["target"],
        "options": ["DEFAULT"],
        "one_value_keywords": ["COMPONENT"],
    },
    "cs_install_license": {
        "one_value_keywords": ["THIRD_PARTY", "SPDX", "VERSION", "URL"],
        "multi_value_keywords": ["FILES", "COVERS"],
    },
    "cs_target_check_installed_headers": {
        "front_positional_arguments": ["target"],
        "multi_value_keywords": ["COMPILE_PROFILES"],
    },
    "cs_target_use_openmp": {"front_positional_arguments": ["target", "scope"]},
    "cs_macos_deployment_target": {"front_positional_arguments": ["version"]},
    "cs_after_find_dependency": {"front_positional_arguments": ["package"]},
    "cs_add_after_find_hook": {"front_positional_arguments": ["package", "function"]},
    "cs_require_macos_deployment_target": {"front_positional_arguments": ["version"], "one_value_keywords": ["REASON"]},
    "cs_add_compile_profile_rule": {
        "one_value_keywords": ["PROFILE"],
        "multi_value_keywords": [
            "CONFIGS",
            "COMPILERS",
            "FRONTENDS",
            "PLATFORMS",
            "COMPILE_OPTIONS",
            "COMPILE_DEFINITIONS",
            "LINK_OPTIONS",
            "PROFILES",
        ],
    },
    "cs_target_use_compile_profiles": {"front_positional_arguments": ["target"]},
    "cs_deployment": {
        "front_positional_arguments": ["name"],
        "one_value_keywords": ["DESTINATION", "MSVC_RUNTIME", "LICENSES", "OWN_LICENSE"],
        "multi_value_keywords": [
            "TARGETS",
            "PLUGINS",
            "FILES",
            "DIRECTORY",
            "CONFIGS",
            "EXCLUDE_REGEXES",
            "DIRECTORIES",
        ],
    },
    "cs_target_runtime_environment": {
        "front_positional_arguments": ["target"],
        "one_value_keywords": ["DEBUGGER_PATH"],
        "multi_value_keywords": ["PATH", "SET"],
    },
}
