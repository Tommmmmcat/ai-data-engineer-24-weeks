class Student():
    def __init__(self,name,ywMark,mathMark,EngMark):
        self.name = name
        self.ywMark = ywMark
        self.mathMark = mathMark
        self.EngMark = EngMark

    def __str__(self):
        return f'姓名:{self.name} | 语文:{self.ywMark} | 数学:{self.mathMark} |英语{self.EngMark}|总分：{self.ywMark+self.mathMark+self.EngMark}'

    def setywMark(self,mark):
        self.ywMark = mark

    def setmathMark(self,mark):
        self.mathMark = mark

    def setEngMark(self,mark):
        self.EngMark = mark

class eduManagetment():
    def __init__(self):
        self.stuList = []

    def addStudent(self,student):
        self.students.append(student)

    def removeStudent(self,student):
        self.students.remove(student)

    def getStudentMark(self,name,course,mark):
        message = ''
        for student in self.students:
            if student.name == name:
                if course == '英语':
                    student.setEngMark(mark)
                elif course == '数学':
                    student.setMathMark(mark)
                elif course == '语文':
                    student.setYwMark(mark)
                else:
                    message = '没有这个学科'
            else:
                message = '没有这个学生'
            message = f'{student.name} 的{course} 成绩修改成功'
        return message

if __name__ == '__main__':
    eduManagetment = eduManagetment()


# print(stu1)
# stu1.setywMark(1)
#
#
# print(stu1)