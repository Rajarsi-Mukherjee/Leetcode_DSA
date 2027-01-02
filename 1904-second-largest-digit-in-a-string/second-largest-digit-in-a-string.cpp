class Solution {
public:
    int secondHighest(string s) {
            int n=s.size();
      int first_high=-1;
      int second_high=-1;
       for(int i=0;i<n;i++)  {
          if(isdigit(s[i])){
            int num=s[i]-'0';
            if(first_high< num){
                second_high=first_high;
                first_high=num;
            }
            else if(num > second_high &&  num <first_high){
                second_high=num;
            }
          }
       }
       return second_high; 
    }
};