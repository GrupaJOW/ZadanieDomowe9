def rabin_karp(text: str, pattern: str) -> list[int]:
    n = len(text)
    m = len(pattern)

    if m == 0:
        return list(range(n + 1))

    if m > n:
        return []

    base = 256
    mod = 1_000_000_007

    pattern_hash = 0
    window_hash = 0
    power = 1

    # base^(m-1)
    for _ in range(m - 1):
        power = (power * base) % mod

    # hasz wzorca i pierwszego okna tekstu
    for i in range(m):
        pattern_hash = (pattern_hash * base + ord(pattern[i])) % mod
        window_hash = (window_hash * base + ord(text[i])) % mod

    result = []

    for i in range(n - m + 1):
        # Jeśli hasze są równe, sprawdzamy tekst,
        # żeby uniknąć błędu przez kolizję haszy
        if pattern_hash == window_hash:
            if text[i:i + m] == pattern:
                result.append(i)

        # przesunięcie okna
        if i < n - m:
            window_hash = (
                (window_hash - ord(text[i]) * power) * base
                + ord(text[i + m])
            ) % mod

    return result


def prefix_function(pattern: str) -> list[int]:
    m = len(pattern)
    pi = [0] * m

    j = 0
    for i in range(1, m):
        while j > 0 and pattern[i] != pattern[j]:
            j = pi[j - 1]

        if pattern[i] == pattern[j]:
            j += 1

        pi[i] = j

    return pi


def kmp(text: str, pattern: str) -> list[int]:
    n = len(text)
    m = len(pattern)

    if m == 0:
        return list(range(n + 1))

    pi = prefix_function(pattern)
    result = []

    j = 0

    for i in range(n):
        while j > 0 and text[i] != pattern[j]:
            j = pi[j - 1]

        if text[i] == pattern[j]:
            j += 1

        if j == m:
            result.append(i - m + 1)
            j = pi[j - 1]

    return result


def main():
    text = input("Podaj tekst: ")
    pattern = input("Podaj wzorzec: ")

    print("Rabin-Karp:", rabin_karp(text, pattern))
    print("KMP:", kmp(text, pattern))


if __name__ == "__main__":
    main()