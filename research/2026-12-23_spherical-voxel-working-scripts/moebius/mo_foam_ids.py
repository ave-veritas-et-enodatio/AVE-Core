"""The foams without order by name, so that several scripts use the same ones."""
import mo_lib as m


def foam(name, N):
    s = int(name.split(',')[0].split()[-1])
    return m.thrown(s, N, even=3 if 'evened' in name else 0)
