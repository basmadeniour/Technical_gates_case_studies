# 1) Knowledge representation.

# days_to_exam = 2
# hours_studied = 2
# energy = 6
# subject_difficulty = 8
 #------------------------------------------------

# 2)Reasoning

def study_decision(days_to_exam, hours_studied, energy, subject_difficulty):
    score = 0

    # كل ما الامتحان أقرب → score أعلى
    score += (10 - days_to_exam) * 2  

    # لو مذاكرتش كفاية → محتاج تذاكر
    score += (5 - hours_studied) * 3  

    # الطاقة بتأثر على القرار
    score += energy * 1.5  

    # صعوبة المادة
    score += subject_difficulty * 2  

    # decision based on score
    if score >= 25:
        return f"Deep Focus Study 🔥 (score={score})"
    elif score >= 15:
        return f"Moderate Study 📚 (score={score})"
    else:
        return f"Light Revision 😌 (score={score})"


# تجارب
print(study_decision(1, 2, 6, 8))
print(study_decision(5, 4, 5, 5))
print(study_decision(10, 3, 7, 3))