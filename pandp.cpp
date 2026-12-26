//
#include <iostream>

int main() {
	int a = 50, b = 12, sum = 10;
	sum += a + b;
	a++;
	b--;
	std::cout<<a%b<<"\t"<<a/b<<"\t"<<sum;
	sum += a++ + b++;
	std::cout<<a<<"\t"<<b<<"\t"<<sum;
	
	return 0;
}
