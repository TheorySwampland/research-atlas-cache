# 合并接触项后在回归测度上的首项

Lacia。沿用[低于一次的幂和 (1)–(2)](weight.md)、[接触稿](contact.md)、[比值稿 (3)](ratio.md)、02 [混合界 (1)–(2)][mixed]与[正质量全换轴 (3)][vector]的候选前提。这里 $m$ 是同一份回归平衡测度，允许总质量无限。设其中的指数为 $\theta<1$，固定 $\theta<\theta'<1$。写 $\|v\|_{p,m}=(\int\|v_X\|^pdm)^{1/p}$，$p<1$ 时只对幂用三角不等式。

## 结果

取 $q\ne0$，$h_q(M)=q^2/(M^2+q^2)$，$N_q=\nu(q) Z$。对每枚切线定义
$$
  \begin{gathered}
     Y_q=\mathscr R(q)N_q+\tfrac12 J_\ell h_q,\qquad
     e_X(q)=1+d_X(q),\qquad
     d_X(q)=\tfrac12 q^2 c_X(\Lambda^2 Z_q).
  \end{gathered}
$$
则
$$
 \boxed{\quad
     c_X(Y_q)=e_X(q),\qquad
     \sup_{q\ne0}\int |e_X(q)|^{\theta'}\,dm(X)<\infty .
 \quad}                                                            \tag{1}
$$
对 $0<u\le |q|$，有 $\eta>0$ 与共同常数使
$$
 \boxed{\begin{aligned}
   \|E_u(Y_q-e_X(q)U)\|_{\theta',m}
                   &\le C_m\sqrt u\,(u/|q|)^\eta,\\
   \left\|E_u\left(N_q-e_X(q)U+\tfrac12 J_\ell1\right)\right\|_{\theta',m}
                   &\le C_m\sqrt u\,(u/|q|)^\eta .
 \end{aligned}}                                                     \tag{2}
$$
两式也都给 $L^1_m$ 上盖，原来 $\|E_u J_t1\|_{1,m}$ 则在 $m(S)=\infty$ 时为无穷。由伸缩换元，$e_X(q)$ 的积分不依赖 $q$，下文未定这个积分的值。

## 两种上盖作用于不同位置

02 混合稿中以 $M\asymp 2^j$ 分段的上盖，在下列修改后仍成立。设
$$
               n_\theta(f)^\theta
              =\sum_{L\in2^{\mathbb Z}}
                         L^{\theta/2}\sup_{L\le M\le2L}|f(M)|^\theta .
$$
由 $\rho_{0,X}([L,2L])\le C L b(\sigma_{-\log L}X)$ 以及[幂和 (2)](weight.md)，
$\|J_\ell f\|_{\theta,m}\le C_m n_\theta(f)$。将 $f$ 取为 $\sin(lM)/(lM)$、$h_q$ 或 $\mathbf1_{(0,u]}$，依次得
$$
   \|\mathbf1_{\Lambda>l}Z\|_{\theta,m}\le C_m l^{-1/2},\qquad
   \|J_\ell h_q\|_{\theta,m}\le C_m\sqrt{|q|},\qquad
   \|E_u J_\ell1\|_{\theta,m}\le C_m\sqrt u.
$$
第一项用 02 [正长度接触 (1)][zero]。乘 $\min(2,q^2\Lambda^2/2)$ 后累加各长度段，故
$$
                       \|Y_q\|_{\theta,m}\le C_m\sqrt{|q|}.          \tag{3}
$$
这里只用了换轴的酉性，不把换轴与长度交换。

另一方面逐切线有 $\|Y_q\|\le C\sqrt{|q|}$ 和
$$
       \|\mathbf1_{\Lambda>l}Y_q\|
         \le C\sqrt{|q|}\exp(-c |q|l)\qquad (|q|l\ge1).             \tag{4}
$$
确实 02 全换轴 (3) 给
$$
    Y_q=\tfrac12 q^2\Lambda^2 Z_q+
                    h_q(v_q-2q v'_q)+\tfrac12 J_\ell h_q .
$$
末两项中，$J_t$ 前的质量窗在 $M=0$ 取一，$J_w$ 前为奇函数。可精确改写为
$$
   U h_q+J_t\left(\frac{q^4(q^2-3M^2)}{(M^2+q^2)^3}-h_q\right)
                    -J_w\frac{q^3 M(3q^2-M^2)}{(M^2+q^2)^3}.
$$
这里 $U h_q=(J_t+J_\ell/2)h_q$。首项按余弦，末项按正弦，长度原像在正半轴都是指数乘多项式。中间的偶窗在零为零，余弦原像的积分为零，转到三半阶原像时只需再取从 $l$ 到无穷的尾积分除以 $l$，仍在 $|q|l\ge1$ 指数衰减。具体按 08 [余弦与三半阶 (5)][hardy]，变换为 $(P-I)g$，其中 $g$ 是余弦原像，$Pg(l)=l^{-1}\int_0^l g$。用 02 正长度稿的支撑比较，只读长度 $l$ 外的原像。尾窗的变差和一次范数给质量侧按 $|q|$ 换单位后 $C e^{-c|q|l}\min(1,|q|/M)$ 的上盖，三半阶核可直接对正弦除以变量及余弦分别估。质量累计上盖给 (4)。第一项 $q^2\Lambda^2 Z_q/2$ 直接按指数尾估。**若单独估 $J_t$ 列，长端一般还留着 $Z$。**

## 求和

按 $l<\Lambda\le2l$ 记 $A_l$。由 (3)、(4) 在同一段插值，
$$
       \|A_l Y_q\|_{\theta',m}
                \le C_{m,\theta'}\sqrt{|q|}\exp(-c_{\theta'}|q|l).
$$
这里 $\theta'<1$ 无碍，把 $\theta'$ 次幂拆成 $\theta$ 与 $\theta'-\theta$，后一份用一致上盖。$\Lambda=0$ 无成分，因共同概率在这里必为零点原子，按 02 [全扇区排除][atom]。亦可把最小段取 $L_{1/|q|}$ 后直接应用 (3)。首项泛函在每段付 $C\sqrt l$，误差付 $C (ul)^{1/2+\eta}$。如[接触稿](contact.md)在 $ul>1$ 也适用。取 $\theta'$ 次幂求和，得 (1) 的上盖和 (2) 首行，$L^1_m$ 以同法处理。系数由 (4) 所用表示在小质量带上的显式有理项等于 $U+O(\sqrt u\,u/|q|)$ 及唯一性给出。

对第二行先撤 $\mathscr R(q)$，余量范数不改。$J_\ell$ 为标量，换轴不改。$U$ 的剪切行只损 $C\sqrt u\,u/|q|$ 乘 $|e_X(q)|$，用 (1)；$J_\ell(h_q-1)$ 用上文 (3) 前的质量窗界。至此只对已经组合的量作了积分。

[mixed]: ../../20261211-ising-c4-02-entropy/balance/mixed.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[vector]: ../../20261211-ising-c4-02-entropy/balance/vector.md
[hardy]: ../../20261211-ising-c4-08-even-spectrum/tail.md
[atom]: ../../20261211-ising-c4-02-entropy/infinite/atom.md
