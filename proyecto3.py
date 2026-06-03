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

    # Actividad 1: MTF - Secuencia A
    section("Actividad 1: MTF  --  Secuencia A")
    seq_a = [0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 0, 1, 2, 3, 4]
    print(f"  Lista inicial : {initial}")
    print(f"  Secuencia     : {seq_a}\n")
    cost_mtf_a = run_mtf(initial, seq_a)

    # Actividad 2: MTF - Secuencia B
    section("Actividad 2: MTF  --  Secuencia B")
    seq_b = [4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4]
    print(f"  Lista inicial : {initial}")
    print(f"  Secuencia     : {seq_b}\n")
    cost_mtf_b = run_mtf(initial, seq_b)

    # Actividad 3: Mejor caso (20 solicitudes)
    section("Actividad 3: Mejor caso MTF  --  20 solicitudes")
    # Solicitar siempre el elemento al frente garantiza costo 1 por acceso.
    best_seq = [0] * 20
    print(f"  Lista inicial : {initial}")
    print(f"  Estrategia    : Solicitar siempre el elemento al frente -> costo 1 por acceso")
    print(f"  Secuencia     : {best_seq}\n")
    cost_best = run_mtf(initial, best_seq)
    print(f"\n  Razonamiento  : min costo/acceso = 1  ->  total = 20 x 1 = 20")

    # Actividad 4: Peor caso (20 solicitudes)
    section("Actividad 4: Peor caso MTF  --  20 solicitudes")
    # Ciclar [4,3,2,1,0] fuerza que cada acceso cueste 5.
    worst_seq = [4, 3, 2, 1, 0] * 4
    print(f"  Lista inicial : {initial}")
    print(f"  Estrategia    : Ciclar en sentido inverso -> cada acceso cuesta 5")
    print(f"  Secuencia     : {worst_seq}\n")
    cost_worst = run_mtf(initial, worst_seq)
    print(f"\n  Razonamiento  : max costo/acceso = 5  ->  total = 20 x 5 = 100")


if __name__ == "__main__":
    main()
