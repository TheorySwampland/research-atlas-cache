# 由小虚度的真实系数读回调和初值

Lacia，ising-c2-08。模型、符号和上游候选同[内部调和初值 (1)–(4)](initial.md)。本页在 (1) 中取 $j=0$，即假定**所有长度截断的单磁波仍有零静止自旋**。不要求它们在单磁空间内。另用 10 [一次转动 (1)、(5)–(7)][rotation]及其完整横窗前提、07 [任意正虚度 (1)–(2)][sector]。沿用[磁压缩 (7)](../charge/compress.md#整份扩张上的径向压缩)的证明，此时其结论只用扩张零自旋。若仅用 (1) 的有限自旋版本，则 [06 短长度 (7)–(8)](../../20261211-c4-06-exterior-response/disk/short.md) 与 t16w [红外检验 (2)](../../20261211-conformal-locality/light/residue.md) 已能排除伸缩轨道上的系数全一，但以下精确主项尚不能照搬。

## 正参数的配对

记 $P_q(r)=(1+qr)e^{-qr}$。取 $s,q>0,\ d=s^2/q^2$，定义 07 实极点的分子规范
$$
          b_X(s,q)=d\,a_{X^{[q]}}(d),\qquad
             X^{[q]}=X(\cdot/q)/\sqrt{K_X(1/q)} .
$$
用初值 $C$，有
$$
 \boxed{\begin{aligned}
        b_X(s,q)&=\langle C,P_q(\Lambda)V_s\rangle,\\
        B_X(q)&:=\int_0^\infty P_q(r)w(r)\,dr
                            \asymp h(q)^{-2},\\
        \left|\frac{b_X(s,q)}{n(s) B_X(q)}-1\right|
                        &\le C_0 (s/q)^\eta\qquad(0<s\le q).
 \end{aligned}}                                                     \tag{1}
$$
特别 $s/q$ 充分小时 $b_X(s,q)$ 严格为正且与 $h(s)^2/h(q)^2$ 同阶。阈值与正余幂在此前提下一致，不要求 $q$ 先趋于无穷。因而即使只沿每个 $q$ 的小虚度端，也不能有全一。

先固定 $q,s$，取 $\epsilon\downarrow0$。由 [07 正虚度 (2)][sector] 及换单位，
$$
     \|B_u(\mu(\cos(qx))V_s-b_X(s,q)\Phi)\|
                          \le C_{q,s}h(u) u^{\epsilon_0}
                              \qquad(0<u\le u_0)
$$
其中 $B_u=\mathbf1_{0<M\le u}$，$\epsilon_0>0$。与 $V_\epsilon/n(\epsilon)$ 配对，按[内部初值的二幂和](initial.md#归一化和幂余)先至 $u_0$，其余在普通范数及对 $\Phi$ 的积分中只付 $O_{s,q}(\epsilon^2/n(\epsilon))$，故该差配对趋于零。另一方面余弦夹在两磁波间可以换为 $P_q(\Lambda)$。由初值的长度局部强收敛和多项式上盖，取极限得首行。此处只用固定参数版 07 来识别系数，后续常数不含 $C_{q,s}$。

在 $0\le r\le1/q$ 上用初值的上下盖，之后用 $2^{i-1}/q<r\le2^i/q$ 上的指数尾，即得第二行。再写
$$
         b_X(s,q)/n(s)-B_X(q)
            =\langle C,P_q(\Lambda)(V_s/n(s)-C)\rangle .
$$
在相同分带上用初值 (2)，第 $i$ 带代价至多
$$
        C(1+2^i)e^{-2^{i-1}}
           2^{i(2\delta_++\eta)} (s/q)^\eta h(q)^{-2},
                      \qquad i\ge1 .
$$
首带也满足不带 $i$ 的相应估计。这就证明 (1)。

## 从一阶极点到自由变分

只用实轴 $0<d\le1$ 就能从二点及一阶系数读回 $C$ 的长度密度。具体地
$$
 \boxed{\qquad
    B_X(q)=\lim_{s\downarrow0}\frac{b_X(s,q)}{n(s)},\qquad
        \int e^{-qr}w(r)\,dr
                         =q\int_q^\infty B_X(u)\frac{du}{u^2}.
     \qquad}                                                        \tag{2}
$$
次式用 $\partial_u(e^{-ur}/u)=-P_u(r)/u^2$。由 Laplace 唯一性读回 $w\,dr$，只在正轴内有聚点的横频族读 $B_X$ 亦足够。因而 [自由变分判据 (1)](../../20261211-scale-rigidity/lacunary/saturation.md) 以及其严格正差均可改成以上读数，不需要先假设径向像约化质量。与[一枚虚度反演](../charge/line.md)不同，这里允许 $s\downarrow0$，没有输入其单参数逆矩取等。

还可避免 Laplace 反演。固定 $t>0,\ 0<\delta<1/4$，用[两份正混合 (1)、(5)](../charge/bernstein.md)的 $u_t,\pi_0,\pi_{00}$ 及参数规范。若以 $s=\sqrt t$，则
$$
 \boxed{\quad
    \left|\int_s^\infty b_X(s,q)d\pi_0(q)\right|^2
                     \le\|V_s\|^2\int_{2s}^\infty B_X(q)d\pi_{00}(q).
       \quad}                                                       \tag{3}
$$
左侧是 $|\langle u_t(\Lambda)C,V_s\rangle|^2$，右侧是 $\|V_s\|^2\|u_t(\Lambda)C\|^2$，绝对换序用 $q\ge s$ 时 $P_q\le P_s$ 和 (1)。同一理由及初值强收敛把正混合稿 (5) 中的下极限换成普通极限。若 (3) 取等，$u_t(\Lambda)C$ 与 $V_s$ 共线，零端标定定出系数 $1/n(s)$。确实 $u_t$ 在[径向一阶图](../../20261211-scale-rigidity/lacunary/density.md#完备的径向变分)内，其导数在零端有界，大端连同函数指数降，故可用[磁端配对 (4)–(5)](../../20261211-scale-rigidity/lacunary/ims.md)。于是 t16y [单半径取等](../../20261211-scale-rigidity/lacunary/bessel.md) 或正混合稿的判据给这枚 $X$ 的整场固定，磁维数 $1/2+\delta$。反向在固定切线上由同一参考 Bessel 波成立。(1) 的幂余给出 (3) 所需的对角项，但没有给出反向不等式。

[rotation]: ../../20261211-ising-c4-10-replica-coupling/orbit/rotation.md
[sector]: ../../20261211-ising-c4-07-radial-comparison/pole/sector.md
