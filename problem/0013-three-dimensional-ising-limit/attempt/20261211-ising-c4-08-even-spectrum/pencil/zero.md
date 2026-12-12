# 三个正交方向给零自旋的下界

本端 Lacia，条件推导。采用伸缩不变概率与有限剪切系数，$d\ne0,\ Cd=0$ 于角能量型域的反对偶。沿用 [02 的零自旋稿 (3)](../../20261211-ising-c4-02-entropy/pencil/scalar.md#乘子循环正交)的假设和证明，特别是
$$
   E=H R N-e,\quad H=1+m^2,\quad
   R=e^{-2iS\arctan m}\mathfrak r,\quad N=N_1,\quad
   \langle e,E(m)\rangle=0,\qquad
   \int\langle N_p(m),E(m)\rangle dm=0 .
$$
$E$ 的整体二次范数可以无穷，但 $H^{-1/2}E$ 是向量。无需 $Cv_1\in L^2$ 或任何自旋矩条件。文中 $e$ 为单位向量，$B=\pi/2$。写 $a_j=\|\Pi_j e\|^2$。有
$$
             \boxed{\quad \tfrac13<a_0\le1-1/D<1 .\quad}           \tag{1}
$$
这里 $D$ 是在 $\|d\|=1$ 下 $J_t^*J_t$ 的系数。右侧因 $J_d^*J_t=I$ 且 $J_t$ 只在自旋 $\pm2$。证明下界时使用 $p=1$ 的正交，02 的加权估计使用 $p=-1$。

令 $\theta=2\arctan m$，概率 $d\theta/\pi=dm/(BH)$ 在 $(0,\pi)$ 上均匀。置
$$
      f(\theta)=\langle e,R(m)e\rangle=\sum_j a_j\cos(j\theta),
      \quad F(\theta)=H(m)n(m)-1,\qquad
      n(m)=\int\frac{|y|}{2m}\log\frac{m+|y|}{|m-|y||}\,d\rho(y)
$$
如[一槽配对](../rotation/radius.md)。在 $L^2(d\theta/\pi)$ 中有
$$
    \int f\,d\theta/\pi=a_0,\qquad
    \int F\,d\theta/\pi=0 .
$$
第二式用 $\int n\,dm=B$。在对应的向量值空间取三枚向量
$$
                  e,\qquad b=H N-e,\qquad c=E .
$$
三者标准正交。确实 $\langle e,b\rangle$ 的逐点值即 $F$，$\langle e,c\rangle$ 逐点为零，而 $\langle b,c\rangle$ 的积分由前述正交在 $p=1$ 给出。又 $H N$ 与 $H R N$ 的平方范数均为二，由 [07 能量内积 (1)](../../20261211-ising-c4-07-radial-comparison/wave/gram.md)。$R$ 自伴酉且 $R(e+b)=e+c$，故 $Re$ 的三个投影系数依次为 $a_0,1-a_0,1-a_0$。将余向量逐点再投到 $e$，得到
$$
  \boxed{\quad (1-a_0)(3a_0-1)
    \ \ge\ \int_0^\pi |f(\theta)-a_0-(1-a_0)F(\theta)|^2
                       \frac{d\theta}\pi\ >0 .\quad}                \tag{2}
$$
为证严格性，$f(\theta)\to1$ 于 $\theta\downarrow0$，因为各 $a_j$ 可和。另一方面，
$$
   \lim_{\epsilon\downarrow0}\epsilon^{-1}\int_0^\epsilon n(m)\,dm
                                    =\rho\{|y|>0\}\le1 .
$$
对 $y\ne0$ 换元 $t=m/|y|$，单点平均是 $(2t)^{-1}\log((1+t)/|1-t|)$ 在 $(0,\epsilon/|y|)$ 上的平均。该函数近零趋一，在一附近仅对数奇性，在无穷端为 $O(t^{-2})$，故平均一致有界。零点按零读，用支配收敛即可。因此 $F$ 在零端的区间平均极限至多零，而 $(f-a_0)/(1-a_0)$ 趋一。两者不能几乎处处相等，得 (2)。

这个下界进一步限制[可容许的自旋角](../crest/phase.md)，仍允许零自旋与高自旋共存。
