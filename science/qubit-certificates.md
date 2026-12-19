# Interval certificates for the qubit optimum

[Theorem and scalar tests](qubit-optimum.md) · [Reproduction instructions](../verification/README.md)

This is the computer-assisted part of the [qubit upper bound](qubit-optimum.md#completing-the-proof). We must prove $`I(R:B)\le g_*\eta`$ when $`u`$ is the smaller eigenvalue of the Holevo center and $`0\lt \eta=\chi\lt f(1/3)`$. Recall that $`g_*=\ln(4/3)/f(1/3)`$. The proof works over continuous regions. All decimal endpoints are exact rationals.

| Region | Coordinates | Certificate |
|---|---|---|
| Small center, $`0\lt u\le0.01`$ | $`u`$ and $`c=\eta/u`$ | Analytic tails and 3,227 rectangles |
| Middle, $`0.01\le u\le0.5`$ | $`u`$ and $`\eta`$ | 2,500 rectangles up to the cutoffs below |
| Neighborhood of equality | Transverse Bloch radius $`s`$ | 130 intervals covering $`[0.27,0.40]`$ |

Run [replay.py](../verification/qubit/replay.py) and [local_log.py](../verification/qubit/local_log.py) as directed in the [verification guide](../verification/README.md). The first reads the [rational witnesses](../verification/qubit/witness.json.gz) and checks every bound and the full cover. The second verifies the interval estimates near equality.

## Bounds used on the rectangles

Use the [coherence, product metric and trace tests](qubit-optimum.md#scalar-tests-for-an-upper-bound) with $`W=\eta/h_u`$ unless a smaller squared coherence bound is proved. The goal on each rectangle is $`I(R:B)\le g\eta`$ for a specified rational $`g\lt g_*`$. Write $`p,q`$ for lower and upper population bounds. The letters $`a,b`$ in this proof denote scalar arguments or interval endpoints.

For arbitrary positive $`a,b`$ put

```math
P(a,b)=\sup_{0\lt v\lt 1} 2v(1-v)j(va,(1-v)b)
=\frac{\Phi(a/(a+b))}{a+b}.
```

This expression decreases in each argument by the integral for $`h`$ and the explicit SLD kernel.

### Shifted pinching test

Write $`D=\operatorname{diag}(A,B)`$, $`O=\omega-D`$. For $`k\gt 0`$ set $`F=k\eta\rho\oplus 0`$, $`C=D+F`$. When $`q\lt 1`$, $`C`$ is faithful on the reference support tensored with the two output levels. The pinching identity and the [averaged-metric comparison](entropy-comparison.md#relative-entropy-comparison) give

```math
\begin{aligned}
D(\omega\Vert D)&=D_{\mathrm{ext}}(\omega\Vert C)-D_{\mathrm{ext}}(D\Vert C)\\
&\le J_C(O)+J_C(F)-\tfrac12 K_C(F)\\
&\le J_C(O)+\tfrac12\operatorname{Tr}F.
\end{aligned}
```

Here block-diagonal and block-off-diagonal matrices are orthogonal in $`J_C`$. Along the segment $`C-tF`$ the BKM form dominates $`K_C`$ by [order monotonicity](bkm_geometry.md), proving the lower bound on the subtracted divergence by Taylor integration, with singular endpoints obtained by a limit. Both $`K`$ and $`S`$ decrease with the reference in positive order. This follows from the inverse-resolvent formula and tensor-product order for $`K`$, and from the inverse of the arithmetic mean of left and right multiplication for $`S`$. In particular $`S_C(F)\le S_C(C,F)=\operatorname{Tr}F`$ by positivity preservation of the SLD inverse and $`F\le C`$. The product lower bound $`C\ge\rho\otimes\operatorname{diag}(p+k\eta,1-q)`$ then bounds the off-diagonal contribution as in the product metric test. Thus it suffices that

```math
1+k/2+4P(p+k\eta,1-q)/h_u\le g.
```

### Analytic tails

For $`0\lt u\le0.01`$ take $`g=20319/4000=5.07975`$. In this subsection $`w=\ln(1/u)`$.

For $`\eta\ge1/12`$, the transverse test $`2z^2\le f(2z)\le\eta`$ and the [trace bound](qubit-optimum.md#completing-the-proof) give $`I/\eta\le1+\ln2\sqrt{2/\eta}\le1+\sqrt{24}\ln2\lt 5.07975`$. Otherwise write $`c=\eta/u`$ and $`F_0(r)=r\ln r-r+1`$. Since $`D_{\mathrm{Ber}}(ru\Vert u)\ge uF_0(r)`$, for $`c\ge2`$ we may take $`p=0,q=2\eta`$ using $`F_0(2c)\ge c`$ by its value and derivative at 2. The product metric test then has $`t=\eta\ge u`$ and

```math
J/\eta\le 4+1/(1-\eta)\le g+g^2\eta/2.
```

Since $`e^{g\eta}\ge1+g\eta+(g\eta)^2/2`$, this suffices for the product metric test. This argument for $`c\ge2`$ also applies on the middle rectangles below. It uses only $`u\le\eta/2`$ and $`\eta\lt 1/12`$.

For $`c\le 2`$ in the small-center region take $`q=4u`$ since $`F_0(4)\gt 2`$. When $`w=\ln(1/u)\ge32`$ we have $`h_u\ge w`$ since $`-\ln(1-u)\le2u`$. If $`c\le4/5`$ we may take $`p=u/25`$ by $`F_0(1/25)\gt 4/5`$. Then $`z=(g-1)h_u/4`$ satisfies $`(1-q-p)z\ge w`$ and $`pz\ge u`$. Hence $`\ln(1+e^{-(1-q-p)z})\le pz`$, which proves the coherence test.

For $`w\ge32`$ and $`4/5\le c\le2`$ take $`p=0`$ and choose $`k=8/w`$ in the pinching test. Put $`a=6.4u/w\le k\eta`$, $`b=1-4u`$. With $`x=v/(1-v)`$ and $`t=ax/b`$,

```math
bP(a,b)=\sup_{x\gt 0}\frac{x}{1+x}\left[\frac{-\ln t}{1-t}+\frac{2}{1+t}\right].
```

The bracket is decreasing in $`t`$, including by continuity at one. For $`x\le e^{w/2}`$ we have $`t\le10^{-6}`$, so $`-t\ln t/(1-t)\le0.001`$. The bracket is bounded above by $`w+\ln(w/6.4)+2.001-\ln x`$. Multiplying this bound by $`x/(1+x)`$ gives an expression with global maximum $`z`$ determined by $`z+\ln z=w+\ln(w/6.4)+1.001`$, by elementary differentiation. The maximum is at most $`w-1/2`$ since $`\ln(6.4)+\ln(1-1/(2w))\gt 1.501`$. For $`x\ge e^{w/2}`$ evaluate the decreasing bracket at $`x=e^{w/2}`$, giving an upper bound $`w/2+\ln(w/6.4)+2.001\le w-1/2`$. Consequently

```math
I(R:B)/\eta\le1+4/w+4(w-1/2)/(bw)\le5+2/w+0.001\lt g.
```

### Population bounds and coherence test

Put $`c=\eta/u`$. For each rectangle $`a\le u\le b`$, $`c_0\le c\le d`$, fixed-ratio divergence $`D_{\mathrm{Ber}}(u x\Vert u)/u`$ increases with $`u`$ since the binary divergence is convex along this ray, starts at zero and the secant slope is increasing. Equivalently, shrinking both Bernoulli probabilities by the same factor $`r\in[0,1]`$ mixes both distributions with mass at failure, so the divergence decreases to at most $`r`$ times its original value. The verifier checks proposed population ratios $`x\in[0,1]`$ and $`y\in[1,1/a]`$ so that all populations lie in $`[ux,uy]`$. It certifies that at $`a`$ the divergence divided by $`a`$ exceeds $`d`$ at either proposed endpoint, or uses the outer endpoints zero and $`1/a`$. The claim follows by monotonicity in the population on each side of $`u`$.

Explicitly, for $`v=x,y`$ in $`(0,1/a)`$ it checks

```math
v\ln v+(1/a-v)\ln\frac{1-av}{1-a}\gt d.
```

Set $`p_0=ax`$, $`B_0=1-by`$ and choose a positive lower bound $`H`$ on $`h_b\le h_u`$. Indeed $`h_u=2\operatorname{arctanh}(1-2u)/(1-2u)`$ decreases to two. For the coherence test require $`B_0\gt 0`$ and check $`e^{-p_0 z}+e^{-B_0 z}\le1`$ at $`z=(g-1)H/4`$.

### Product metric test over a rectangle

Put $`E=c_0 a`$, $`T=(x+y)/2`$, $`t=Tu`$. Require $`E\gt 0`$ and $`Tb\lt 1`$. Even if $`uy\gt 1`$, the diagonal displacement is bounded by $`u(y-x)/2`$. In the small-center region the ratio $`\Phi(t)/h_u`$ is at most $`P(Ta,1-Tb)/H`$ by monotonicity. In the middle region use the upper bound

```math
\frac{1-Ta}{1-Tb}\frac{\Phi(Ta)}{H}.
```

Indeed both arguments of the kernel at $`t`$ are at least $`(1-Tb)/(1-Ta)`$ times the corresponding arguments at $`Ta`$. Use homogeneity of degree $`-1`$. When $`T\ge1`$ and $`Tb\le1-b`$, one also has $`u\le t\le1-u`$, so $`\Phi(t)\le h_t\le h_u`$ by the [Schmidt-weight inequality](entropy-comparison.md#schmidt-weights) and symmetry. In this case take the smaller of the specified upper bound and one.

Denote the resulting bound by $`R`$. The verifier checks

```math
1+E\left[\frac{(y-x)^2}{4c_0T(1-Tb)}+4R\right]\le e^{gE}.
```

The bracket bounds $`J/\eta`$ by the product metric test. Since $`\eta\ge E`$ and $`(e^{g\eta}-1)/\eta`$ increases, this suffices.

### Bounding the kernel maximum

For $`A,B\gt 0`$, the function $`F(v)=2v(1-v)j(vA,(1-v)B)`$ on $`[0,1]`$ is concave, with endpoints zero. By the integral formula for $`h`$, it is enough to check concavity of $`v(1-v)/(av+b(1-v))`$ for $`a,b\gt 0`$. Its second derivative is $`-2ab/(av+b(1-v))^3`$. Endpoint coefficients follow by continuity on the interior.

The tangent at any supplied $`0\lt v\lt 1`$ majorizes $`F`$ everywhere. Consequently

```math
P(A,B)\le\max\{F(v)-vF'(v),F(v)+(1-v)F'(v)\}.
```

With $`m=vA`$, $`n=(1-v)B`$, $`H_0=h(m,n)`$, the derivative used in this bound is determined by

```math
\frac{dH_0}{dv}=
\begin{cases}
\displaystyle\frac{1/[v(1-v)]-(A+B)H_0}{m-n},&m\ne n,\\
\displaystyle-\frac{A-B}{2m^2},&m=n.
\end{cases}
```

The equal-argument formula follows from the integral for $`h`$. Both tangent endpoints depend affinely on $`H_0`$, so checking both ends of its enclosure suffices.

## Small-center rectangles

The verifier covers $`2^{-47}\le u\le 1/100`$, $`0\le c\le2`$ with $`g=5.07975`$. This overlaps the analytic tail since $`47\ln 2\gt 32`$. On a rectangle $`[a,b]\times[c_0,d]`$, use $`p_0,B_0,H,E`$ as above. Each row must satisfy one of four tests. Only the coherence test permits $`E=0`$.

- **Coherence and metric.** Check the corresponding inequalities above.
- **Pinching.** With $`k=8/H`$, check $`1+k/2+4P(p_0+kE,B_0)/H\le g`$. Monotonicity and $`\eta\ge E`$ justify the substitutions.
- **Trace.** Use the tangent coefficients below.

For a rational $`0\lt t\le1`$ put $`U=\ln(1+t^{-2})`$, $`V=\ln(1+t^2)`$. In the [trace test](qubit-optimum.md#trace-test) at $`x_0=\ln t`$ the derivative and intercept give

```math
\begin{aligned}
r'&=tU-V/t,\qquad d'=B_0t-p_0/t,\\
\alpha&=r'/d',\qquad\beta=2(B_0V-p_0U)/d'.
\end{aligned}
```

Require $`0\le p_0\lt B_0`$, $`d'\gt 0`$, $`r'\ge0`$ and $`B_0V-p_0U\ge0`$. At $`t=1`$, $`r'=0`$ exactly. Finally check

```math
4r'/H+2(B_0V-p_0U)/\sqrt{HE}\le(g-1)d'.
```

This implies $`4\alpha W+\beta\sqrt W\le(g-1)\eta`$ by $`W\le\eta/H`$ and $`\eta\ge E`$. The small-center cover has 363 coherence, 1,415 metric, 310 pinching and 1,139 trace rectangles.

## Middle rectangles

Take $`g=5.0797593302`$ and cover the following two rectangles in $`(u,\eta)`$.

```math
[0.01,0.49]\times[0,0.056634],\qquad
[0.49,0.5]\times[0,0.0565].
```

The endpoint $`\eta=0`$ is constant. For $`c=\eta/u\ge2`$ the analytic tail applies. On $`[a,b]\times[l,h]`$ it therefore suffices to use $`c_0=l/b`$ and $`d=\min(2,h/a)`$ for the parts with $`c\le2`$. The weak and metric rows use the coherence and product metric tests. The remaining rows have $`l\gt 0`$ and $`h/a\le2`$.

### A sharper coherence bound

Write $`w=\tfrac12\ln((1-u)/u)`$ and put

```math
L(u,\lambda)=\ln\cosh\sqrt{w^2+\lambda^2}-\ln\cosh w.
```

This increases in $`u\le1/2`$ and is concave as a function of $`\lambda^2`$, with value zero at zero. Both assertions follow by differentiating and using that $`\tanh z/z`$ decreases for $`z\gt 0`$. Fix a positive rational $`\lambda`$. For an upper enclosure $`L_*`$ of $`L(b,\lambda)`$ the [variational inequality](qubit-optimum.md#every-center) bounds the coherence modulus by $`Z=(\eta+L_*)/(2\lambda)`$. For the numerator of the cosh ratio use an upper bound on the nonnegative argument and for the denominator a lower bound.

In a Gibbs row use the strength $`\lambda\sqrt{\eta/l}`$ at each $`\eta\ge l`$. Concavity gives $`W/\eta\le(l+L_*)^2/(4l\lambda^2)`$ for a valid squared coherence bound. Thus the coherence test uses $`z=(g-1)l\lambda^2/(l+L_*)^2`$.

### An affine estimate for the trace test

For a fixed signed population test strength $`s`$, let $`k`$ be an upper enclosure for $`e^s-1`$, let $`u_0=(a+b)/2`$, and take an upper enclosure $`v`$ for $`\ln(1+k u_0)`$. The variational inequality and the tangent to the logarithm give

```math
s r_{\mathrm{pop}}\le \eta+v+(u-u_0)k/(1+k u_0).
```

Dividing by a negative proposal yields an affine lower bound $`p`$ for the population. A positive proposal yields an affine upper bound $`q`$. Put $`B=1-q`$. The letters $`p,B`$ here are scalar bounds in the roles of $`p_0,B_0`$ above.

For a fixed rational $`0\lt t\le1`$ use the same $`U,V,r'`$ as for the small-center trace test. Set $`D=Bt-p/t`$ and $`M=BV-pU`$. The quantities $`D,M,Z`$ are affine in $`(u,\eta)`$. At all four corners require $`0\lt p\lt B`$, $`D\gt 0`$, $`Z\gt 0`$, $`r'\ge0`$ and $`M\ge0`$. These conditions then hold on the whole cell. The trace test gives $`\alpha=r'/D`$ and $`\beta=2M/D`$. To conclude, we need

```math
(g-1)\eta D\ge4r' Z^2+2ZM.
```

For every unordered pair of corners $`i,j`$, including equal corners, check

```math
(g-1)(\eta_i D_j+\eta_jD_i)
\ge8r' Z_i Z_j+2(Z_iM_j+Z_jM_i).
```

Expressing any point as a convex combination of corners and expanding the products proves the bound. The tangent and boundary rows differ only in how $`t`$ was proposed. There are 221 weak, 420 Gibbs, 45 metric, 1,238 tangent and 576 boundary rows.

## The neighborhood of equality

This neighborhood uses a single slope in the trace test. The local proof covers $`w=\frac12\ln((1-u)/u)\in[0,1/20]`$ and $`\eta\in[0.04,0.075]`$. In particular it covers $`0.49\le u\le0.5`$ and $`0.0565\le\eta\le f(1/3)`$.

Put $`a(x)=\operatorname{arctanh}x`$, $`f(x)=((1+x)\ln(1+x)+(1-x)\ln(1-x))/2`$, $`T(x)=x/a(x)`$, $`S=1/3`$, $`R=2\ln2`$, $`h=\ln(4/3)/f(S)-1`$, and $`\alpha=2h a(S)-R`$. Write $`s=2\sqrt W`$ for the maximum transverse Bloch component in the relative entropy ball. By the [trace test](qubit-optimum.md#trace-test), it suffices to find $`\beta\ge0`$ such that, for every real $`x`$,

```math
r(x)=H(e^x,e^{-x})\le \alpha d(x)+\beta,\qquad
\alpha s^2+\beta s/2\le h\eta,
```

where $`d(x)=(1-q)e^x+p e^{-x}`$ and $`p,q`$ are the least and greatest allowed first populations. We use the same $`\alpha`$ throughout this neighborhood.

### The three radii

Write $`1-2p=n+m`$, $`1-2q=m-n`$, so $`d(x)=(1-n)\cosh x+m\sinh x`$. The longitudinal Bloch coordinate is measured toward the more likely output. Set $`\ell=\eta-\ln\cosh w`$. The relative entropy of a state of transverse length $`s`$ and longitudinal coordinate $`z`$ is $`f(\sqrt{s^2+z^2})-wz+\ln\cosh w`$. Consequently

```math
\begin{aligned}
f(n+m)-w(n+m)&=f(n-m)+w(n-m)=\ell,\\
\min_{z^2+s^2\le1}\{f(\sqrt{s^2+z^2})-wz\}&=\ell.
\end{aligned}
```

The latter equality uses continuity at the largest feasible $`s`$, which is interior since the pure-state divergence is at least $`\ln2-w\gt \eta`$. The endpoints $`n\pm m`$ are positive and below $`1/2`$ by $`\ell\gt 0`$ and $`f(1/2)-w/2\gt \ell`$. Subtraction gives $`0\le m\le w`$ because $`f'(x)=a(x)\ge x`$. Hence $`(f(n+m)+f(n-m))/2-f(n)`$ is between zero and $`m^2`$ by $`f''(x)=1/(1-x^2)`$. In particular $`\ell\le f(n)\le\ell+w^2`$. Convexity of $`y\mapsto f(\sqrt{s^2+y})`$ gives $`\ell\le f(s)\le\ell+w^2/2`$. Since $`\ln\cosh w\le w^2/2`$ and $`\ln\cosh w\ge w^2/2-w^4/12`$, both $`s,n`$ lie in $`[0.27,0.40]`$. For the upper endpoint one can use $`f(n)\le\ell+w^2/2`$ directly from $`f''\ge1`$ and $`wm-m^2/2\le w^2/2`$.

Now take $`w\gt 0`$, $`M=m/w`$, $`v=1/20`$. The case $`w=0`$ follows separately below. Averaging $`a`$ over $`[n-m,n+m]`$ gives $`nw/m`$. As $`0\le a''(x)\lt 1.5`$ on $`[0,0.45]`$, this yields

```math
\frac{T(n)}{1+v^2/(4a(n))}\le M\le T(n).
```

In particular $`0.94\lt M\le1`$. Put $`Q(y)=f(\sqrt{s^2+y})`$. Then $`Q'(0)=1/(2T(s))`$ and $`0\le Q''(y)\le1/[6(1-s^2-y)^2]\le1/4`$ on $`[0,v^2]`$. The derivative estimate follows by integrating the derivative of $`x/(1-x^2)-a(x)`$ from zero, with $`x=\sqrt{s^2+y}`$. Evaluate the minimum defining $`\ell`$ at $`z=w T(s)`$ for one direction and use the tangent to $`Q`$ at zero for the other. This gives

```math
T(s)/2-v^2/8\le (f(s)-\ell)/w^2\le T(s)/2.
```

Averaging $`f''`$ with the symmetric triangular Taylor weights gives a lower bound $`f''(n)`$ by convexity and an upper bound $`1/(1-0.45^2)`$. Therefore

```math
M-\frac{M^2}{2(1-0.45^2)}-\frac12
\le\frac{f(n)-f(s)}{w^2}
\le M-\frac{M^2}{2(1-n^2)}-\frac{T(s)}2+\frac{v^2}8.
```

The left side exceeds $`-0.13`$ since $`0.94\lt M\le1`$. The right side is negative, since $`M-M^2/[2(1-n^2)]\le(1-n^2)/2`$ and $`T(s)\ge T(0.4)\gt 0.944`$. Thus $`s-v^2/2\le n\le s`$, by $`a(0.27)\gt 0.27`$.

### A quadratic majorant for the support

Fix any of the 130 intervals $`[l,b]=[i/1000,(i+1)/1000]`$ for $`270\le i\lt 400`$ containing $`s`$. Write $`L=l-v^2/2`$. Define

```math
\begin{aligned}
M_-&=\frac{T(b)}{1+v^2/(4a(L))},\qquad M_+=T(L),\\
J&=M_--\frac{M_-^2}{2(1-L^2)}-\frac{T(b)}2+\frac{v^2}8,\qquad C=J/a(b).
\end{aligned}
```

Here $`T`$ decreases because $`a(x)/x`$ increases. Thus $`M_-\le M\le M_+`$. The rational certificate verifies $`M_-\gt 1-L^2`$ and $`J\lt 0`$. Thus the preceding concave quadratic decreases for $`M\ge M_-`$ with $`n\ge L`$, and $`n-s\le Cw^2`$ by the mean value theorem.

The function $`r(x)=2\cosh x\ln(2\cosh x)-2x\sinh x`$ is even and decreasing for $`x\gt 0`$. Indeed $`x\coth x-\ln(2\cosh x)`$ decreases to zero, with derivative $`(\tanh x-x)/\sinh^2x`$. Hence the maximum of $`r(x)-\alpha d(x)`$ is at $`x=-y`$, $`0\le y\le\operatorname{arctanh}(m/(1-n))`$, since $`d`$ has its minimum at the left end of this range in $`x`$. On this range $`y\le\sinh y`$, so

```math
y^2\le X^2=\frac{(M_+v)^2}{(1-b)^2-(M_+v)^2}\lt 0.01 .
```

Use $`r''(y)=r(y)-2/\cosh y\le R-2+y^2`$ (integrate the bound $`|(\operatorname{sech}y)'|\le y`$), $`\cosh y\ge1+y^2/2`$ and $`\sinh y\le y(1+0.17X^2)`$ by its power series. Integrating twice gives $`r(y)\le R+(R-2)y^2/2+y^4/12`$. Substitute $`y^4\le X^2y^2`$, $`n\le s+Cw^2`$ in the constant term and $`n\le b`$ in the quadratic term. Maximizing the resulting quadratic in $`y`$ gives

```math
\begin{aligned}
r(x)-\alpha d(x)&\le R-\alpha(1-s)+Ew^2,\\
E&=\alpha C+
\frac{[\alpha M_+(1+0.17X^2)]^2}
{2(2-R-X^2/6+\alpha(1-b))}.
\end{aligned}
```

Let $`\overline E`$ denote the certified rational upper bound on $`E`$. Set $`\beta=R-\alpha(1-s)+\overline E w^2`$. This is positive because $`\overline E\gt 0`$, $`s\ge0.27`$, $`\alpha\lt 1.5`$ and $`R\gt 1.38`$. For $`w=0`$ we have $`n=s`$ and $`m=0`$, so this same bound follows immediately by taking $`x=0`$ at the maximum.

### Verifying the budget

Write $`B(s)=h f(s)-s[R+\alpha(3s-1)]/2`$. Then $`B(S)=B'(S)=0`$ by definition and $`B''(s)=h/(1-s^2)-3\alpha\gt 0`$ throughout $`[0.27,0.40]`$. Write $`B_*`$ for its minimum on $`[l,b]`$, given at the closest point to $`S`$. The lower bound on $`\ln\cosh w`$ gives $`\eta\ge f(s)+w^2[(1-T(s))/2-v^2/12]`$. Hence

```math
h\eta-\alpha s^2-\beta s/2\ge
w^2\left[\frac{B_*}{v^2}+h\left(\frac{1-T(l)}2-\frac{v^2}{12}\right)-\frac{b\overline E}2\right].
```

The [local checker](../verification/qubit/local_log.py) verifies that the bracket exceeds $`1/2000`$ on every interval. It encloses $`a(x)`$ by logarithms of $`(1+x)/(1-x)`$ and $`f(x)`$ by its two logarithms. In the negative term $`\alpha C`$ it multiplies a lower bound for the positive $`\alpha`$ by an upper bound for the negative $`C`$. In the bound for $`B_*`$ it maximizes the product $`\alpha(3s-1)`$ over both endpoints of the enclosure for $`\alpha`$. The least certified lower bound rounded down to 15 decimals is $`0.000544157221927`$ on $`[0.330,0.331]`$. At $`w=0`$ the remaining error is exactly $`B(s)`$, so equality in this budget is possible only at $`s=1/3`$.

## Arithmetic and completeness

The [rectangle verifier](../verification/qubit/replay.py) reads only rational trial values. It confirms coverage by adding $`+1`$ at the lower left and upper right of each rectangle, and $`-1`$ at its two other corners. It subtracts the same corner contributions for the target regions and requires every resulting entry to vanish, separately for the two coordinate systems. A double prefix sum recovers multiplicity on half-open cells. Because the list is finite and each bound holds through its endpoints, the closed rectangles cover the closure. This checks gaps and overlap independently of how the proposals were found.

Both primary programs use exact fractions and outward integer enclosures with unit $`2^{-200}`$. To bound $`\ln x`$, reduce $`x=2^k y`$ with $`1\le y\lt 2`$ and use $`\ln y=2\operatorname{arctanh}((y-1)/(y+1))`$. Through degree 139 the omitted tail is at most $`2(1/3)^{141}/(1-1/9)\lt 2^{-200}`$. Use the same formula at $`y=2`$ for $`\ln 2`$, reversing endpoints when multiplying by negative $`k`$. To bound $`\exp(x)`$, halve $`|x|`$ until at most $`1/8`$ and use the series through degree 42. The remaining tail is at most $`2(1/8)^{43}/43!\lt 2^{-200}`$. Repeated squaring and reciprocation recover the desired interval. Integer square root gives the lower endpoint for radicals after scaling, and adding one unit gives an upper endpoint.

The [verification guide](../verification/README.md) also describes how to regenerate the rational proposals and cross-check them with separate enclosure and local series calculations. The analytic tails, rectangle checks and local estimates together complete the [proof of the qubit theorem](qubit-optimum.md#completing-the-proof).
