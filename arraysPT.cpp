// placement training
#include <stdio.h>

int main() {
  int i,j,up=0,down=3,left=0,right=3;
  int a[4][4]={{1,2,3,4},{5,6,7,8},{9,10,11,12},{13,14,15,16}};
  while(up<=down && left<=right){
      for(i=left;i<=right;i++){
          printf("%d",a[up][i]);
          printf(" ");
      }
      up++;
      for(i=up;i<=down;i++){
          printf("%d",a[i][right]);
          printf(" ");
      }
      right--;
      if(up<=down){
          for(i=right;i>=left;i--){
              printf("%d",a[down][i]);
              printf(" ");
          }
          down--;
      }
      if(left<=right){
          for(i=down;i>=up;i--){
              printf("%d",a[i][left]);
              printf(" ");
          }
          left++;
      }
  }

  return 0;
}
