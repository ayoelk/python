
def ft_count_harvest_recursive():
    day = input("Days until harvest: ")
    ft_count_day(1,int(day))
    print("Harvest time!")
    



def ft_count_day(current,day):
        print("Day",current)
        if day > current:
            ft_count_day(current + 1, day)
        