

def student_filter(queryset, params):
    search = params.get('search')
    if search:
        queryset = queryset.filter(full_name__icontains=search)
    return queryset

def course_filter(queryset, params):
    search = params.get('search')
    if search:
        queryset = queryset.filter(name__icontains=search)
    return queryset