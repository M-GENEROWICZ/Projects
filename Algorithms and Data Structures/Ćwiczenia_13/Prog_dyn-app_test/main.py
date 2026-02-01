from aplikacja_testowa import *


# wzorzec = ' thou shalt not' #P
# tekst = ' you should not'  #T
# wzorzec = ' ban' #P
# tekst = ' mokeyssbanana' #T
# wzorzec = " kot" 
# tekst = " kot"
# print(string_compare_PD(wzorzec, tekst))
# print(string_compare(wzorzec, tekst))
# Parents = string_compare_PD(wzorzec, tekst)[1]
# print(reverse_path(Parents))

P = ' kot'
T = ' pies'
cost = string_compare(P, T)
print(cost)

P = ' biały autobus'
T = ' czarny autokar'
cost = string_compare_PD(P, T)[0]
print(cost)


P = ' thou shalt not'
T = ' you should not'
Parents = string_compare_PD(P, T)[1]
print(reverse_path(Parents))


P = ' bin' #P
T = ' mokeyssbanana' #T
print(fitting(P, T)[0])


P = ' democrat'
T = ' republican'
print(common_seq(P, T))


T = ' 243517698'
print(longest_monotonic_subseq(T))