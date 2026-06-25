import array as arr
#create an array
array_num=arr.array('i',[1,2,3,5,3,7,9,3])
print("original array:"+str(array_num))
print("orginal of occurences of the number 3 in the said array :"+str(array_num.count(3)))
array_num.reverse()
print("reverse the order of the items :")
print(str(array_num))