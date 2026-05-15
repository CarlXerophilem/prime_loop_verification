#include <iostream>
#include <cstdio>

/*
Cycle Searcher Program
This program investigates the generalized Collatz conjecture proposed by Zhang Zhongfu and Yang Shiming. 
It tests the first 100 primes as $p_{n+1}$ against initial values up to 100,000. 
For each value, it performs 10,000 iterations to allow the trajectory to settle into a potential cycle. 
If the trajectory does not match a previously identified cycle, 
the program captures the next 50 iterates and compares them to detect new periodic loops.
'''
*/

// Function prototypes
// Returns the value of x after iteration.
int iterate (int x);
// Checks whether or not a value is already within a known cycle.
bool isinloop(int x);

const int maxfound=10; // Maximum number of cycles we can hold for each p_n+1.
int found [maxfound];
int foundind=0;

// List of primes used to test various cases.
int primes [100]={2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419, 421, 431, 433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499, 503, 509, 521, 523, 541};

int n; // Holds the number of the prime we are currently testing.

int main()
{
    // The number of iterations before we check for periodicity.
    // The maximum length of a cycle that the program will detect.
    // The value up to which we check for trajectories.
    const int beginits = 10000, maxlength = 50, maxcheck = 100000;
    cout << "Cycle Searcher" << endl;

    // x is the current value of our number, loop stores values when we look for a cycle.
    int x; int loop [maxlength];

    // We use a for loop over the first 100 cases of p_n.
    for (n=1; n<100; n++){
        foundind=0; // Set number of cycles found for this p_n to 0.
        cout << endl << primes [n] << ":" << endl;
        
        // Now we iterate over all x_0 (called a) up to our maximum value.
        for(int a=2; a<maxcheck; a++)
        {
            x=a; // Set x to its initial value a
            // We use another loop to calculate the first beginits iterations.
            for(int b=0; b<beginits; b++)
            {
                // When x is not already in a detected cycle, we iterate it.
                if (!isinloop(x))
                    x=iterate (x);
                else
                {
                    // When in a previously detected cycle, we stop calculating
                    // and move on to a new number.
                    b=beginits;
                }
            }

            // If we didn't enter a known cycle, look to see if current trajectory is cyclic.
            if (!isinloop(x))
            {
                // We take the first maxlength iterates and check if any are equal.
                for(int b=0; b<maxlength; b++)
                {
                    loop[b]=x; // Stores the current iterate in loop.
                    x=iterate(x); // Then calculates the next one.
                    
                    for(int c=0; c<=b; c++)
                    {
                        if (x==loop [c])
                        {
                            b=maxlength;
                            found [foundind]=x;
                            foundind++;
                        }
                    }
                }
            }
        }

        if (foundind==0)
            cout << "No cycles found." << endl;
            
        for(int a=0; a<foundind; a++)
        {
            x=found [a];
            for(int b=0; b<10; b++)
            {
                cout << x << ", ";
                x=iterate(x);
            }
            cout << char(8) << char (8) << "..."; // Cleans up the output.
            cout << endl;
        }
    }
    return 0;
}

int iterate (int x)
{
    x=primes [n] *x+1; // Multiply by p_n+1 and add one
    for(int i=0; i<n; i++)
    {
        while (x%primes [i]==0) // Divide out by all primes <= p_n
            x=x/primes [i];
    }
    return x;
}

bool isinloop(int x)
{
    // Handle overflow or negative values as pseudo-cycles to ignore them.
    if (x<=0)
        return true;
    for(int i=0; i<foundind; i++)
    {
        if (found [i]==x)
            return true;
    }
    return false;
}