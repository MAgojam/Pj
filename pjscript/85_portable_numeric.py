# Esempio autonomo: nessun import NumPy/SciPy e nessuna variabile richiesta.
numeric = mzpjUseLibrary('pj_numeric')
mzpjShowTable([
    {'Quantity':'Mean','Value':numeric.mean([1,2,3,4])},
    {'Quantity':'Sample SD','Value':numeric.stdev([1,2,3,4])},
    {'Quantity':'Normal 97.5% quantile','Value':numeric.normal_ppf(.975)},
    {'Quantity':'Student 97.5% quantile, df=10','Value':numeric.student_ppf(.975,10)},
],name='portable_numeric',title='Portable numeric library')
rank = mzpjRank([3,1,1,None])
assert rank == [3.,1.5,1.5,None]
effect = mzpjEffectSize('SMD',m1i=[12],sd1i=[3],n1i=[25],m2i=[10],sd2i=[3],n2i=[25])
interval = mzpjEffectInterval(effect['yi'],vi=effect['vi'])
mzpjShowTable({'Effect':effect['yi'],'Variance':effect['vi'],
              'Lower':interval['lower'],'Upper':interval['upper']},
              name='portable_effect',title='Hedges g with 95% CI')
print('Ranks:',rank)
