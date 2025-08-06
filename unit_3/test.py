def manage_stage_changes(changes):
    pass
    schedule_stack = []
    cancel_stack = []

    #iterates through change lists
    for char in changes:
        if char in "Schedule":
            letter , action = char.split()
            schedule_stack.append(letter)
        elif char == "Cancel":
            cancel_stack.append(char)
            if schedule_stack:
                schedule_stack.pop()
        else:
            schedule_stack.append(char)
            if cancel_stack:
                cancel_stack.pop()

    return schedule_stack

print(manage_stage_changes(["Schedule A", "Schedule B", "Cancel", "Schedule C", "Reschedule", "Schedule D"]))  
print(manage_stage_changes(["Schedule A", "Cancel", "Schedule B", "Cancel", "Reschedule", "Cancel"])) 
print(manage_stage_changes(["Schedule X", "Schedule Y", "Cancel", "Cancel", "Schedule Z"])) 