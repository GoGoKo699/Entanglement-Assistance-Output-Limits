# How much gain does a prescribed rate cost?

[Rate thresholds](attainable-rates.md) · [Spectral estimate](gain-remainder.md#summing-over-all-scales) · [Interpretation](interpretation.md)

The [threshold theorem](attainable-rates.md) determines when the gain can approach $`2b^2`$ in relative terms. Here we estimate the **additive loss** at each such ordinary rate, down to the scale of a bounded number of gain units.

## The trade-off

Let $`\mathcal A`$ be the class of all channels, PPT channels or measure-and-prepare channels. Set $`q=2`$ for the first two classes and $`q=3`$ for the third. Write $`J_{b,\mathcal A}(r)`$ for the supremum of $`C_E/C`$ in the class at effective output dimension **exactly** $`b`$ and $`C=r\gt0`$ nats per use. Inputs may have any finite dimension. The benchmark $`G_b`$ allows all channels with positive capacity and effective dimension **at most** $`b`$.

**Theorem.** Along any positive rate sequence with $`L=\ln(1/(b^q r))\to\infty`$ as $`b\to\infty`$,

```math
 1+G_b-J_{b,\mathcal A}(r)
 =\Theta\!\left(1+\frac{b^2(\ln L)^2}{L}\right).\qquad (1)
```

The constants are absolute. For example, prescribing $`r=b^{-q-\gamma}`$ for fixed $`\gamma\gt0`$ costs $`\Theta_\gamma(b^2(\ln\ln b)^2/\ln b)`$ in gain. The added one in (1) leaves losses below unit scale unresolved. We use $`W_b=2b^2-b-1`$ and the [unrestricted bound](gain-remainder.md) $`W_b\le G_b\le W_b+K_0`$.

## Achievability

We vary the construction of the [threshold theorem](attainable-rates.md#a-nearly-quadratic-sender). The sharper accuracy here can use a larger sender. Keep $`m=\binom b2`$ and a geometric output spectrum $`\lambda_s\propto R^{(s-1)/(b-1)}`$ with $`\mu=\lambda_1\ge1/(bR)`$. Both constructions tune the signal on $`0\le t\le2\sqrt{2r}`$.

### When the log scale is at most the dimension

For $`L\le b`$, use $`R=e^{L/2}`$, $`f=L^8`$ and $`\delta=1/L`$. The sender dimension is $`O(b^2 L^8)`$. Since $`b^q r R=e^{-L/2}`$, the relative comparison error is $`\alpha=O(e^{-L/4})`$ and $`2Mt^2R=o(1)`$ for $`M=2m`$. The two Choi estimates, [exact tuning](attainable-rates.md#matching-the-ordinary-rate-exactly) and, for $`q=3`$, the [phase measurement](attainable-rates.md#a-finite-measurement-and-preparation) apply unchanged.

Write $`a=\ln R/(b-1)`$ for the adjacent log spacing. Here $`1-\kappa=O(L^{-2})`$ and the input weight ratio $`z=p/l=\Theta(L^9)`$. For a pair of offset $`k`$, the [pair formula (9)](attainable-rates.md#assisted-signal-and-choice-of-scales) has $`x=e^{-ka}`$. For $`ka\gt\ln z`$ the factor $`(1-x)/(1-zx)`$ is at least one. Otherwise use nonnegativity. Thus the loss relative to four is bounded by

```math
 4-S_j\le O(1/L)+4\min\{1,(\ln z)/(ka)\}.\qquad (2)
```

Let $`B=(\ln z)/a=\Theta(b\ln L/L)`$, so $`1\le B\lt b`$ eventually. There are $`b-k`$ pairs of offset $`k`$. Splitting the sum at $`B`$ and using the harmonic series bounds the loss by a constant times

```math
 b^2/L+bB(1+\ln(b/B))
 =O\!\left(\frac{b^2(\ln L)^2}{L}\right).
```

This also absorbs the $`b-1`$ omitted diagonal directions, the $`O(b^2\alpha)`$ error from [the capacity ratio (10)](attainable-rates.md#assisted-signal-and-choice-of-scales) and the bounded difference $`G_b-W_b`$.

### Recovering the diagonal directions

For $`L\gt b`$, set $`R=e^{L/4}`$. Use $`d=1`$, $`D=m`$ and columns $`V_j=e_j`$ of the identity. The norm estimate (3) in the [matrix construction](attainable-rates.md#one-choice-of-matrices-for-both-orientations) holds with $`\kappa=1`$. The missing $`b-1`$ directions can now matter. We recover them with only $`b-1`$ Clifford generators.

On an auxiliary register of dimension $`h_0=2^{\lfloor(b-1)/2\rfloor}`$, take $`b-1`$ traceless pairwise anticommuting Hermitian unitaries $`\Gamma_i`$ for $`b\ge3`$. On $`n=\lfloor(b-1)/2\rfloor`$ qubits use

```math
 Z^{\otimes(j-1)}\otimes P\otimes I^{\otimes(n-j)},
 \quad P\in\{X,Y\},\quad 1\le j\le n
```

with Pauli matrices, adding $`Z^{\otimes n}`$ for an odd count. Tensor all old input observables with identity. Match an orthonormal basis of traceless diagonal output matrices in $`K_\sigma`$ to the new observables

```math
 \mathrm{diag}(1,-I_m)\otimes\Gamma_i .
```

Each new observable anticommutes with every old one. Squaring a real linear combination eliminates the mixed part, and the new part squares to its coefficient norm squared times identity. Thus the contraction estimate (6) from the threshold proof still holds. The old opposite signals with a maximally mixed auxiliary register have expectation vectors of norm one.

Use the enlarged family in (5) of the [channel construction](attainable-rates.md#the-channel-and-its-partial-transpose), now with $`N=b^2-1`$ directions. Measure the effects $`(I\pm A_i)/(2N)`$ and prepare $`\sigma\pm Nt F_i`$ for outcome $`(i,\pm)`$. Since $`h(u,v)\ge1`$ on the spectrum, $`\|F_i\|\le\|F_i\|_{\mathrm{HS}}\le1`$. Every preparation lies between $`(1\pm\alpha)\sigma`$ with

```math
 \alpha=Nt/\mu=O(b^3e^{-L/4}) .
```

For large $`b`$ these are states, and averaging gives the channel. Keeping the measurement fixed and comparing each preparation to $`\sigma`$ gives the same bounds in completely positive order. Since $`Nt^2R=o(1)`$, the [capacity estimates for contractions](attainable-rates.md#capacity-estimates-for-contractions) with $`M=N`$ allow exact tuning. These channels are measure-and-prepare in every class, with sender dimension $`(1+m)h_0`$.

Use the [two-subspace input](attainable-rates.md#assisted-signal-and-choice-of-scales) with $`\delta=b^{-2}`$ tensored with the maximally mixed auxiliary register. The marginal output stays $`\sigma`$. Each new observable preserves the reference weight spaces under transposition. In each such space, $`h(pu,pu)=1/(pu)`$ for reference weight $`p`$. Output orthonormality therefore cancels cross terms, and each new direction contributes $`\mathrm{Tr}[\rho(A_i^{\mathsf T})^2]=1`$ to the joint BKM form. The old directions have disjoint output entries from the new ones. In each old pair the common factor $`1/h_0`$ in the two reference weights cancels the multiplicity $`h_0`$.

Now $`z=m(1-\delta)/\delta`$ and $`a=L/[4(b-1)]`$. As in (2), the loss per pair is at most $`4\delta+4(\ln z)/(ka)`$, even when the latter term exceeds four. Adding the $`b-1`$ diagonal units gives

```math
\begin{aligned}
 W_b-C_E/C
 &\le 4m\delta+\frac{16b(b-1)\ln z}{L}(1+\ln b)
      +O(b^2\alpha)\\
 &=O(1+b^2\ln^2 b/L).
\end{aligned}\qquad (3)
```

Here $`b^2\alpha=o(1)`$ and $`\ln b\le\ln L`$. This proves the upper bound on the loss in (1).

## Converse

We may assume $`C_E/C\ge b^2`$, since otherwise the loss is already of order $`b^2`$. Put $`\eta=\chi(T)`$ and $`s=b^2\eta`$. The [output bound](quadratic-output.md) implies $`r/2\le\eta\le r`$, so $`C_E\ge s`$. The radius $`\eta\lt 1/(b+1)`$ eventually, as required by [the spectral estimate (12)](gain-remainder.md#summing-over-all-scales).

### Locating a positive fraction of the levels

Write $`\sigma`$ for the Holevo center with eigenvalues $`\lambda_i`$, and $`\tau=(1-2\eta/3)\sigma+(\eta/3)I`$. We show that at least $`c b`$ of the $`\ln\tau_i`$ lie in an interval of length $`T=5L`$, with $`c\gt0`$ absolute.

If $`L\ge\ln b`$, the whole log span is at most $`\ln(3/\eta)\le L+q\ln b+\ln 6\le T`$ eventually. Otherwise take $`\beta=1/64`$. Split the levels into light and heavy, writing $`k`$ for the heavy count and $`m_0,p_0`$ for the light masses of $`\sigma`$ and the output marginal of a maximizing purification. Binary measurement gives $`D_{\mathrm{Ber}}(p_0\Vert m_0)\le\eta`$.

**Measure-and-prepare channels.** For $`q=3`$ call $`\lambda_i\lt\beta b^2\eta`$ light. Then $`m_0\le\beta b^3\eta`$. When $`p_0\lt m_0`$ the second derivative of binary relative entropy in its first argument is at least $`1/m_0`$ on the intervening interval. Hence $`m_0-p_0\le\sqrt{2m_0\eta}`$ in all cases. Use the [light-block bound (2)](attainable-rates.md#a-bound-for-any-split-of-the-levels) with $`y=1/(b\sqrt{\beta})`$ to get

```math
\begin{aligned}
 s\le C_E&\le8bk\eta+y m_0+b\eta/y+\sqrt{2m_0\eta}\\
 &\le8bk\eta+(2\sqrt\beta+o(1))s .
\end{aligned}
```

Thus $`k=\Omega(b)`$.

**All channels, including PPT.** For $`q=2`$ call $`\lambda_i\lt\beta b\eta/L`$ light. Then $`m_0\le\beta s/L`$. The binary divergence dominates $`(\sqrt{p_0}-\sqrt{m_0})^2`$ by $`-\ln x\ge2(1-\sqrt x)`$. Consequently

```math
 p_0\le2m_0+2\eta\le u s,\qquad
 u=2\beta/L+2/b^2 .
```

Pinch the joint state $`\omega`$ into the two output blocks. Copying the block label to an ancilla and applying the entropy triangle inequality bounds the entropy increase by the binary entropy $`h_2(p_0)`$. The log term of $`Q=\tau\otimes\rho`$ is unchanged, with $`\rho`$ the reference marginal. Since $`e^{-L}/2\le s\le e^{-L}`$ and $`L\lt\ln b`$,

```math
 h_2(p_0)\le us\ln(e/(us))\le(2\beta+o(1))s .
```

We bound $`C_E`$ by $`D_{\mathrm{ext}}(\omega\Vert Q)`$, which equals the sum of the two compressed divergences plus this entropy increase. The heavy block costs at most $`8k^2\eta`$ by the [coordinate bounds](attainable-rates.md#a-bound-for-any-split-of-the-levels). Write $`P_0,Q_0`$ for the light blocks of $`\omega,Q`$. Then $`\mathrm{Tr}Q_0\le m_0+b\eta/3=o(s)`$. Expanding $`K_{Q_0}(P_0-Q_0)\le8s`$ gives $`K_{Q_0}(P_0)\le8s+2p_0`$. For $`p_0\gt0`$ compare to $`vQ_0`$ with $`v=(8s+2p_0)/p_0`$. By [Hessian integration](bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound) and homogeneity,

```math
\begin{aligned}
 D_{\mathrm{ext}}(P_0\Vert Q_0)
 &\le p_0\ln v+K_{Q_0}(P_0)/v\\
 &\quad -2p_0+\mathrm{Tr}Q_0=o(s).
\end{aligned}
```

Indeed $`x\ln(8/x+2)\to0`$ as $`x=p_0/s\to0`$. For $`p_0=0`$ only the trace term remains. Therefore $`s\le 8k^2\eta+(2\beta+o(1))s`$, giving $`k=\Omega(b)`$ again.

In both splits remove the at most $`b/A`$ levels above $`A/b`$ for a sufficiently large absolute $`A`$. The surviving heavy levels have ratio of largest to smallest at most $`2Ae^L\max(1,L)/\beta`$ by the cutoffs and $`\eta\ge r/2`$. Passing to $`\tau`$ reduces ratios. This proves the claimed concentration in log span $`T`$.

### Counting pairs at all distance scales

Let $`n_j`$ count the $`\tau_i`$ in $`[2^j\eta/3,2^{j+1}\eta/3)`$, and $`\ell_{ij}=|\ln(\tau_i/\tau_j)|`$. With the absolute cutoff $`M_0`$ from [the spectral estimate](gain-remainder.md#summing-over-all-scales), set

```math
 P=\sum_{j:n_j\ge M_0}n_j^2+
   \sum_{i\lt j:\,\ell_{ij}\ge16}\frac{\ln\ell_{ij}}{\ell_{ij}} .
```

If $`L\gt b^3`$, the right side of (1) is bounded and the converse follows from $`J_{b,\mathcal A}(r)\le G_b`$. Otherwise, for $`16\le t\le T`$ let $`N(t)`$ count unordered pairs at distance at most $`t`$. Place the $`cb`$ levels in at most $`2T/t`$ intervals of length at most $`t`$. Cauchy–Schwarz gives

```math
 N(t)\ge c^2 b^2t/(4T)-b/2 .
```

At most $`O(b+P)`$ pairs have distance below $`16`$. Their bin indices differ by at most $`25`$, so this follows by $`2n_i n_j\le n_i^2+n_j^2`$ and $`\sum n_j^2\le M_0 b+P`$.

Set $`t_0=\max(16,T/b)`$ and $`w(t)=(\ln t)/t`$. Each pair of distance $`\ell\ge16`$ contributes at most $`w(\ell)`$ to the following integral. Shorter pairs contribute at most $`w(t_0)`$. Thus

```math
\begin{aligned}
 O(P+b w(t_0))&\ge \int_{t_0}^{T} N(t)(-w'(t))\,dt\\
 &\ge\frac{c^2 b^2}{4T}\int_{t_0}^{T}\frac{\ln t-1}{t}\,dt
      -\frac b2 w(t_0).
\end{aligned}
```

The last integral is $`\Omega(\ln^2 T)`$ since $`T\le5b^3`$ gives $`\ln t_0\le(2/3)\ln T+O(1)`$. Also $`b w(t_0)=O(b^2\ln T/T)`$. Hence $`P=\Omega(b^2\ln^2 L/L)`$.

The spectral estimate gives $`C_E/C\le C_E/\eta\le W_b+K_0-c_0P`$ with $`c_0\gt0`$. Taking the supremum over channels and using $`G_b\ge W_b`$, the loss $`X=G_b-J_{b,\mathcal A}(r)`$ satisfies $`X+K_0=\Omega(b^2\ln^2 L/L)`$. Since $`X\ge0`$, $`X+K_0\le(1+K_0)(1+X)`$. This proves (1).

## A fixed additive window

Fix $`D_0\gt0`$ and require $`C_E/C\ge W_b-D_0`$ with $`C\gt0`$ and effective dimension at most $`b`$. The [dimension bound](gain-remainder.md) rules out dimension at most $`b-1`$ for large $`b`$, since $`W_{b-1}+K_0\lt W_b-D_0`$. The leading coefficient tends to two, so $`L=\ln(1/(b^2 C))\to\infty`$. By (1), $`L=\Omega_{D_0}(b^2\ln^2 L)`$, hence $`L=\Omega_{D_0}(b^2\ln^2 b)`$. The same exponential upper estimate holds for $`C_E`$ because the gain is at most $`2b^2`$.

For the reverse direction use [the diagonal construction](#recovering-the-diagonal-directions) with $`q=3`$, $`\delta=\theta/b^2`$, $`L=A b^2\ln^2 b`$ and fixed positive $`\theta,A`$. Now $`\ln z=4\ln b+O(1)`$. The first line of (3) gives loss from $`W_b`$ at most $`2\theta+64/A+o(1)`$. Choose $`2\theta+64/A\lt D_0`$. The exact ordinary rate $`b^{-3}e^{-L}`$ and $`C_E\ge C`$ give matching lower estimates. Thus the supremum of each rate has scale

```math
 \exp[-\Theta_{D_0}(b^2\ln^2 b)].
```

The window is centered on the explicit weak-signal benchmark $`W_b`$. The bounded difference $`G_b-W_b`$ remains unknown in general.
