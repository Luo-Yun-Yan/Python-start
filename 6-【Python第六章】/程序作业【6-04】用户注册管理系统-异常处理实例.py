# 用户注册管理系统——异常处理实例
# 用户数据存储
users = {}


def validate_phone(phone):
    # 验证电话号码格式
    if not phone.isdigit():
        raise ValueError("电话号码必须为数字")
    if len(phone) != 11:
        raise ValueError("电话号码必须是11位")
    if not phone.startswith(('13', '15', '18', '19')):
        raise ValueError("电话号码格式不正确")
    return True


def register_user():
    # 注册新用户
    try:
        print("\n=== 用户注册 ===")
        username = input("请输入用户名: ").strip()
        phone = input("请输入电话号码: ").strip()
        password = input("请输入密码: ").strip()
        confirm_password = input("请确认密码: ").strip()

        # 输入验证
        if not username or not phone or not password:
            raise ValueError("所有字段都不能为空")
        if len(username) < 3:
            raise ValueError("用户名至少3个字符")
        if len(password) < 6:
            raise ValueError("密码至少6个字符")
        if password != confirm_password:
            raise ValueError("两次输入的密码不一致")
        if username in users:
            raise ValueError("用户名已存在")

        # 验证电话号码
        validate_phone(phone)

        # 检查电话号码是否已被注册
        for user_info in users.values():
            if user_info['phone'] == phone:
                raise ValueError("该电话号码已被注册")

        # 注册成功
        users[username] = {
            'phone': phone,
            'password': password,
            'register_time': '2025-01-01 10:00:00'  # 模拟注册时间
        }
        print(f"用户 {username} 注册成功！")
    except ValueError as e:
        print(f"注册失败: {e}")
        return False
    except Exception as e:
        print(f"发生未知错误: {e}")
        return False
    return True


def list_all_users():
    # 显示所有注册用户信息
    try:
        print("\n=== 所有注册用户 ===")
        if not users:
            print("暂无注册用户")
            return
        print(f"{'序号':<4} {'用户名':<15} {'电话号码':<15}")
        print("-" * 40)
        for i, (username, info) in enumerate(users.items(), 1):
            # 隐藏部分电话号码以保护隐私
            hidden_phone = info['phone'][:3] + '****' + info['phone'][7:]
            print(f"{i:<4} {username:<15} {hidden_phone:<15}")
    except Exception as e:
        print(f"列出用户时发生错误: {e}")


def main_menu():
    # 主菜单
    while True:
        print("\n" + "=" * 40)
        print("      用户注册管理系统")
        print("=" * 40)
        print("1. 注册新用户")
        print("2. 显示所有注册用户")
        print("3. 退出系统")
        print("=" * 40)

        try:
            choice = input("请选择操作 (1~3): ").strip()
            if choice == "1":
                register_user()
            elif choice == "2":
                list_all_users()
            elif choice == "3":
                print("感谢使用，再见！")
                break
            else:
                print("无效选择，请重新输入")
        except KeyboardInterrupt:
            print("\n\n程序被用户中断")
            break
        except Exception as e:
            print(f"系统错误: {e}")


if __name__ == "__main__":
    main_menu()
