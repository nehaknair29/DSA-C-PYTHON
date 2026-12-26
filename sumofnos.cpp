// Program to ask uer to enter numbers till the user enters 0 and then display the sum fo all these numbers

#include <iostream>
#include <conio.h>

int main(){
	float num, sum = 0;
	do{
		std::cout<<"Enter a number:";
		std::cin>>num;
		sum += num;
	}
	while(num!=0);
	std::cout<<"\nSum = "<<sum;
	
	getch();
	
	return 0;
}
