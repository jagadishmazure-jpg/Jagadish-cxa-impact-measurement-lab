def verdict(csat_gain, auto_rate, reopen_rate):
    return 'scale' if csat_gain>0 and auto_rate>=0.4 and reopen_rate<=0.05 else 'investigate'
