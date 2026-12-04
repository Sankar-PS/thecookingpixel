Usefull SFML commands
=====================

* These are Usefull SFML commands we will commonly use in this tutorial

.. This is a normal text paragraph. The next paragraph is a code sample::

..    It is not processed in any way, except
..    that the indentation is removed.

..    It can span multiple lines.

.. This is a normal text paragraph again.

sf::RenderWindow
----------------

    The main render window to display the graphics

    .. code-block:: cpp

        sf::RenderWindow	m_renderWindow;
    
    We need to give the window width and height, title of the window
    like below

    .. code-block:: cpp

         m_renderWindow { sf::VideoMode(600, 900), "MyWindow" }
    
    .. confval:: .pollEvent(& sf::Event)

        It will collect the user inputs as event and store it in the ``sf::Event``
    
    .. confval:: .isOpen()

        If window opens it will return true


sf::VideoMode
-------------

    It will construct VideoMode with height and width, we need to supply this to ``sf::RenderWindow``
    like below 

    .. code-block:: cpp

         m_renderWindow { sf::VideoMode(600, 900), "MyWindow" }
    
sf::Clock
---------

    It will elapse time.

    .. confval:: .restart()

        It will return ``sf::Time``.
        Restart the current time and set to zero

    .. confval:: .restart().asSeconds()

        return the time in seconds

