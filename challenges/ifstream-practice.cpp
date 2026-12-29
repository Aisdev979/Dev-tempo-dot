#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main(){
  ifstream file("./text.txt");
  if(!file.is_open()){
    cout << "Error" << endl;
    return 1;
  }
  string line;
  cout << "here " << endl;
  while (getline(file,line)){
    cout << line << endl;
  } 
  file.close();
  return 0;
}
