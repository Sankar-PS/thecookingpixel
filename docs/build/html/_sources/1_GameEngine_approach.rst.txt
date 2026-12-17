
Light Years Game Engine Practice Notes
====================================================

These are my personal notes while learning C++ 
by watching `JingtianLi's Learn C++ and make a Game from Scratch <https://www.udemy.com/course/complete-game-development-series-04-making-a-game-with-c/?couponCode=KEEPLEARNING>`_


Application Class
-----------------

It creates a base class for the entire game engine.
It contains important methods such as 

``Run()``
It will open the window.
Creates a time loop and take care about FPS

``Render()``
Render the main content in the sf::RenderWindow.

``Tick()``
based on the FPS it will call the updates of the game.

.. uml::

   @startuml

   class Application {
       - m_window : RenderWindow
       - m_frameRate : float
       + Run() : void
       + Update() : void
       + Render() : void
   }

   class RenderWindow {
       + Create() : bool
       + Clear() : void
       + Display() : void
   }

   class Game {
       + Initialize() : void
       + Update() : void
   }

   Application *-- RenderWindow
   Application --> Game

   @enduml


.. uml::

    @startjson
    {
    "firstName": "John",
    "lastName": "Smith",
    "isAlive": true,
    "age": 27,
    "address": {
        "streetAddress": "21 2nd Street",
        "city": "New York",
        "state": "NY",
        "postalCode": "10021-3100"
    },
    "phoneNumbers": [
        {
        "type": "home",
        "number": "212 555-1234"
        },
        {
        "type": "office",
        "number": "646 555-4567"
        }
    ],
    "children": [],
    "spouse": null
    }
    @endjson

.. uml::

    @startuml OpenGL_Ecosystem

    title OpenGL Ecosystem - Responsibilities and Architecture

    skinparam componentStyle rectangle
    skinparam packageStyle rectangle
    skinparam shadowing false
    skinparam defaultFontSize 13

    actor "Application Developer" as Developer

    package "OpenGL Standardization" {
        component "Khronos Group" as Khronos
        component "OpenGL Specification" as Specification
        component "OpenGL Registry" as Registry
    }

    package "Application Development" {
        component "C++ Application" as Application
        component "OpenGL Header Files" as Headers
        component "GLEW / GLAD" as Loader
        component "GLFW" as GLFW
    }

    package "GPU Vendor Implementations" {
        package "NVIDIA" {
            component "NVIDIA OpenGL Driver" as NvidiaDriver
            component "NVIDIA GPU" as NvidiaGPU
        }

        package "AMD" {
            component "AMD OpenGL Driver" as AmdDriver
            component "AMD GPU" as AmdGPU
        }

        package "Intel" {
            component "Intel OpenGL Driver" as IntelDriver
            component "Intel GPU" as IntelGPU
        }
    }

    Developer --> Application : Writes graphics application

    Khronos --> Specification : Defines API behavior
    Khronos --> Registry : Maintains API definitions,\nheaders and extensions

    Specification ..> Headers : API declarations
    Registry ..> Loader : Function definitions\nand extension metadata

    Headers --> Application : Function declarations\nand constants
    Loader --> Application : Runtime function loading
    GLFW --> Application : Window and context creation

    Specification ..> NvidiaDriver : Implementation must\nconform to specification
    Specification ..> AmdDriver : Implementation must\nconform to specification
    Specification ..> IntelDriver : Implementation must\nconform to specification

    Application --> NvidiaDriver : OpenGL API calls
    Application --> AmdDriver : OpenGL API calls
    Application --> IntelDriver : OpenGL API calls

    NvidiaDriver --> NvidiaGPU : Hardware commands
    AmdDriver --> AmdGPU : Hardware commands
    IntelDriver --> IntelGPU : Hardware commands

    note bottom of Khronos
    Khronos defines and maintains
    the OpenGL API specification.
    It does not implement every
    vendor's graphics driver.
    end note

    note bottom of Loader
    GLEW and GLAD are function
    loading libraries.

    They are not OpenGL drivers.
    end note

    note bottom of NvidiaDriver
    Vendor drivers implement the
    OpenGL API for their hardware.
    end note

    @enduml

