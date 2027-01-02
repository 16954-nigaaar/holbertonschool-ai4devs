#include <stdio.h>

void greet(const char *name)
{
    printf("Hello, %s\n", name);
    printf("Welcome to the program\n");
}

int main(void)
{
    const char *name = "Nigar";

    greet(name);
    return (0);
}
