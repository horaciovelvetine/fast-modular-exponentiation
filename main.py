import time
from utils.fme import fme
from utils.rosen_fme import rosen_fme


def main():
    """FME - Fast Modular Exponentiation"""
    print("Fast Modular Exponentiation Calculator")
    print("=" * 40)

    # Get user input
    try:
        a = int(input("Enter base (a): "))
        n = int(input("Enter exponent (n): "))
        m = int(input("Enter modulus (m): "))

        print(f"\nCalculating {a}^{n} mod {m}\n")

        # Time the custom fme method
        # start_time = time.perf_counter()
        # result_fme = fme(a, n, m)
        # end_time = time.perf_counter()
        # time_fme = end_time - start_time

        # Time the rosen_fme method
        start_time = time.perf_counter()
        result_rosen = rosen_fme(a, n, m)
        end_time = time.perf_counter()
        time_rosen = end_time - start_time

        # start_time = time.perf_counter()
        # result_python = pow(a,n) % m
        # end_time = time.perf_counter()
        # time_python = end_time - start_time

        # Display results
        print("Results:")
        print("-" * 40)
        # print(f"fme() result:        {result_fme}")
        # print(f"fme() time:          {time_fme:.6f} seconds")
        print()
        print(f"rosen_fme() result:  {result_rosen}")
        print(f"rosen_fme() time:    {time_rosen:.6f} seconds")
        print("-" * 40)
        print()
        # print(f"python_inline() result:  {result_python}")
        # print(f"python_inline() time:    {time_python:.6f} seconds")
        print("-" * 40)

        # Verify results match
        # if result_fme == result_rosen == result_python:
        #     print("✓ Both methods produced the same result")
        # else:
        #     print("⚠ Warning: Results differ!")

    except ValueError:
        print("Error: Please enter valid integer values")
    except KeyboardInterrupt:
        print("\n\nExecution cancelled by user")


if __name__ == "__main__":
    main()
