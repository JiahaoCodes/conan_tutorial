from conan import ConanFile
from conan.tools.cmake import cmake_layout


class CompressorRecipe(ConanFile):
    settings = "os", "compiler", "build_type", "arch"
    generators = "CMakeToolchain", "CMakeDeps"

    def requirements(self):
        self.requires("zlib/1.3.1")
        self.requires("spdlog/1.17.0")

    def configure(self):
        # spdlog 默认是静态编译库，这里强制使用动态库（DLL）
        self.options["spdlog/*"].shared = True
        self.options["spdlog/*"].header_only = False

    def build_requirements(self):
        self.tool_requires("cmake/3.27.9")

    def layout(self):
        cmake_layout(self)