.. uml::

    @startuml CPP_Compilation_Pipeline

    title C++ Compilation and Linking Pipeline

    skinparam shadowing false
    skinparam activity {
        BackgroundColor #E8F1FA
        BorderColor #315A7D
        DiamondBackgroundColor #FFF2CC
        DiamondBorderColor #B7950B
        ArrowColor #555555
    }

    start

    :Write C++ source code;
    note right
    main.cpp

    #include <GL/glew.h>

    int main()
    {
        glClear(GL_COLOR_BUFFER_BIT);
    }
    end note

    :Preprocessor;

    note right
    Processes:
    - #include
    - #define
    - #ifdef
    - #ifndef
    - Conditional compilation

    Expands macros and includes
    header contents.

    Does NOT insert the actual
    driver implementation.
    end note

    :Preprocessed source code;

    :Compiler;

    note right
    Compiler:
    - Checks syntax
    - Performs type checking
    - Generates machine code
    - Creates object file

    Example:
    main.obj
    end note

    :Object file generated;

    :Linker;

    note right
    Linker:
    - Resolves external symbols
    - Links static libraries
    - Processes import libraries
    - Creates executable

    Example:
    Game.exe
    end note

    :Executable generated;

    note right
    Executable may contain:
    - Machine instructions
    - Imported DLL references
    - Relocation information
    - Other executable metadata
    end note

    stop

    @enduml

.. uml::

    @startuml OpenGL_Declaration_Implementation

    title OpenGL - API Declaration vs Vendor Implementation

    skinparam classAttributeIconSize 0
    skinparam shadowing false

    package "Khronos OpenGL API" {

        class "OpenGL Header" as Header {
            +typedef unsigned int GLbitfield
            +void glClear(GLbitfield mask)
            +void glCreateShader(GLenum type)
            --
            Function declarations
            Constants
            Data types
        }

        class "OpenGL Specification" as Spec {
            +Defines glClear behavior
            +Defines glCreateShader behavior
            +Defines API requirements
            +Defines supported versions
        }

        Header ..> Spec : Represents API declarations
    }

    package "NVIDIA Implementation" {

        class "NVIDIA OpenGL Driver" as Nvidia {
            +glClear implementation
            +glCreateShader implementation
            +Shader compiler
            +Command submission
            --
            Proprietary implementation
        }

        class "NVIDIA GPU" as NvidiaGPU {
            +Executes GPU commands
            +Graphics processing
        }

        Nvidia --> NvidiaGPU : Submits hardware commands
    }

    package "AMD Implementation" {

        class "Mesa RadeonSI Driver" as AMD {
            +glClear implementation
            +glCreateShader implementation
            +Shader compiler
            +Command submission
            --
            Open-source implementation
        }

        class "AMD GPU" as AMDGPU {
            +Executes GPU commands
            +Graphics processing
        }

        AMD --> AMDGPU : Submits hardware commands
    }

    package "Intel Implementation" {

        class "Mesa Intel Driver" as Intel {
            +OpenGL implementation
            +Shader compiler
            +Command submission
            --
            Open-source implementation
        }

        class "Intel GPU" as IntelGPU {
            +Executes GPU commands
            +Graphics processing
        }

        Intel --> IntelGPU : Submits hardware commands
    }

    Header ..> Nvidia : Declares API used by application
    Header ..> AMD : Declares API used by application
    Header ..> Intel : Declares API used by application

    Spec ..> Nvidia : Must conform to supported API
    Spec ..> AMD : Must conform to supported API
    Spec ..> Intel : Must conform to supported API

    note bottom of Header
    Header declaration is not the
    actual driver implementation.
    end note

    note bottom of Nvidia
    Actual NVIDIA driver internals
    are generally proprietary.
    end note

    note bottom of AMD
    Mesa provides source code for
    its AMD RadeonSI implementation.
    end note

    @enduml

