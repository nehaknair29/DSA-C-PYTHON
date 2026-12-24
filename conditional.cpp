//conditional statements using bool comparison result

#include <iostream>

int main(){
	int x = 5;
	bool comparisonResult = (x==5);
	if (comparisonResult){
		std::cout<<"X is equal to 5"<<std::endl;
	}
	else{
		std::cout<<"X is not equal to 5"<<std::endl;
	}
	
	return 0;
}

