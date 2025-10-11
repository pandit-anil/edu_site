from django.shortcuts import render, redirect, get_object_or_404
from .models import *

def old_ques(request):
    topics = Exam.objects.all()
    
    return render(request, 'oldquestion/mcqtopic.html', {'topics':topics})

def ques_part(request,id):
    part = get_object_or_404(Exam_Part, id=id)
    questions = part.exammcqs.all()
    return render(request, 'oldquestion/mcq_part.html', {'part':part, 'questions':questions})



def quiz_view(request, id):
    exam = get_object_or_404(Exam_Part, id=id)
    questions = Exam_MCQ.objects.filter(exampart=exam, is_approved=True)

    if request.method == 'POST':
        time_taken = request.POST.get('time_taken')
        time_taken = int(time_taken) if time_taken else 0

        score = 0
        total = questions.count()
        results = []

        for q in questions:
            selected_option = request.POST.get(str(q.id))
            correct_option = q.correct_answer

            status = 'correct' if selected_option == correct_option else 'wrong'
            if status == 'correct':
                score += 1

            results.append({
                'question': q.question,
                'selected': selected_option,
                'correct': correct_option,
                'status': status,
                'explanation': q.explanation
            })

        percentage = round((score / total) * 100, 2) if total > 0 else 0
        formatted_time = f"{time_taken//60:02d}:{time_taken%60:02d}"

        return render(request, 'oldquestion/result.html', {
            'topic': exam,
            'score': score,
            'total': total,
            'percentage': percentage,
            'results': results,
            'formatted_time': formatted_time,
        })

    return render(request, 'oldquestion/result.html', {'topic': exam, 'questions': questions})
