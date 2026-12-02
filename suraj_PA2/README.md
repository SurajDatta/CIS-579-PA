# CIS 579 PA2: Bayesian Inference

Everything is in one file, `pa2.py`. 

## Input format

```
[<N1,V1><N2,V2>...][Q1, Q2, ...]
```


* Nodes: `A` (Alarm), `B` (Burglary), `E` (Earthquake), `J` (JohnCalls), `M` (MaryCalls)
* Values: `t` or `f`
* A query node written on its own means **true**:
  `[<E,t><J,t>][M, A]` asks for P(M = t, A = t | E = t, J = t)
* For a **false** query value, write it as a pair, the same way as the evidence:
  `[<A,f>][<B,f>,<J,f>]` asks for P(B = f, J = f | A = f)

## Output format

The probability of the whole query: `[<M, A, 0.6164>]`.
Query nodes asked for as false are shown as `N=f`: `[<B=f, J=f, 0.9499>]`.

## How to run

Put the query in quotes, because `<` and `>` mean something special to the shell.

```
python3 pa2.py "[<E,t><J,t>][M, A]"
```

prints the answer from all four algorithms:

```
[<E,t><J,t>][M, A]
  Enumeration: [<M, A, 0.6164>]
  Prior sampling: [<M, A, 0.5000>]
  Rejection sampling: [<M, A, 0.5000>]
  Likelihood weighting: [<M, A, 0.6141>]
```

## Report tables

```
python3 pa2.py --tables
```

prints the three tables in the report. For each query and each number of samples
(10, 100, 500, 1000, 10000), every sampling method is run 10 times and the 10 answers
are averaged.

The three queries are:

1. `[<A,f>][<B,f>,<J,f>]`: given Alarm is false, Burglary does not happen and JohnCalls is false
2. `[<J,t><E,f>][<A,f>,<M,f>]`: given JohnCalls is true and Earthquake is false, Alarm does not ring and MaryCalls is false
3. `[<M,t><J,t>][<A,t>,<E,f>]`: given MaryCalls and JohnCalls are true, Alarm is true and Earthquake is false

## Report figure

```
python3 graphs.py
```

shows the graphs of the same experiment as `--tables`, with the same seed, so the plotted averages are the
table numbers. The top row plots the average estimate against N, with the exact answer as a dashed
line. The bottom row plots the RMSE of the 10 runs against the exact answer.

