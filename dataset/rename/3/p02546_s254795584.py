from sys import stdin


def khoi_idx39():
    gia_data95 = [y_item18.rstrip() for y_item18 in stdin.readlines()]
    tam_z92 = gia_data95[0]  # type:str
    # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    if tam_z92[-1] == 's':
        tam_z92 += 'es'
    else:
        tam_z92 += 's'
    khoi_idx39 = tam_z92
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    print(khoi_idx39)


def hang_qua48():
    gia_data95 = [y_item18.rstrip() for y_item18 in stdin.readlines()]
    tam_z92 = list(gia_data95[0])  # type:str
    # vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    khoi_idx39 = 0
    if tam_z92[-1] == 's':
        tam_z92[-1] += 'es'
    else:
        tam_z92[-1] += 's'
    khoi_idx39 = ''.join(tam_z92)
    # ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    print(khoi_idx39)


if __name__ == "__main__":
    #main()
    khoi_idx39()
