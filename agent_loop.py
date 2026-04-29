while task_not_done:
    context = observe(messages, files, tools, memory)
    next_step = model.plan(goal, context, constraints)
    if next_step.requires_approval:
        ask_human()
    else:
        result = tool.run(next_step)
        memory.store(result)
    verify_progress()