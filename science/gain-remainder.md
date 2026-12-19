# The linear term in the gain and the rate near the optimum

[Model](model.md) · [Logarithmic rate bound](quadratic-output.md) · [Spectral construction](spectral-optimum.md)

For a finite-dimensional memoryless quantum channel $`T`$, let $`C_E`$ and $`C`$ be its assisted and ordinary classical capacities in nats per use. Write $`\eta=\chi(T)`$ for the one-use Holevo quantity. Define $`G_b`$ as the supremum of $`C_E/C`$ over channels with $`C\gt 0`$, arbitrary finite input dimension and effective output dimension at most $`b`$. The [optimized weak-signal value](spectral-optimum.md#optimizing-over-the-spectrum) is $`W_b=(2b+1)(b-1)=2b^2-b-1`$.

**Theorem 1.** There is an absolute finite constant $`K_0`$ such that, for every $`b\ge2`$,

```math
W_b\le G_b\le W_b+\min\{9(b-1)/16, K_0\}.
```

In particular $`G_b=2b^2-b+O(1)`$. Both upper bounds hold already for $`C_E/\eta`$. The lower bound holds even for entanglement-breaking channels. The proof gives no useful numerical value for $`K_0`$. The [qubit optimum](qubit-optimum.md) is exact. The value for each fixed $`b\ge3`$ remains open.

The [logarithmic rate bound](quadratic-output.md) gives the upper bound $`W_b+b-1`$. To reduce this gap, we keep a positive matrix in the entropy estimate. Its sign immediately saves a fraction of the diagonal contribution. If many output levels lie within a factor of two of one another, near equality would force approximately anticommuting observables. The resulting sign change contradicts positivity. For isolated levels, a derivative estimate uses the strict inequality available on separated pairs.

Counting the separated pairs gives a [matching rate law](#rates-within-a-fixed-additive-window) for a fixed additive loss from $`W_b`$. The [rate law for a vanishing relative loss](attainable-rates.md) covers a wider range of gains.

## A positive entropy test

Write $`D_{\mathrm{ext}}(P\Vert Q)=\mathrm{Tr}\,[P(\ln P-\ln Q)-P+Q]`$ for $`P\ge0`$, $`Q\gt 0`$. With $`u,v\gt 0`$ put

```math
h(u,v)=\frac{\ln u-\ln v}{u-v},\quad L=1/h,\quad
j(u,v)=\tfrac{1}{2}\left(h(u,v)+\frac{2}{u+v}\right)
```

with continuous values at equality. Write $`K_Q,S_Q,J_Q`$ for the quadratic forms with respective weights $`h`$, $`2/(u+v)`$ and $`j`$ on squared matrix entries in an eigenbasis of $`Q`$. In particular $`J=(K+S)/2`$. All matrices below are restricted to the reference support.

### The positive test matrix

Put $`X=P-Q`$ and $`E_t=\mathbf{1}_{(0,\infty)}(-X-tQ)`$. There is a matrix $`Y`$ satisfying

```math
\begin{aligned}
0\le Y&\le A=2\int_0^1 tE_t\,dt\le I,\\
D_{\mathrm{ext}}(P\Vert Q)&\le\tfrac{1}{2} K_Q(X)-\mathrm{Tr}\,XY-\tfrac{1}{2}\mathrm{Tr}\,QY^2.\qquad (1)
\end{aligned}
```

The [integral proof](appendix-entropy.md#a-single-test-matrix-for-the-integral) bounds the excess above $`K/2`$ by
$`\int_0^1\frac{t}{1-t}\mathrm{Tr}\,(-X-tQ)_+\,dt`$. Cut the integral at $`c\lt 1`$, put $`A_c=2\int_0^c tE_t\,dt`$ and $`B_c=\int_0^c tE_t/(1-t)\,dt`$. Cauchy–Schwarz gives $`A_c^2\le2B_c-A_c`$. Then $`Y_c=I-\sqrt{I-A_c}`$ satisfies $`0\le Y_c\le A_c`$ and $`Y_c=(A_c+Y_c^2)/2\le B_c`$. The truncated integral is at most
$`\mathrm{Tr}\,(QA_c)/2-\mathrm{Tr}\,(PY_c)`$. Let $`c\uparrow1`$ to obtain (1).

### How to use the constraint

For a Hermitian $`Z`$, unrestricted completion of the square gives

```math
\sup_{V=V^\dagger}\big\{-\mathrm{Tr}\,ZV-\tfrac{1}{2}\mathrm{Tr}\,QV^2\big\}=\tfrac{1}{2} S_Q(Z).
```

For $`V\ge0`$, replacing $`Z`$ by $`Z-H`$ for any $`H\ge0`$ only increases the objective. On any principal block one may therefore remove a positive summand before completing the square. Such blocks can be treated separately when $`Q`$ is block diagonal. Cross terms between different blocks can still be completed without a sign constraint.

### Channel specialization

For a pure reference–input state take Schmidt weights $`p_i\gt 0`$ and $`\rho=\mathrm{diag}(p_i)`$. Let $`P`$ be the joint reference–output state. For $`\tau\gt 0`$ on the effective output put $`Q=\rho\otimes\tau`$, allowing $`\mathrm{Tr}\,\tau\ne1`$. The exact identity

```math
I(R:B)_P=D_{\mathrm{ext}}(P\Vert Q)-D_{\mathrm{ext}}(P_B\Vert \tau)\qquad (2)
```

follows by expanding the logarithms. The [assisted capacity formula](model.md#two-standard-capacity-facts) maximizes this mutual information over purifications. The ordinary capacity satisfies $`C\ge\eta`$.

## One center for every coordinate

For the upper bound take $`b`$ equal to the actual output support dimension. A channel with $`\eta=0`$ is constant. For positive capacity we have $`b\ge2`$ and $`C_E\le2\ln b`$ by subadditivity. For $`\eta\ge1/(b+1)`$, $`C_E/\eta\le2(b+1)\ln b\le W_b`$ by $`\ln b\le(b-1/b)/2`$ and $`b\ge2`$. We may therefore assume $`0\lt \eta\lt 1/(b+1)`$. The [Holevo center](output_bound.md#the-regularized-holevo-center) $`\sigma=\mathrm{diag}(u_s)\gt 0`$ satisfies $`D(x\Vert \sigma)\le\eta`$ for every output $`x`$. Use

```math
\begin{aligned}
k&=\eta/3, & \tau_s&=u_s+k(1-2u_s),\\
R_s^2&=2\eta\tau_s(1-\tau_s), & \mathrm{Tr}\,\tau&=1+(b-2)k.
\end{aligned}
```

Thus $`\eta/3\le\tau_s\lt 1`$. The [binary Jensen estimate](quadratic-output.md#diagonal-entries) gives $`|x_{ss}-\tau_s|\le R_s`$.

### A sharper bound on the coherences

For $`s\lt t`$ write $`m=u_s+u_t`$, $`p=x_{ss}+x_{tt}`$, $`z=|x_{st}|`$. We claim

```math
z^2\le \eta L(u_s,u_t)+\eta^2(1-m)/4
\le \eta L(\tau_s,\tau_t)-\eta^2(1-m)/12 .\qquad (3)
```

Pinch to the pair and its complement. The case $`p=0`$ is immediate by positivity. In the normalized two-level block use an off-diagonal test with modulus $`\lambda`$ and phase aligned to the entry. For $`w=\tfrac{1}{2}\ln(u_s/u_t)`$ the log partition increment is

```math
\ln\cosh\sqrt{w^2+\lambda^2}-\ln\cosh w
\le\lambda^2\,\frac{\tanh w}{2w}
=\lambda^2 L(u_s,u_t)/m.
```

The derivative in $`\lambda^2`$ decreases because $`\tanh y/y`$ decreases for $`y\gt 0`$. The relative entropy variational inequality, optimized over $`\lambda`$, now gives

```math
\eta\ge D_{\mathrm{Ber}}(p\Vert m)+\frac{m z^2}{p L(u_s,u_t)}.
```

For $`p\le m`$ this suffices. Otherwise Taylor integration gives $`pD_{\mathrm{Ber}}(p\Vert m)\ge(p-m)^2/[2(1-m)]`$, since $`t(1-t)\le p(1-m)`$ on $`[m,p]`$. Maximize $`\eta(p-m)-(p-m)^2/[2(1-m)]`$ and use $`L\le m/2`$. By superadditivity and homogeneity of the [logarithmic mean](quadratic-output.md#off-diagonal-entries),

```math
\begin{aligned}
L(\tau_s,\tau_t)&\ge(1-2k)L(u_s,u_t)+k\\
&\ge L(u_s,u_t)+k(1-m).
\end{aligned}
```

This proves (3), including $`m=1`$ since then $`p=1`$.

### Block notation

Write $`X_{st}=\sqrt{\rho} B_{st}\sqrt{\rho}`$ in output blocks. The compressed, transposed input observables satisfy $`-R_s I\le B_{ss}\le R_s I`$ and, for $`s\lt t`$,

```math
B_{st}=\sqrt{\eta L(\tau_s,\tau_t)}(A_{st}+i C_{st}),\qquad B_{ts}=B_{st}^\dagger.
```

Both $`A_{st},C_{st}`$ are Hermitian contractions. Indeed their numerical expectations are the real and imaginary parts of output entries divided by the displayed scale, with complex conjugation of the test input as needed. The extra slack in (3) applies to both squared norms.

## An explicit bound in every dimension

The [Schmidt inequality](entropy-comparison.md#schmidt-weights) says that for positive $`p,q,u,v`$,

```math
F=pq\,j(pu,qv)\le H=\tfrac{p+q}{2}h(u,v).\qquad (4)
```

On a pair $`s\lt t`$, (4) bounds the sum from both orientations of $`J_Q(X)`$ by

```math
h(\tau_s,\tau_t)\mathrm{Tr}\,\rho(B_{st}B_{st}^\dagger+B_{st}^\dagger B_{st})
=2\eta\mathrm{Tr}\,\rho(A_{st}^2+C_{st}^2)\le4\eta.
```

We call the replacement of $`F`$ by $`H`$ the coordinate bound. On a diagonal block the coordinate bound is $`\mathrm{Tr}\,\rho B_{ss}^2/\tau_s\le2\eta(1-\tau_s)`$. It also holds for $`K`$ alone on that block, since $`pq\,h(p,q)\le(p+q)/2`$.

### Keeping only the negative part

Complete the off-diagonal terms of (1) without restriction, giving the pair estimate above. On block $`s`$ write $`B=B_{ss}`$, $`r=R_s`$, $`t=\tau_s`$, $`q=(P_B)_{ss}`$. For the linear term against $`Y_{ss}\ge0`$, replace $`B`$ by $`-B_-`$, where $`B_-=(-B)_+`$. After completing the square the diagonal contribution to (1) is bounded by

```math
\frac{1}{2t}\mathrm{Tr}\,\rho(B^2+B_-^2)\le
\frac{3r^2-r(q-t)}{4t}.
```

Here $`S\le K`$, $`\mathrm{Tr}\,\rho B=q-t`$, and the chord on $`[-r,r]`$ gives $`x^2+x_-^2\le(3r^2-rx)/2`$.

### Subtracting the marginal

Pinching $`P_B`$ in (2) lets us subtract at least $`\sum_s d(q_s,t_s)`$, where $`d(q,t)=q\ln(q/t)-q+t`$ and $`t_s=\tau_s`$. With $`a=r/(4t)`$,

```math
\sup_{q\ge0}\{-a(q-t)-d(q,t)\}=t(e^{-a}-1+a)\le ta^2/2.
```

Thus each diagonal contributes at most $`25r^2/(32t)=25\eta(1-t)/16`$ after subtraction. Since $`\sum_s(1-\tau_s)\le b-1`$, summation proves

```math
\frac{C_E}{\eta}\le2b(b-1)+\frac{25}{16}(b-1)=W_b+\frac{9}{16}(b-1).\qquad (5)
```

This argument holds at every signal strength and every finite Schmidt rank. It gives $`G_2\le89/16`$ directly. The [exact qubit value](qubit-optimum.md) is smaller. The next steps improve the dependence on $`b`$ by treating comparable and widely separated levels differently.

## Many comparable levels cannot saturate

For an output index set $`U`$ write $`Q_U,X_U`$ for principal compressions, including the full reference. Denote by $`\mathcal{B}(U)`$ the right side of (1) on this block, with the last two terms maximized over all positive semidefinite tests. Completing the square without the sign constraint bounds $`\mathcal{B}(U)`$ by $`J_{Q_U}(X_U)`$, which the coordinate bound limits to $`2\eta |U|^2`$.

**Lemma.** Some absolute $`\gamma\gt 0`$ and $`n_0`$ satisfy $`\mathcal{B}(U)\le(2-\gamma)n^2\eta`$ whenever $`n=|U|\ge n_0`$ and all $`\tau_s`$ in $`U`$ belong to $`[u,2u]`$ for some $`u\gt 0`$.

Suppose the lemma fails. Take a sequence with $`n\to\infty`$ and $`\mathcal{B}(U)=(2-o(1))n^2\eta`$. Every nonnegative loss through $`J`$, (4), and the coordinate bound is $`o(n^2\eta)`$. In particular, for a uniformly random off-diagonal coordinate $`G`$ from the list of $`A_{st},C_{st}`$ in $`U`$,

```math
\mathbb E\mathrm{Tr}\,\rho(I-G^2)=o(1),\qquad \eta/u=o(1).
```

For the second assertion, $`nu\le\mathrm{Tr}\,\tau\lt 4/3`$ gives $`u\to0`$. All $`u_s\le 2u/(1-2k)`$ here, so (3) saves at least a constant times $`\eta/u`$ on each squared norm for large $`n`$.

### Consequences of near equality in the Schmidt inequality

In (4) use $`a=p d_s`$, $`c=q d_t`$, $`d_s=\tau_s/u\in[1,2]`$ and take the two output arguments to be $`d_s,d_t`$. Write $`z=(a-c)/(a+c)`$, $`w=(p-q)/(p+q)`$. Then

```math
1-F/H\ge c_0(z^2+w^2)\qquad (6)
```

for an absolute $`c_0\gt 0`$. Indeed, $`F/H=(1+f(z)/z)/(2d)`$ where $`f=\operatorname{arctanh}`$ and $`d=(f(z)-f(w))/(z-w)`$, using continuous extensions. The degree-two term of $`d-(1+f(z)/z)/2`$ is $`((z+w)^2+w^2)/6`$. Higher even degrees are nonnegative. For opposite signs this follows from $`(1+t^{2j+1})/(1+t)\ge1/2`$ for $`t\ge0`$, and for equal signs it is immediate. Normalize $`p+q=1`$. Compactness gives (6) away from zero since $`F/H\to0`$ at either endpoint uniformly in $`d_s,d_t`$.

Put $`R=\rho\otimes\mathrm{diag}(d_s)`$ on this block and define $`W`$ by

```math
X_U=\sqrt{2\eta u}\sqrt{R}\,W\sqrt{R},\qquad
W_{st}=\frac{B_{st}}{\sqrt{2\eta u\,d_sd_t}}.
```

Every block of $`W`$ has uniformly bounded operator norm by the bounds on $`B_{st}`$ and $`1\le d_s\le2`$. By (6) and the total loss,

```math
\sum_{i,j,s,t}(p_i+p_j)(z^2+w^2)|(W_{st})_{ij}|^2=o(n^2).\qquad (7)
```

Here $`p=p_i,q=p_j`$. Indeed the coordinate weights after division by $`2\eta`$ are $`d_s d_t H`$, comparable to $`p_i+p_j`$.

### A sign change contradicts positivity

Let $`V=\sqrt{R} W\sqrt{R}`$. In the $`R`$ eigenbasis, $`S_R(V)`$ has weight $`(a+c)(1-z^2)/2`$ on $`|W_{is,jt}|^2`$. By (7),

```math
\begin{aligned}
\Vert [\sqrt{R},W]\Vert_2&=o(n),\\
\mathrm{Tr}\,RW^2&=S_R(V)+o(n^2)=(1+o(1))n^2.\qquad (8)
\end{aligned}
```

Here $`\Vert \cdot\Vert_2`$ is the Hilbert–Schmidt norm. The first estimate follows from $`(\sqrt a-\sqrt c)^2\le(a+c)z^2`$, and the difference between the trace and the $`S`$ form has weights $`(a+c)z^2/2`$. For the last equality, the ratio of the $`S`$ weight to the coordinate weight is $`1/d`$, where $`d`$ is the divided difference above. It tends uniformly to one as $`z,w\to0`$, and lies in $`[0,1]`$. Equation (7) controls the complement. To keep track of the sign constraint, define

```math
S_R^+(V)=\sup_{Z\ge0}\{-2\mathrm{Tr}\,VZ-\mathrm{Tr}\,RZ^2\}.
```

Rescaling the test in (1) gives $`\mathcal{B}(U)/\eta=K_R(V)+S_R^+(V)`$. Near saturation therefore implies $`S_R(V)-S_R^+(V)=o(n^2)`$. Removing $`\sqrt{R} W_+\sqrt{R}`$ from $`V`$ and then completing the square gives an upper bound of $`\mathrm{Tr}\,R W_-^2`$ for $`S_R^+(V)`$, by $`S_R(\sqrt{R} H\sqrt{R})\le\mathrm{Tr}\,RH^2`$. As $`S_R(V)-o(n^2)\le\mathrm{Tr}\,R W_-^2\le\mathrm{Tr}\,RW^2=S_R(V)+o(n^2)`$, we have

```math
\Vert W_+\sqrt{R}\Vert_2=o(n).\qquad (9)
```

### A typical coordinate reverses the sign

Equation (7) implies $`\mathbb E\Vert [G,\sqrt{\rho}]\Vert_2^2=o(1)`$ by $`(\sqrt p-\sqrt q)^2\le(p+q)w^2`$ and the two orientations of each block.

For any two distinct coordinates $`G,H`$, compress an output $`x`$, $`\sigma`$ and $`\tau`$ to the at most four levels involved. Pinching gives $`D_{\mathrm{ext}}(x\Vert \sigma)\le\eta`$ on this compression. The [entry bounds](#one-center-for-every-coordinate) give $`\Vert x-\tau\Vert\le8\sqrt{\eta u}`$ and $`\Vert \sigma-\tau\Vert\le\eta/3`$. Since $`\tau\ge uI`$, each point of the segment from $`\sigma`$ to $`x`$ is at most $`(1+D)\tau`$ for $`D=8\sqrt{\eta/u}=o(1)`$ along our sequence. Order comparison of the [entropy Hessian](bkm_geometry.md#monotonicity-in-the-reference-operator) and Taylor integration give

```math
K_\tau(x-\sigma)\le 2\eta(1+D).
```

For any unit vector in the reference support, take its conjugate input in the Schmidt basis. The two real coordinates contribute $`2\eta(\langle G\rangle^2+\langle H\rangle^2)`$ to the left side, including when they come from the same entry. Thus $`\Vert (G\pm H)/\sqrt{2}\Vert^2\le1+D`$ uniformly. Put $`l_G=\mathrm{Tr}\,\rho(I-G^2)`$ and $`Z_\pm=(1+D)I-(G\pm H)^2/2`$. Since $`0\le Z_\pm\le(1+D)I`$,

```math
\Vert \{G,H\}\sqrt{\rho}\Vert_2^2=\Vert (Z_{-}-Z_{+})\sqrt{\rho}\Vert_2^2
\le2(1+D)(2D+l_G+l_H).
```

The average is $`o(1)`$, even for independent labels since coinciding labels cost at most $`4/[n(n-1)]`$ in the average.

Choose one $`G`$ for which the sum of the commutator error, $`l_G`$ and the average anticommutator error over $`H`$ tends to zero. Then $`\Vert (I-G^2)\sqrt{\rho}\Vert_2^2\le l_G=o(1)`$. Put $`U_0=G\otimes I`$. The identity

```math
GHG+H=\{G,H\}G+H(I-G^2)
```

lets us move $`\sqrt{\rho}`$ past the rightmost $`G`$ in the first term. The error is bounded by $`2\Vert [G,\sqrt{\rho}]\Vert_2`$. Each off-diagonal block of $`W`$ is a linear combination of two coordinates with bounded coefficients. Summing squared errors over those blocks gives $`o(n^2)`$, and the $`n`$ diagonal blocks contribute $`O(n)`$. Thus

```math
\Vert (U_0 W U_0+W)\sqrt{R}\Vert_2=o(n).
```

By (8), Cauchy–Schwarz and the commutator identity,

```math
\begin{aligned}
\mathrm{Tr}\,\sqrt{R} W\sqrt{R} W
&=\mathrm{Tr}\,RW^2-\tfrac{1}{2}\Vert [\sqrt{R},W]\Vert_2^2,\\
\mathrm{Tr}\,\sqrt{R} W\sqrt{R} U_0 W U_0
&=-n^2+o(n^2).
\end{aligned}
```

Replace both occurrences of $`W`$ in the second trace by $`-W_-`$. By (9) and Cauchy–Schwarz the error is $`o(n^2)`$. In detail, $`\Vert W_+ U_0\sqrt{R}\Vert_2\le\Vert W_+\sqrt{R}\Vert_2+\Vert W_+[U_0,\sqrt{R}]\Vert_2=o(n)`$, since $`W_+^2\le W^2`$ gives

```math
\begin{aligned}
\Vert W_+[U_0,\sqrt{R}]\Vert_2^2
&\le\sum_{s,t}d_t\Vert W_{st}[G,\sqrt{\rho}]\Vert_2^2\\
&\le2n^2\sup_{s,t}\Vert W_{st}\Vert^2\Vert [G,\sqrt{\rho}]\Vert_2^2=o(n^2).
\end{aligned}
```

The resulting trace is nonnegative because both $`\sqrt{R} W_-\sqrt{R}`$ and $`U_0W_-U_0`$ are positive. This contradiction proves the lemma.

## Controlling isolated levels

Select any subset of levels and set $`e_s=\sqrt{2\eta/\tau_s}`$ there, zero elsewhere. Put $`D=\rho\otimes\mathrm{diag}(e_s\tau_s)`$. The selected diagonal blocks obey $`-X_{ss}\le D_{ss}`$. For each selected $`s`$, discard only $`-\tfrac{1}{2}\mathrm{Tr}\,Q_{ss}Y_{ss}^2`$ in (1). Retain all terms involving $`Y_{st}Y_{ts}`$ for $`s\ne t`$. Bound the selected diagonal linear terms together by $`\mathrm{Tr}\,DY`$. This leaves their $`K/2`$ charge at most $`\eta(1-\tau_s)`$ each.

### A derivative controls the discarded terms

Hold $`X,D`$ fixed as $`Q`$ varies. For $`Q\gt 0`$ define $`F_\pm(Q)=\int_0^\infty\mathrm{Tr}\,(\pm X-tQ)_+\,dt`$. Then

```math
\begin{aligned}
2(F_++F_-)&=K_Q(X),\\
\mathrm{Tr}\,DY&\le\mathrm{Tr}\,DA=-2\partial_D F_-(Q)\le-\partial_D K_Q(X).\qquad (10)
\end{aligned}
```

Indeed, writing $`W_s=(Q+sI)^{-1/2}X(Q+sI)^{-1/2}`$, the count of eigenvalues of $`\pm W_s`$ above $`t`$ equals the count for $`\pm X-tQ`$ above $`ts`$. Integrating in $`s`$ then $`t`$ with weight $`2t`$ gives $`2F_\pm=\int_0^\infty\mathrm{Tr}\,[(\pm W_s)_+^2]\,ds`$. Sum and use the resolvent identity for $`K`$. Differentiation is valid off the finitely many roots of $`\det(\pm X-tQ)`$, with a common bounded integration interval locally and derivative dominated by $`t\mathrm{Tr}\,D`$. Both functions decrease along $`D`$, and $`E_t=0`$ for $`t\ge1`$ by $`P\ge0`$.

### Separated pairs leave a strict surplus

In (4) let $`u=\tau_s\le v=\tau_t`$, $`\ell=\ln(v/u)\ge16`$, and suppose $`e_s,e_t\le1/4`$. With $`K'=pq h(pu,qv)`$ and $`\partial=e_s u\partial_u+e_t v\partial_v`$, we have

```math
F-\partial K'\ \le\ (1-c_1\ln(\ell)/\ell)H\qquad (11)
```

for an absolute $`c_1\gt 0`$. Here $`e_t\le\sqrt{6}\,e^{-\ell/2}`$ since $`u\ge\eta/3`$. In units $`p/v`$, put $`r=p/q`$, $`x=r e^{-\ell}`$, $`f=-\ln x/(1-x)`$, $`g=-xf'(x)`$. At $`x=1`$ use $`f(1)=1`$ and $`g(1)=1/2`$ by continuity. The scaled $`K',F,H`$ are respectively

```math
f,\quad f/2+1/(1+x),\quad (1+1/r)\ell/[2(1-e^{-\ell})].
```

The scaled $`-\partial K'`$ is $`e_s g+e_t(f-g)`$, with $`0\le g\le1`$ and $`f-g\ge0`$ by $`\ln x\le x-1`$ and $`1-1/x\le\ln x`$. For $`x\le1`$, $`f\le-\ln x+1\le\ell+1+1/r`$. Twice the scaled gap $`H-F`$ is at least $`\ln r+\ell/r-3\ge\ln(15\ell/16)-2+\ell/(16r)`$. For $`x\ge1`$, $`f\le1`$ gives at least $`\ell-2+\ell/r`$. In both cases twice the scaled derivative cost is at most
$`1/2+2\sqrt{6} e^{-\ell/2}(\ell+1+1/r)\le0.53+0.002/r`$.
Check both coefficients at $`\ell=16`$ and differentiate. The difference dominates $`0.04(1+1/r)\ln\ell`$ for $`\ell\ge16`$, proving (11), for instance with $`c_1=0.03`$.

## Summing over all scales

Partition the levels by

```math
2^j\eta/3\le\tau_s\lt 2^{j+1}\eta/3,\qquad j=0,1,\ldots
```

and let $`n_j`$ be the populations. Call a bin large if $`n_j\ge M`$, where $`M\ge n_0`$ is fixed so that $`\gamma M\ge4`$ in the lemma. Otherwise call it small. Select only the levels in small bins with $`j\ge J_0`$, for an absolute cutoff $`J_0`$ chosen below.

### Accounting before the derivative

Use (1) and discard the nonpositive marginal correction in (2). Budget $`\eta(1-\tau_s)`$ for each level and $`4\eta`$ for each pair. Their sum is at most $`\eta W_b`$.

For a large bin apply the lemma to its principal block. Its internal budget is at least $`2n_j(n_j-1)\eta`$, leaving at least $`(\gamma/2)n_j^2\eta`$ in savings. The unselected small bins together have fewer than $`M J_0`$ levels. Completing their diagonal terms without constraints costs at most $`M J_0\eta`$ beyond budget. For selected levels apply (10). All remaining pairs can be completed without constraints at the $`J`$ cost, since the single $`Y`$ in (1) has positive principal compressions and the cross terms separate. No derivative cost is incurred inside large bins.

### Accounting for the derivative

Take $`J_0`$ large enough that $`e_s\le\sqrt{6}\,2^{-J_0/2}\le1/4`$. For every pair with $`\ell_{st}=|\ln(\tau_s/\tau_t)|\ge16`$, (11) bounds the combined $`J`$ and derivative charge by $`4\eta(1-c_1\ln\ell_{st}/\ell_{st})`$.

For the other pairs, monotonicity and homogeneity of $`h`$ bound the derivative charge by $`\max(e_s,e_t)`$ times their $`K`$ cost, at most $`8\eta\max(e_s,e_t)`$ because $`K\le2J`$. A diagonal costs at most $`2\eta e_s`$ extra. Levels in a pair with $`\ell_{st}\lt 16`$ are at most $`25`$ bins apart. Contributions between small bins, including the diagonal, are therefore bounded by a constant times

```math
\eta M^2\sum_{j\ge J_0}2^{-j/2}=O(\eta).
```

Each large bin has at most $`51M`$ neighboring small-bin levels. Their derivative charge against it is at most $`8\cdot51 M\sqrt{6}\,2^{-J_0/2} n_j\eta`$. Increasing $`J_0`$ once absorbs this in $`(\gamma/4)n_j^2\eta`$. Thus there are absolute constants $`K_0,c_2\gt 0`$ such that

```math
\boxed{\displaystyle
\frac{C_E}{\eta}\le W_b+K_0-c_2\left(
\sum_{j:n_j\ge M} n_j^2+
\sum_{s\lt t:\ \ell_{st}\ge16}\frac{\ln\ell_{st}}{\ell_{st}}\right).}\qquad (12)
```

Combining (12) with (5) proves Theorem 1. Both upper envelopes increase with $`b`$, so they also cover smaller effective output dimension. Equation (12) itself uses the actual dimension and the [small-radius regime](#one-center-for-every-coordinate).

## Rates within a fixed additive window

**Theorem 2.** Fix $`D\gt 0`$. Among channels with arbitrary finite sender, effective output dimension at most $`b`$, $`C\gt 0`$ and $`C_E/C\ge W_b-D`$, the supremum of $`C`$ in nats per use is

```math
\exp\!\left[-\Theta_D\!\left(b^2(\ln b)^2\right)\right]
\qquad (b\to\infty).
```

The supremum of $`C_E`$ has the same exponential order. Measure-and-prepare channels attain the lower estimate.

### Bounded occupancy of spectral intervals

For large $`b`$ the support has dimension $`b`$ by (5), and the [large-radius estimate](#one-center-for-every-coordinate) is too small. Since $`C_E/\eta\ge W_b-D`$, (12) bounds both sums by constants depending only on $`D`$. Every bin consequently has $`O_D(1)`$ levels, including the small bins. Any interval of length $`16`$ in the sorted log spectrum $`x_s=\ln\tau_s`$ intersects at most $`26`$ bins, so it contains $`O_D(1)`$ points. Write $`T=x_b-x_1`$.

### Counting distances

For each integer $`k`$ between a sufficiently large constant $`k_D`$ and $`b/2`$, all distances $`x_{s+k}-x_s`$ are at least $`16`$ and at least $`c_D k`$ by the occupancy bound. Their sum is at most $`kT`$ by telescoping. At least $`b/4`$ distances at each such $`k`$ are at most $`4kT/b`$. Consequently

```math
O_D(1)\ge\sum_{\ell_{st}\ge16,\ s\lt t}\frac{\ln\ell_{st}}{\ell_{st}}
\ \ge\ \mathrm{const}_D\,\frac{b^2}{T}
\sum_{k=k_D}^{\lfloor b/2\rfloor}\frac{\ln k}{k}.
```

Hence $`T=\Omega_D(b^2\ln^2 b)`$. Since $`\eta/3\le\tau_s\le1`$, $`\eta\le3e^{-T}`$. Also $`C_E\le2b^2\eta`$ and $`C\le C_E`$, giving the required upper bounds.

### A matching family at nonzero signal

Choose constants $`A,B\ge1`$, set $`a=B b(1+\ln b)^2`$, and use a normalized geometric output spectrum with adjacent log spacing $`a`$. Use the [full Clifford construction](spectral-optimum.md#attainment-at-every-fixed-spectrum), orienting each pair from the smaller eigenvalue to the larger. Use the matching output directions, Schmidt weights $`(p,1-p)`$ with odds $`z=A b^2`$, $`p=z/(1+z)`$, and a maximally mixed extra register. Its quadratic gain score $`S`$ includes $`b-1`$ diagonal units. For a pair $`k`$ steps apart its contribution is

```math
4p\,\frac{1-e^{-ka}}{1-ze^{-ka}}\left(1-\frac{\ln z}{ka}\right)
\ \ge\ 4p\left(1-\frac{\ln z}{ka}\right)
```

for large $`b`$. There are $`b-k`$ such pairs. Since $`W_b=(b-1)+4\binom{b}{2}`$ and $`\sum_{k=1}^{b-1}1/k\le1+\ln b`$,

```math
\begin{aligned}
W_b-S&\le 2b(b-1)(1-p)+\frac{4b\ln z}{a}(1+\ln b)\\
&\le 2/A+4(\ln A+2)/B.
\end{aligned}
```

Let $`N=b^2-1`$, $`\lambda_{\min}`$ be the least baseline eigenvalue and $`t=\lambda_{\min}/(A b^2 N)`$. Measure $`(I\pm\Gamma_j)/(2N)`$ and prepare $`\sigma\pm Nt F_j`$, where $`\Gamma_j`$ are the Clifford generators and $`F_j`$ are traceless $`K_\sigma`$-orthonormal directions. Since $`h(u,v)\ge1`$ on the spectrum, $`\Vert F_j\Vert\le\Vert F_j\Vert_2\le1`$. Thus each preparation is between $`(1-\alpha)\sigma`$ and $`(1+\alpha)\sigma`$ for $`\alpha=1/(A b^2)`$. Tensor with the positive unnormalized reference state conditional on the measurement outcome and sum. This gives

```math
(1-\alpha)\rho\otimes\sigma\le P\le(1+\alpha)\rho\otimes\sigma
```

uniformly in the Schmidt weights. The product input marginal above has zero generator expectations, so $`P_B=\sigma`$. All single outputs have squared $`K_\sigma`$ distance at most $`t^2`$ from $`\sigma`$ by anticommutation. Opposite eigenstates of one generator attain that radius about their average. The [Hessian estimates](bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound) and additivity for these channels give

```math
\frac{t^2}{2(1+\alpha)}\le C=\eta\le\frac{t^2}{2(1-\alpha)},\qquad
\frac{C_E}{C}\ge S\,\frac{1-\alpha}{1+\alpha}.
```

Since $`S\le W_b\le 2b^2`$, the finite-signal loss is at most $`2\alpha S\le4/A`$. Choose $`A,B`$ so the total loss is below $`D`$. Since $`\lambda_{\min}\ge e^{-(b-1)a}/b`$, we have $`\ln(1/t)=O_D(b^2(\ln b)^2)`$. The ordinary lower bound and $`C_E\ge C`$ prove the lower estimate for both suprema.
