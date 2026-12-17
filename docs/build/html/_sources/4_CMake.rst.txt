CMake Notes
===========

.. confval:: project()

    - ``project`` in a cmake is a ``solution`` in visual studio.
    - we need to set the project as

        .. code-block:: cmake
            
            project(my_openGL_project)

    - we can get the project name later in the cmake using ``PROJECT_NAME`` variable.
    
    >>> message("my project name is: ${PROJECT_NAME}")
    my project name is: my_openGL_project

.. confval:: target

    - ``target`` in a cmake is ``.vcxproj project`` in visual studio's solution.
    - A single cmake ``project`` can contain multiple ``targets``.
    - we need to set the target in the ``add_executable`` command.

        .. code-block:: cmake

            add_executable(OpenGL_GameEngine src/main.cpp)

    - The **target's name OpenGL_GameEngine** is very important for the entire cmake project. 
      Because we need to use the exact same name when linking any libraries to that.

      for example like below:
      
        .. code-block:: cmake

            target_link_libraries(OpenGL_GameEngine
                glfw 
                glew_s
            )

.. confval:: add_executable()

    If we want to compile our project as a an executable file, then we need to use the 
    ``add_executable`` command.

    .. code-block:: cmake

        add_executable(${TARGET_NAME} src/main.cpp)

.. note::
    The most important thing to remember when building and linking a 
    C++ project is

    Build time
        ``.lib`` **Static library** or import library used by the linker.
        the entire code of the static library will be integrated into the exe when compiling.
        so no need to copy that library to the location where the ``.exe`` file exits.

    Runtime
        ``.exe`` our executable file.
        ``.dll`` **dynamic library** Required at runtime for dynamically linked libraries.
        The code of the ``dll`` library won't copy into the exe when building it, so
        We should manually copy the ``dll`` file to the location where the ``exe`` file exits.

.. confval:: message()

    We can print comments using ``message`` command like below

    .. code-block:: cmake

        message("Current build dir: ${CMAKE_CURRENT_BINARY_DIR}")

.. confval:: CMAKE_CURRENT_BINARY_DIR

    This will be used get the current build directory.
    for example we commonly specify the build dir when building 
    the cmake like ``cmake -S . -B build`` here the source cmakelists.txt 
    is taking from the current dir ``.`` (dot means current dir), and  
    all the build outputs will be stored in the ``build`` folder. 
    so the ``CMAKE_CURRENT_BINARY_DIR``

.. confval:: add_subdirectory()
    
   ``add_subdirectory(thirdparty/glfw-3.4)`` will be used to execute the cmakelists.txt from that given `thirdparty/glfw-3.4` directory.

    .. tip::
        we can add the output of the above build in a specific directory like below

        .. code-block:: cmake
            
            add_subdirectory(thirdparty/glfw-3.4 "${CMAKE_CURRENT_BINARY_DIR}/glfw_build")

