// program to display a triangle of '*' using for loop within a for loop
#include <iostream>
#include <conio.h>

int main() {
	for(int x=1; x<=9; x++){
		for(int y=1; y<=x; y++){
			std::cout<<"*";
		}
		std::cout<<std::endl;
	}
	
	getch();
	
	return 0;
}
