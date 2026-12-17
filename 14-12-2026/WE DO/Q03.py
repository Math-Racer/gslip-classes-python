mrng = {101,102,103,106}
aftr = {103,104,105,106}

set_union_1 = mrng.union(aftr)
set_union_2 = mrng | aftr
print("equal", set_union_1==set_union_2)
set_intersection_1 = mrng.intersection(aftr)
set_intersection_2 = mrng & aftr
print("equal", set_intersection_1==set_intersection_2)
morning_only_1 = mrng.difference(aftr)
morning_only_2 = mrng - aftr
print("difference", morning_only_1)
afternoon_only_1 = aftr.difference(mrng)
afternoon_only_2 = aftr - mrng
print("difference", afternoon_only_1==afternoon_only_2)
symmetric_difference_1 = aftr.symmetric_difference(mrng)
symmetric_difference_2 = aftr ^ mrng
print("difference", symmetric_difference_1==symmetric_difference_2)

