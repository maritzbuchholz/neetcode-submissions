class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        matched = 0

        while students:
            newLine = []
            for i in range(len(students)):
                if sandwiches and students[i] == sandwiches[0]:
                    sandwiches.pop(0)
                    matched  += 1
                else:
                    back = students[i]
                    newLine.append(back)
            students = newLine
            if matched == 0:
                return len(students)
            else:
                matched = 0
        return 0