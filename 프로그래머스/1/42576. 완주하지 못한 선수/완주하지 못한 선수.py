def solution(participant, completion):
    dict_participant = {}
    for p in participant:
        dict_participant[p] = dict_participant.get(p,0) + 1
        
    for completed_person in completion:
        dict_participant[completed_person] = dict_participant[completed_person] - 1
    
    for person in dict_participant:
        if dict_participant[person] != 0:
            return person