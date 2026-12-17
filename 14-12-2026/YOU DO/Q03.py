robotics={'K1','K2','K3','K5'}
electronics={'K2','K4','K5','K6'}
a=robotics-electronics
b=electronics-robotics
print('All:',robotics|electronics)
print('Shared:',robotics&electronics)
print('Robotics only:',a)
print('Electronics only:',b)
print('Symmetric difference:',robotics^electronics)
print((robotics^electronics)==(a|b))
