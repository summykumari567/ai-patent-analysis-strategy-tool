def check_infringement(patents):

    if len(patents) > 2:
        return "High infringement risk"

    elif len(patents) > 0:
        return "Medium infringement risk"

    return "Low infringement risk"