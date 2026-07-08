def add_student(students):
    sid = input('请输入学号: ')
    if sid in students:
        print('该学号已存在！')
        return students
    name = input('请输入姓名: ')
    try:
        chinese = float(input('请输入语文成绩: '))
        math = float(input('请输入数学成绩: '))
        english = float(input('请输入英语成绩: '))
    except ValueError:
        print('成绩请输入数字！')
        return students
    students[sid] = {
        'name': name,
        'chinese': chinese,
        'math': math,
        'english': english
    }
    print(f'学生 {name} 录入成功！')
    return students
def query_student(students):
    if not students:
        print('暂无学生数据')
        return
    print('\n查询方式:')
    print('1. 按学号查询')
    print('2. 按姓名查询')
    print('3. 查看全部学生')
    choice = input('请选择查询方式: ')
    if choice == '1':
        sid = input('请输入学号: ')
        if sid in students:
            show_student(students, sid)
        else:
            print('未找到该学号！')
    elif choice == '2':
        name = input('请输入姓名: ')
        found = False
        for sid, info in students.items():
            if info['name'] == name:
                show_student(students, sid)
                found = True
        if not found:
            print('未找到该姓名！')
    elif choice == '3':
        print('\n所有学生成绩:')
        print('-' * 60)
        print(f"{'学号':<12} {'姓名':<8} {'语文':<8} {'数学':<8} {'英语':<8} {'平均分':<8}")
        print('-' * 60)
        for sid, info in students.items():
            avg = (info['chinese'] + info['math'] + info['english']) / 3
            print(f"{sid:<12} {info['name']:<8} {info['chinese']:<8} {info['math']:<8} {info['english']:<8} {avg:.1f}")
        print('-' * 60)
    else:
        print('无效选择！')
def show_student(students, sid):
    info = students[sid]
    avg = (info['chinese'] + info['math'] + info['english']) / 3
    print('\n学生成绩:')
    print(f"学号: {sid}")
    print(f"姓名: {info['name']}")
    print(f"语文: {info['chinese']}")
    print(f"数学: {info['math']}")
    print(f"英语: {info['english']}")
    print(f"平均分: {avg:.1f}")
    print()
def update_score(students):
    if not students:
        print('暂无学生数据')
        return students
    sid = input('请输入要修改的学号: ')
    if sid not in students:
        print('未找到该学号！')
        return students
    print(f"\n当前 {students[sid]['name']} 的成绩:")
    print(f"语文: {students[sid]['chinese']}")
    print(f"数学: {students[sid]['math']}")
    print(f"英语: {students[sid]['english']}")
    subject = input('\n请输入要修改的科目(语文/数学/英语): ')
    if subject not in ['语文', '数学', '英语']:
        print('科目输入错误！')
        return students
    try:
        new_score = float(input(f'请输入新的{subject}成绩: '))
        subject_map = {'语文': 'chinese', '数学': 'math', '英语': 'english'}
        students[sid][subject_map[subject]] = new_score
        print(f'{subject}成绩已更新为 {new_score}')
    except ValueError:
        print('成绩请输入数字！')
    return students
def delete_student(students):
    if not students:
        print('暂无学生数据')
        return students
    sid = input('请输入要删除的学号: ')
    if sid not in students:
        print('未找到该学号！')
        return students
    confirm = input(f'确定要删除 {students[sid]["name"]} 的成绩吗？(y/n): ')
    if confirm.lower() == 'y':
        del students[sid]
        print('删除成功！')
    else:
        print('已取消删除')
    return students
def show_statistics(students):
    if not students:
        print('暂无学生数据')
        return
    chinese_scores = []
    math_scores = []
    english_scores = []
    for info in students.values():
        chinese_scores.append(info['chinese'])
        math_scores.append(info['math'])
        english_scores.append(info['english'])
    all_scores = chinese_scores + math_scores + english_scores
    print('\n' + '=' * 40)
    print('班级成绩统计')
    print('=' * 40)
    print(f"班级总人数: {len(students)}人")
    print('-' * 40)
    print(f"语文平均分: {sum(chinese_scores) / len(chinese_scores):.1f}")
    print(f"语文最高分: {max(chinese_scores)}")
    print(f"语文最低分: {min(chinese_scores)}")
    print('-' * 40)
    print(f"数学平均分: {sum(math_scores) / len(math_scores):.1f}")
    print(f"数学最高分: {max(math_scores)}")
    print(f"数学最低分: {min(math_scores)}")
    print('-' * 40)
    print(f"英语平均分: {sum(english_scores) / len(english_scores):.1f}")
    print(f"英语最高分: {max(english_scores)}")
    print(f"英语最低分: {min(english_scores)}")
    print('-' * 40)
    print(f"全班总平均分: {sum(all_scores) / len(all_scores):.1f}")
    print(f"全班最高分: {max(all_scores)}")
    print(f"全班最低分: {min(all_scores)}")
    print('=' * 40)
def main():
    students = {
        '2025001': {'name': '张三', 'chinese': 90, 'math': 95, 'english': 88},
        '2025002': {'name': '李四', 'chinese': 78, 'math': 82, 'english': 91},
        '2025003': {'name': '王五', 'chinese': 85, 'math': 79, 'english': 93}
    }
    while True:
        print('\n' + '=' * 30)
        print('   学生成绩管理系统')
        print('=' * 30)
        print('1. 添加学生及成绩')
        print('2. 查询成绩')
        print('3. 修改成绩')
        print('4. 删除学生')
        print('5. 班级统计')
        print('6. 退出')
        print('=' * 30)
        choice = input('\n请选择(1-6): ')
        if choice == '1':
            students = add_student(students)
        elif choice == '2':
            query_student(students)
        elif choice == '3':
            students = update_score(students)
        elif choice == '4':
            students = delete_student(students)
        elif choice == '5':
            show_statistics(students)
        elif choice == '6':
            print('再见！')
            break
        else:
            print('无效选择，请重新输入！')
if __name__ == '__main__':
    main()