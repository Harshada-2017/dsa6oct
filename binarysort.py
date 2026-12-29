# def binary(arr,key):
#     low=0
#     high=len(arr)-1
    
#     while low<=high:
#         mid=(low+high)//2
        
#         if arr[mid]==key:
#             return mid
        
#         elif key<arr[mid]:
#             high=mid-1
            
#         else:
#             low=mid+1
            
#     return -1

# arr=[2,5,8,9]
# key=7
# result=binary(arr,key)
# if result!=-1:
#     print(result+1)
# else:
#     print("not found")
    
def binary(arr,key):
    low =0
    high=len(arr)-1
    
    while low<=high:
        mid=(low+high)//2
        
        if arr[mid]==key:
            return mid
        elif key<arr[mid]:
            high=mid-1
        else:
            low=mid+1
    return -1
arr=[10,20,30,40,50,60]
key=int(input("enter the element"))
result=binary(arr,key)
if result!=-1:
    print("Found at indes",result+1)
else:
    print("Not Found")
