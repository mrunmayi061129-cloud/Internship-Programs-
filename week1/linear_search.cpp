#include<iostream>
using namespace std;
int main() 
{
    int n,i,key;
    
    cout<<"Enter number of elements:";
    cin >> n;
    
    int arr[n];
    cout<<"Enter the elements for array: ";
    for (i=0;i<n;i++)
    {
        cin >> arr[i];
    }
    
    cout<<"Enter the element to search: ";
    cin>>key;

    for(i=0; i<n; i++)
    {
        if (arr[i] == key)
        { 
            cout<<"Key found at position: "<< i+1;
            return 0;
        }
    }    
    cout<<"Key not found";
    return 0;
}