.. uml::

    @startuml OpenGL_Runtime_Execution

    title OpenGL Runtime Execution - Application to GPU

    autonumber
    skinparam shadowing false
    skinparam sequenceMessageAlign center
    skinparam responseMessageBelowArrow true

    actor User

    participant "C++ Application" as App
    participant "GLFW" as GLFW
    participant "OpenGL Loader\n(GLEW)" as GLEW
    participant "Operating System\nDynamic Loader" as OS
    participant "OpenGL Driver" as Driver
    participant "GPU Command Processor" as CommandProcessor
    participant "GPU Hardware" as GPU

    == Application Startup ==

    User -> App : Launch application
    activate App

    App -> OS : Load executable and dependencies
    activate OS

    OS -> OS : Map executable into memory
    OS -> OS : Load required shared libraries / DLLs

    OS --> App : Application ready
    deactivate OS

    == OpenGL Context Creation ==

    App -> GLFW : glfwInit()
    activate GLFW
    GLFW --> App : Initialization successful

    App -> GLFW : glfwCreateWindow(...)
    GLFW -> OS : Create native window
    GLFW -> Driver : Request OpenGL context
    Driver --> GLFW : OpenGL context created
    GLFW --> App : Return GLFWwindow*

    deactivate GLFW

    note over App,Driver
    A valid OpenGL context is required
    before loading and using OpenGL
    functions through the loader.
    end note

    == OpenGL Function Loading ==

    App -> GLEW : glewInit()
    activate GLEW

    GLEW -> Driver : Request OpenGL function addresses
    Driver --> GLEW : Return function addresses

    GLEW -> GLEW : Store function pointers
    GLEW --> App : Initialization successful

    deactivate GLEW

    == OpenGL Rendering ==

    loop Every rendering iteration

        App -> GLFW : glfwPollEvents()
        GLFW --> App : Processed window events

        App -> App : Update application state

        App -> Driver : glClear(GL_COLOR_BUFFER_BIT)
        activate Driver

        Driver -> Driver : Validate OpenGL state
        Driver -> Driver : Prepare GPU commands

        Driver -> CommandProcessor : Submit command buffer
        activate CommandProcessor

        CommandProcessor -> GPU : Execute graphics commands
        activate GPU

        GPU --> CommandProcessor : Processing progresses
        deactivate GPU

        CommandProcessor --> Driver : Submission / completion progress
        deactivate CommandProcessor

        Driver --> App : Return from API call
        deactivate Driver

        App -> GLFW : glfwSwapBuffers(window)
        GLFW -> OS : Present rendered framebuffer
        OS --> GLFW : Presentation request handled
        GLFW --> App : Return

    end

    == Application Shutdown ==

    App -> GLFW : glfwTerminate()
    GLFW --> App : Resources released

    App --> User : Application exits
    deactivate App

    note over Driver,GPU
    GPU execution is generally asynchronous.

    Returning from an OpenGL call does not
    necessarily mean that the GPU has finished
    executing the submitted commands.
    end note

    @enduml


.. uml::

    @startuml OpenGL_Function_Pointer_Loading

    title OpenGL Function Pointer - Dynamic Loading Mechanism

    autonumber
    skinparam shadowing false

    actor Developer
    participant "C++ Application" as App
    participant "GLEW Header" as Header
    participant "GLEW Library" as GLEW
    participant "OpenGL Context" as Context
    participant "OpenGL Driver" as Driver

    == Compile Time ==

    Developer -> App : Write glCreateShader(...)

    App -> Header : Include <GL/glew.h>

    Header -> Header : Declare function pointer type

    note right of Header
    Conceptual example:

    typedef GLuint
    (*PFNGLCREATESHADERPROC)
    (GLenum type);

    Creates a function pointer type.
    end note

    Header -> Header : Declare function pointer variable

    note right of Header
    Conceptual example:

    PFNGLCREATESHADERPROC
    glCreateShaderPtr;
    end note

    Header --> App : Provide declarations and macros

    == Runtime Initialization ==

    App -> Context : Create and activate OpenGL context
    Context --> App : Context available

    App -> GLEW : glewInit()

    activate GLEW

    GLEW -> Driver : Request address of glCreateShader
    activate Driver

    Driver -> Driver : Locate supported implementation
    Driver --> GLEW : Return function address

    deactivate Driver

    GLEW -> GLEW : Store address in function pointer

    note right of GLEW
    Conceptual assignment:

    glCreateShaderPtr =
        returnedAddress;
    end note

    GLEW --> App : Initialization complete

    deactivate GLEW

    == Function Invocation ==

    App -> GLEW : glCreateShader(GL_VERTEX_SHADER)

    GLEW -> GLEW : Resolve API name to function pointer

    GLEW -> Driver : Invoke function through pointer

    activate Driver
    Driver -> Driver : Execute OpenGL implementation
    Driver --> GLEW : Return shader object ID
    deactivate Driver

    GLEW --> App : Return shader object ID

    note over App,Driver
    The actual GLEW implementation uses
    generated declarations, macros and
    platform-specific loading mechanisms.

    This sequence illustrates the
    underlying concept.
    end note

    @enduml


.. uml::

    @startuml Function_Pointer_Typedef

    title Function Pointer - Understanding typedef

    skinparam shadowing false
    skinparam classAttributeIconSize 0

    class "Function Declaration" as Declaration {
        +void glClear(unsigned int mask)
    }

    class "Function Pointer Type" as PointerType {
        +typedef void (*PFNGLCLEARPROC)(unsigned int)
    }

    class "Function Pointer Variable" as PointerVariable {
        +PFNGLCLEARPROC glClearPtr
        +glClearPtr = functionAddress
    }

    class "Function Implementation" as Implementation {
        +void glClear(unsigned int mask)
        --
        Actual implementation
    }

    Declaration ..> PointerType : Same function signature
    PointerType ..> PointerVariable : Defines variable type
    Implementation --> PointerVariable : Address stored

    note bottom of PointerType
    typedef creates a type alias.

    It does not create a function.
    It does not implement a function.
    It does not obtain a function address.
    end note

    note bottom of PointerVariable
    A function pointer stores
    the address of a callable function.
    end note

    @enduml


