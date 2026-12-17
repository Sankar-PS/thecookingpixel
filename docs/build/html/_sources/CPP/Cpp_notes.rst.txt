C++ notes
=========


.. toctree::
   :maxdepth: 2
   :caption: Contents:

   Containers
   Time

Arrays are Contiguous
    - Means there is no memory gaps between elements
    - Arrays will store in the **Stack** memory
        ``int[10]; // Store in Stack memory``
    - Pointer Arrays will store in the **Heap** memory
        ``int* b = new int[10]; // Store in the Heap memory``
    

Minumum & Maximum Capacity of Data Types
    - How to get the minimum and maximum capacity of a data type such as ``char``, ``int``, etc.. ?
    - We need to use the ``std::numeric_limits`` generic function to get.

.. code-block:: cpp

    using namespace std;
    
    cout << "minimum limit of a short: " << numeric_limits<short>::min() << endl;
    cout << "maximum limit of a short: " << numeric_limits<short>::max() << endl;

    cout << "minimum limit of an intiger: " << numeric_limits<int>::min() << endl;
    cout << "maximum limit of an intiger: " << numeric_limits<int>::max() << endl;

    cout << "minimum limit of a float: " << numeric_limits<float>::min() << endl;
    cout << "maximum limit of a float: " << numeric_limits<float>::max() << endl;

    cout << "minimum limit of a long: " << numeric_limits<long>::min() << endl;
    cout << "maximum limit of a long: " << numeric_limits<long>::max() << endl;

    cout << "minimum limit of a long long: " << numeric_limits<long long>::min() << endl;
    cout << "maximum limit of a long long: " << numeric_limits<long long>::max() << endl;

    cout << "minimum limit of a char: " << numeric_limits<char>::min() << endl;
    cout << "maximum limit of a char: " << numeric_limits<char>::max() << endl;

.. code-block:: cpp

    // the output
    minimum limit of a short: -32768
    maximum limit of a short: 32767
    minimum limit of an intiger: -2147483648
    maximum limit of an intiger: 2147483647
    minimum limit of a float: 1.17549e-38
    maximum limit of a float: 3.40282e+38
    minimum limit of a long: -2147483648
    maximum limit of a long: 2147483647
    minimum limit of a long long: -9223372036854775808
    maximum limit of a long long: 9223372036854775807
    minimum limit of a char: Ç
    maximum limit of a char:
