class Employee:
    def __init__(self, name,tasks):
        self.name = name
        self.tasks = tasks

    def __str__(self):
        return f"Employee({self.name} with tasks:{employee.task})"


    def work(self,task):
        self.tasks.append(task)


employee = Employee("Richard","slides")
employee.task = ("Slides")
print(employee)









