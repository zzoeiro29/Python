def solution(args):
    args_string = ""
    for i in range(0, len(args)):
        temp = str(args[i])
        args_string += temp
        for j in range(i + 1 , len(args)):
            temp2 = str(args[j])
            if args[j] > args[i] and args[j] < args[j + 1]:
                args_string += "-"
            args_string += temp2
    return args_string
print(solution([-6,-3,-2,-1,0,1,3,4,5,7,8,9,10,11,14,15,17,18,19,20]))