#!/usr/bin/env python3
"""
ADA 2026 - Proyecto No. 3
Algoritmos Move-to-Front (MTF) e Improved MTF (IMTF)
"""


def run_mtf(initial_list, sequence, verbose=True):
    """
    Move-to-Front: accede al elemento solicitado (costo = posicion 1-indexada)
    y lo mueve al frente de la lista.
    Retorna el costo total acumulado.
    """
    lst = list(initial_list)
    total_cost = 0
    for req in sequence:
        prev = list(lst)
        idx = lst.index(req)
        cost = idx + 1
        total_cost += cost
        lst.pop(idx)
        lst.insert(0, req)
        if verbose:
            print(f"  {prev}  solicitud={req}  costo={cost}  ->  {lst}")
    if verbose:
        print(f"\n  >>> Costo total: {total_cost}")
    return total_cost


def section(title):
    bar = "=" * 80
    print(f"\n{bar}")
    print(f"  {title}")
    print(f"{bar}")


def main():
    initial = [0, 1, 2, 3, 4]
    print("Lista base:", initial)


if __name__ == "__main__":
    main()
