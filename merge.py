
def merge_sort(arr):
    if len(arr)<=1:
        return arr

    mid=len(arr)//2

    left=arr[:mid]
    right=arr[mid:]

    left=merge_sort(left)
    right=merge_sort(right)

    return merge(left,right)


def merge(left,right):
    result=[]
    i=0
    j=0

    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


arr=list(map(int,input("Enter array elements: ").split()))

result=merge_sort(arr)

print("Sorted array:",result)

def linear(arr,key):
    for i in range(len(arr)):
        if arr[i]==key:
            return i

    return -1


arr=list(map(int,input("Enter array elements: ").split()))

key=int(input("Enter element to search: "))

result=linear(arr,key)

if result!=-1:
    print("Element found at position:",result+1)
else:
    print("Not found")
