// Program to enter numbers till 0 is not entered.
#include <iostream>
#include <conio.h>

int main() {
	int NUM = 100;
	std::cout<<"Enter numbers: to stop enter 0\n";
	while(NUM!=0){
		std::cin>>NUM;
	}
	
}
