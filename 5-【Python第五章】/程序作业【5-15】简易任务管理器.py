def add_task(tasks):
    """添加新任务，自动生成编号"""
    content = input("请输入任务内容: ").strip()
    if not content:
        print("任务内容不能为空！")
        return
    # 生成唯一编号(当前任务数+1)
    task_id = len(tasks) + 1
    tasks.append({"id": task_id, "content": content, "done": False})
    print(f"☑ 任务添加成功(编号: {task_id})")

def mark_task_done(tasks):
    """标记任务为已完成"""
    if not tasks:
        print("无任务可标记！")
        return
    try:
        task_id = int(input("请输入要标记完成的任务编号: "))
        # 查找对应任务并标记为完成
        for task in tasks:
            if task["id"] == task_id:
                task["done"] = True
                print(f"☑ 任务 {task_id} 已标记为完成")
                return
        print(f"✘ 未找到编号为 {task_id} 的任务")
    except ValueError:
        print("输入错误，请输入数字编号！")

def show_tasks(tasks):
    """展示所有任务及状态"""
    if not tasks:
        print("📋 当前无任务")
        return
    print("\n📋 任务列表: ")
    for task in tasks:
        status = "☑" if task["done"] else " "
        print(f"[{task['id']}] [{status}] {task['content']}")  # 完成标记
    print()  # 空行分隔

def delete_task(tasks):
    """根据编号删除任务"""
    if not tasks:
        print("无任务可删除！")
        return
    try:
        task_id = int(input("请输入要删除的任务编号: "))
        # 查找并删除对应任务
        for i, task in enumerate(tasks):
            if task["id"] == task_id:
                del tasks[i]
                print(f"✘ 任务 {task_id} 已删除")
                return
        print(f"✘ 未找到编号为 {task_id} 的任务")
    except ValueError:
        print("输入错误，请输入数字编号！")

def main():
    """主函数：任务管理入口"""
    tasks = []  # 存储任务的列表(元素为字典)
    print("===== 简易学习任务记录器 v1.0 =====")
    while True:
        print("\n操作选项: 1.添加任务 2.查看任务 3.删除任务 4.标记完成 5.退出")
        try:
            choice = int(input("请选择 (1~5): "))
            if choice == 1:
                add_task(tasks)
            elif choice == 2:
                show_tasks(tasks)
            elif choice == 3:
                delete_task(tasks)
            elif choice == 4:
                mark_task_done(tasks)
            elif choice == 5:
                print("程序结束，再见！")
                break
            else:
                print("请输入 1~5 的数字！")
        except ValueError:
            print("输入错误，请输入数字！")

if __name__ == "__main__":
    main()