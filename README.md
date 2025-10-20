# Fast Modular Exponentiation

Unpacking some FME algo's and working through them on problems from Rosen's - 'Disrete Mathematics and its Applications' section 2.4 'Integer Representations and Algorithms'.

## 4.2 - Problems #25-28

Develop an FME algorithm implementation which can solve the following

  - **#25:** Find 7^644 mod 645
  - **#26:** Find 11^644 mod 645
  - **#27:** Find 3^2003 mod 99
  - **#28:** Find 123^1001 mod 101

## Algorithm 5: Modular Exponentiation

Page 254 provides pseudocode of an FME implementation from Rosen.

```pseudo

FME(b: integer, n = ((a_(k-1)*a_(k-2)...a_1*a_0)_2), m: positive integers)
  x := 1
  power := b mod m

  for i := 0 to k - 1
    if a_i = 1 then x := (x * power) mod m
    poweer := (power * power) mod m
  return x {x equals b^n mod m}

```

## Starting more Simply 

Convention(s) stated: use the vars a, n, m as => a^n mod(m).

- Binary Expansion(n: power target)
  - N should be at least 0, otherwise 0 
  - Get the binary representation of the number: ex. [1,0,0,1,1]
- Exponent Dictionary(a: original base, m: modulo, binary_expansion: results from previous)
  - List of base 2 exponents mod m to build results on
  - Should only run for the length of the binary_expansion
- Collect the expansion values from previous results
  - Iterate over binary looking for 'true' bits (1)
  - Use binary index to index into dictionary of pre-calculated exponent values
  - Collect all to list of ints ex. [800, 20, 30, 412]
- Accumulate mult and modulo as you go, then modulo out results