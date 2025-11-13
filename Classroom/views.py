from django.shortcuts import render
def student_list(request):
    students = [
        {'name':'Alice' , 'grade': '75' , 'result': 'pass'},
        {'name':'John' , 'grade': '20' , 'result': 'fail'},
        {'name':'Kate' , 'grade': '85' , 'result': 'pass'},
        {'name':'Max' , 'grade': '10' , 'result': 'fail'},
        
    ]
    
   

    return render(request, "index.html", {'my_students':students} )