.. uml::

    @startuml Windows_OpenGL_Linking_Loading

    title Windows OpenGL - Direct Linking vs Runtime Loading

    skinparam shadowing false
    skinparam componentStyle rectangle
    skinparam packageStyle rectangle

    package "Application Build Time" {

        component "C++ Application\n(main.cpp)" as App
        component "OpenGL Header\n(glew.h)" as Header
        component "GLEW Import Library\n(glew32.lib)" as GLEWLib
        component "Windows OpenGL Import Library\n(opengl32.lib)" as OpenGLLib
        component "Linker" as Linker

        App --> Header : Include declarations
        App --> GLEWLib : Link GLEW
        App --> OpenGLLib : Link OpenGL 1.1 imports

        GLEWLib --> Linker : Library symbols
        OpenGLLib --> Linker : DLL import symbols
        App --> Linker : Object files

        Linker --> Linker : Resolve link-time symbols

        artifact "Game.exe" as EXE
    }

    package "Application Runtime" {

        component "Windows Loader" as WindowsLoader

        component "opengl32.dll" as OpenGLDLL
        component "glew32.dll" as GLEWDLL

        component "OpenGL Driver\nVendor implementation" as Driver

        component "wglGetProcAddress()" as WGL

        component "GPU Hardware" as GPU

        EXE --> WindowsLoader : Start executable

        WindowsLoader --> GLEWDLL : Load dependency
        WindowsLoader --> OpenGLDLL : Load dependency

        OpenGLDLL --> Driver : OpenGL dispatch

        GLEWDLL --> WGL : Obtain modern function addresses
        WGL --> Driver : Query active implementation

        Driver --> WGL : Return function address
        WGL --> GLEWDLL : Return function address

        GLEWDLL --> EXE : Store function pointers

        EXE --> OpenGLDLL : Call glClear()
        EXE --> GLEWDLL : Call modern OpenGL function

        Driver --> GPU : Submit hardware commands
    }

    note bottom of OpenGLLib
    opengl32.lib is an import library.

    It helps the linker establish
    references to opengl32.dll exports.
    end note

    note bottom of WGL
    wglGetProcAddress() obtains
    addresses of supported OpenGL
    functions from the active context.

    It requires a valid current
    OpenGL context.
    end note

    note bottom of GPU
    The GPU executes hardware commands,
    not C++ function calls.
    end note

    @enduml


.. uml::

    @startuml GPU_Driver_Implementations

    title GPU Vendors - OpenGL Driver Implementations

    skinparam shadowing false
    skinparam componentStyle rectangle

    package "OpenGL Standard" {
        component "Khronos Group" as Khronos
        component "OpenGL Specification" as Spec
    }

    package "NVIDIA Ecosystem" {
        component "NVIDIA OpenGL Driver" as NvidiaDriver
        component "NVIDIA GPU Hardware" as NvidiaGPU

        artifact "Proprietary Driver Source" as NvidiaSource

        NvidiaDriver --> NvidiaGPU
        NvidiaSource ..> NvidiaDriver : Internal implementation\nnot generally public
    }

    package "AMD Ecosystem" {
        component "Mesa RadeonSI" as RadeonSI
        component "AMD Kernel Driver" as AmdKernel
        component "AMD GPU Hardware" as AmdGPU

        artifact "Mesa Source Code" as MesaSource

        MesaSource ..> RadeonSI : Open-source implementation
        RadeonSI --> AmdKernel : Kernel interface
        AmdKernel --> AmdGPU
    }

    package "Intel Ecosystem" {
        component "Mesa Intel Driver" as IntelDriver
        component "Intel Kernel Driver" as IntelKernel
        component "Intel GPU Hardware" as IntelGPU

        artifact "Mesa Source Code" as IntelSource

        IntelSource ..> IntelDriver : Open-source implementation
        IntelDriver --> IntelKernel
        IntelKernel --> IntelGPU
    }

    Spec ..> NvidiaDriver : API requirements
    Spec ..> RadeonSI : API requirements
    Spec ..> IntelDriver : API requirements

    note bottom of Khronos
    Khronos specifies API behavior.
    Vendors implement the API.
    end note

    note bottom of MesaSource
    Mesa is an open-source graphics
    driver project.

    Its source includes OpenGL
    implementations for multiple GPUs.
    end note

    note bottom of NvidiaSource
    NVIDIA's complete graphics
    driver implementation is
    generally not publicly available.

    Some NVIDIA components and
    related projects are open-source.
    end note

    @enduml
