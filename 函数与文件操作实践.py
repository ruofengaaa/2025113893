def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        return '除数不能为零'
    return a/b
def pow(a,b):
    return a**b
def nth_root(a,b):
    if b==0:
        return '开方次数不能为零'
    return a**(1/b)
history={}
operators={'+':add,
           '-':sub,
           '*':mul,
           '/':div,
           '^':pow,
           '#':nth_root}
def cal(expr):
    expr=expr.replace(" ","")
    for op in operators:
        if op in expr:
            a,b=expr.split(op)
            return operators[op](float(a),float(b))
    return '运算符错误，请输入正确运算符'
while True:
    choose=input('1.进行计算\n2.查询记录\n3.退出\n请选择:')
    if choose=="1":
        shu=input('请输入代数式,如3+8,按q退出:')
        if shu=='q':
            break
        result=cal(shu)
        print('结果是:',result)
        history[shu] = result
    elif choose=="2":
        if not history:
            print('暂无历史记录')
        else:
            print('\n历史记录:')
            for k,v in history.items():
                print(f'{k}={v}')
    elif choose=="3":
        print('再见')
        break
    else:
        print('输入无效,请重新选择:')









