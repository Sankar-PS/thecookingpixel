OpenGL commands
===============

GLFW methods
-------------

- glfwInit()
- glfwCreateWindow()
- glfwTerminate()
- glfwMakeContextCurrent()
- glfwSwapBuffers()
- glfwPollEvents()
- glfwWindowHint()
    - GLFW_CONTEXT_VERSION_MAJOR
    - GLFW_CONTEXT_VERSION_MINOR
    - GLFW_OPENGL_PROFILE
    - GLFW_OPENGL_CORE_PROFILE


GLEW methods
------------

- glewInit()
- GLEW_OK
- glCompileShader()
    - glShaderSource()
    - glCreateShader(GL_VERTEX_SHADER)
    - glCreateShader(GL_FRAGMENT_SHADER)
    - glShaderiv()
        - glGetShaderInfoLog()
        - GL_COMPILE_STATUS
- glCreateProgram()
- glAttachShader()
- glLinkProgram()
- glGetProgramiv()
- glDeleteShader()
- glGenBuffers()
- glBindBuffer()
- glBufferData()
- glGenVertexArrays()
- glBindVertexArray()
- glVertexAttribPointer()
- glEnableVertexAttribArray()
- glClearColor()
- glClear(GL_COLOR_BUFFER_BIT)
- glUseProgram()
- glDrawArrays(GL_TRIANGLES)