import random
import re
import sys

NET = {
    "B": ((), {(): 0.001}),
    "E": ((), {(): 0.002}),
    "A": (("B", "E"), {(True, True): 0.95, (True, False): 0.94,
                       (False, True): 0.29, (False, False): 0.001}),
    "J": (("A",), {(True,): 0.90, (False,): 0.05}),
    "M": (("A",), {(True,): 0.70, (False,): 0.01}),
}
ORDER = ["B", "E", "A", "J", "M"]  # parents always come before children


def p_func(var, value, x):
    parents, cpt = NET[var]
    p_true = cpt[tuple(x[q] for q in parents)]
    return p_true if value else 1 - p_true


def matches(x, partial):
    return all(x[v] == val for v, val in partial.items())


# 1. Exact inference by enumeration
def enumerate_all(variables, e):
    if not variables:
        return 1.0
    y, rest = variables[0], variables[1:]
    if y in e:
        return p_func(y, e[y], e) * enumerate_all(rest, e)
    return sum(p_func(y, v, {**e, y: v}) * enumerate_all(rest, {**e, y: v})
               for v in (True, False))


def enumeration(query, evidence):
    # P(q | e) = P(q, e) / P(e)
    if not matches({**query, **evidence}, query):
        return 0.0
    return enumerate_all(ORDER, {**evidence, **query}) / enumerate_all(ORDER, evidence)


# 2. Prior sampling
def prior_sample():
    x = {}
    for v in ORDER:
        x[v] = random.random() < p_func(v, True, x)
    return x


def prior_sampling(query, evidence, n):
    samples = [prior_sample() for _ in range(n)]
    with_e = [s for s in samples if matches(s, evidence)]

    if not with_e:
        return None
    return sum(matches(s, query) for s in with_e) / len(with_e)


# 3. Rejection sampling
def rejection_sampling(query, evidence, n):
    accepted = hits = 0
    for _ in range(n):
        x = prior_sample()
        if matches(x, evidence):
            accepted += 1
            hits += matches(x, query)
    return hits / accepted if accepted else None


# 4. Likelihood weighting
def likelihood_weighting(query, evidence, n):
    total = hit = 0.0
    for _ in range(n):
        x, w = {}, 1.0
        for v in ORDER:
            if v in evidence:
                x[v] = evidence[v]
                w *= p_func(v, x[v], x)
            else:
                x[v] = random.random() < p_func(v, True, x)
        total += w
        if matches(x, query):
            hit += w
    return hit / total


# Input / output
PAIR = r"<\s*(\w)\s*,\s*(\w)\s*>"


def parse(line):

    ev_text, q_text = re.findall(r"\[(.*?)\]", line)
    evidence = {n.upper(): v.lower() == "t" for n, v in re.findall(PAIR, ev_text)}
    query = {n.upper(): v.lower() == "t" for n, v in re.findall(PAIR, q_text)}

    for n in re.findall(r"\b([A-Za-z])\b", re.sub(r"<.*?>", "", q_text)):
        query[n.upper()] = True
    if not query or any(v not in NET for v in {**evidence, **query}):
        raise ValueError("empty query/unknown node")
    return evidence, query


def fmt(query, prob):
    names = [v if val else v + "=f" for v, val in query.items()]
    return "[<" + ", ".join(names + ["undefined" if prob is None else f"{prob:.4f}"]) + ">]"


def answer(line, n=10000):
    evidence, query = parse(line)
    print(line.strip())
    print("Enumeration:", fmt(query, enumeration(query, evidence)))
    print("Prior sampling:", fmt(query, prior_sampling(query, evidence, n)))
    print("Rejection sampling:", fmt(query, rejection_sampling(query, evidence, n)))
    print("Likelihood weighting:", fmt(query, likelihood_weighting(query, evidence, n)))


def tables():
    random.seed(579)
    queries = ["[<A,f>][<B,f>,<J,f>]",
               "[<J,t><E,f>][<A,f>,<M,f>]",
               "[<M,t><J,t>][<A,t>,<E,f>]"]
    
    for line in queries:
        evidence, query = parse(line)
        print(f"\n{line}\nN Prior  Rejection LW")
        for n in (10, 100, 500, 1000, 10000):
            cells = []

            for method in (prior_sampling, rejection_sampling, likelihood_weighting):
                runs = [method(query, evidence, n) for _ in range(10)]
                ok = [r for r in runs if r is not None]
                cells.append(f"{sum(ok) / len(ok):.4f}" if ok else "n/a")
            print(f"{n:<7}" + "".join(f"{c:>11}" for c in cells))
        print(f"{'Exact':<7}{enumeration(query, evidence):>11.4f}")


if __name__ == "__main__":
    if sys.argv[1:] == ["--tables"]:
        tables()
    else:
        for line in sys.argv[1:] or sys.stdin:
                try:
                    answer(line)
                except (ValueError, KeyError):
                    print("bad input:", line.strip(), "  (expected e.g. [<A,t><B,f>][J])")