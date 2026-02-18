#include <stdio.h>

int main() {

    //Pointers
    int x = 5;

    int *x = 50;
    int *p = &x;

    return 0;

    //Pass by value

    int x = 50;
    int y = x;

    x = 60;
    printf(y); //50

    //Pass by reference

    int a = 50;
    int *b = &a;

    a = 60;
    printf(b); //60
}

