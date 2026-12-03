# 密码为:python123
#初级版
# i=0
# while i<3:
#     if i==0:
#         password=input('请输入你的密码:')
#     else:
#         password=input('请再次输入你的密码:')
#     i+=1
#     if password=='python123':
#         print('登录成功')
#         break
# else:
#     print('不好意思，3次机会用完了')
#高级版
# 正确密码为: python123
correct_password = 'python123'
max_attempts = 3
for i in range(max_attempts):
    if i == 0:
        # 第一次输入
        psw = input('请输入你的密码: ')
    else:
        # 后续输入，显示剩余次数
        remaining = max_attempts - i
        psw = input(f'密码错误，你还有 {remaining} 次机会，请再次输入: ')

    if psw == correct_password:
        print('密码正确，欢迎登录系统！')
        break  # 密码对了，直接跳出循环
else:
    # 注意：这里的 else 是跟 for 平级的，只有循环正常跑完（没被 break）才会执行
    print('不好意思，3次机会用完了，账号已锁定。')
