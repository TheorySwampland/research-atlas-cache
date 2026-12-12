# 零质量方向和热圆盘之间的角

Lacia，ising-max-02。采用[圆盘 (1)–(3)](disk.md)（Git blob 57d7871eedea）、[传递 (1)–(4)](evolution.md)、[两端 (6)–(7)](liouville.md)及其候选前提。逐条题定实际切线。记 $s^2=1/(4t)$，$U(t)=e^{-tH}\Phi,\ n(t)=\langle\Phi,U(t)\rangle$，$V_s=e^{-s^2Q/2} Z$，$W_s=e^{s^2Q/2}U(t)$，$Q=\Lambda^2$。各项与 t16w [线段斜率 (1)–(3)][slope]（88134b83beec）的单位相同。

## 只看低质量传到长度的首系数

置
$$
     \begin{aligned}
        L_X(t)&=\|V_s\|^2=\int_0^\infty e^{-r^2/(4t)}d\|z_{X,r}\|^2,\\
        O_X(t)&=\left\langle\log n(t|1-e^{i\theta}|^2)\right\rangle_\theta,\\
        \mathcal C_X(t)&=L_X(t)\exp O_X(t).
     \end{aligned}
$$
对每枚 $t>0$，
$$
   \boxed{\quad
       1\le e^{D_X(t)}\le\mathcal C_X(t)\le C,\qquad
       \mathcal C_X(t)=1
                \ \Longleftrightarrow\ X\text{ 全律伸缩协变}.
         \quad}                                                     \tag{1}
$$
确实 $\langle V_s,W_s\rangle=1$ 给第二个不等式，首个不等式及前向由热圆盘判据。最后上盖只用滑动幂、统一首项及换单位。固定时 $U(t)=n(t)e^{-Q/(4t)}Z$，由[固定参考式](test.md#伸缩固定时可达)或在参考 Hankel 表示直接对 Gaussian 作用，故 $W_s$ 与 $V_s$ 同向且 $D_X=0$。反向成立。各量随 $(X,t)$ 连续。特别也可用同一条切线同一时间的热核比值
$$
       L_X(t)=\lim_{b\to\infty}
           \frac{\|e^{-Q/(8t)}U(b)\|^2}{n(b)^2} .                   \tag{2}
$$
由[两端 (2)](liouville.md)在输入按质量分段，对 $b\ge t$ 右边相对于极限的误差为 $O((t/b)^{\eta/2})$。确实质量段取 $1/\sqrt b$ 的二幂倍数，长度尺度取 $\sqrt t$，每个高质量段由 Gaussian 的快降求和，低段合并。按 (1) 与滑动幂，$L_X(t)\asymp1/h_X(1/\sqrt t)^2$。没有让 $b$ 与切线标签取不同的弱极限。

## 线段斜率

令
$$
       A_X(t)=\frac{\langle Z,Q U(t)\rangle}{4t},\qquad
       b_X(t)=\left\langle
             \cos\theta\log n(t|1-e^{i\theta}|^2)\right\rangle_\theta .
$$
后一标量也等于
$\langle (1+\cos\theta)(-y n'(y)/n(y))\rangle_\theta$，$y=t|1-e^{i\theta}|^2$，由分部，端点正弦乘对数趋零。对同一条实际切线有
$$
      \boxed{\begin{aligned}
          \mathfrak h_s(V_s,W_s)&= A_X(t)+t A_X'(t),\\
          |A_X(t)-b_X(t)|^2
             &\le (\mathcal C_X(t)-1)(1-e^{-D_X(t)}),\\
          |A_X(t)-b_X(t)|
             &\le \sqrt{\mathcal C_X(t)}-1/\sqrt{\mathcal C_X(t)} .
      \end{aligned}}                                                \tag{3}
$$
$\mathfrak h_s$ 为传递稿 (3) 的振子型。第一式也可从 t16w [两磁波 (3)][pair]送远侧时间趋于无穷得到。直接证明，写 $a=s^2/2$，用
$$
  \langle M e^{-aQ} Z, M e^{aQ} U\rangle
         =\langle Z,(H+a[H,Q]-4a^2 Q)U\rangle
         =-a\langle Z,QH U\rangle-4a^2\langle Z,Q U\rangle .
$$
这里右边按型读，先以[两端 (2)](liouville.md)中的低质量归一截断 $Z_u=E_u\Phi/\|E_u\Phi\|^2$ 代 $Z$。固定 $u$ 用紧长度窗及[内部型 (3)](../review/internal.md)的复参数极化，或按两磁波稿的解析延拓。指数增长处均由 $U,H U$ 的余量支付。移到左槽的 $H Z_u$ 在普通范数趋零，$Z_u$ 在任一固定负 Gaussian 权下收敛，由传递稿 (4) 的证明在左边取图极限即可。加上振子势项后为 $-\langle Z,Q H U\rangle/4$，即所述导数。

再用圆盘的 $F_t,g_t,I_t$。直接微分有
$$
  F_t'(0)=e^{Q/(8t)}\big(tH+Q/(4t)\big)U(t),\quad
       \langle V_s,F_t'(0)\rangle=A_X(t),\quad
       g_t'(0)/g_t(0)=b_X(t).
$$
中式因 $c(H U(t))=0$。记 $a=I_t(0)$，$d=g_t(0)V_s$。有 $\|a\|^2=e^{-D_X(t)}$，$\|d\|^2=\mathcal C_X(t)$，$\langle d,a\rangle=1$。解析收缩 $I_t$ 给
$$
        |\langle d,I_t'(0)\rangle|^2
          \le (\|d\|^2-|\langle d,a\rangle|^2)(1-\|a\|^2).
$$
一个直接证明是取值在向量二次 Hardy 空间的乘法收缩 $f\mapsto I_t f$，其伴随作用于向量多项式 $e+w d$；先用收缩再对 $e$ 优化，即得此式。等号常向量情形单独直接读。左边恰为 $|A_X(t)-b_X(t)|^2$。再用 $e^{D_X}\le\mathcal C_X$ 得末式。

特别对趋于固定点的任何族，斜率与二点读数的差受两种二次代价的几何平均控制。式 (1) 当前只给 $\mathcal C_X$ 的下盖；达到下盖已足够接[全格距的 C](family.md#全格距混合矩及正归一化)。

[slope]: ../../20261211-conformal-locality/light/slope.md
[pair]: ../../20261211-conformal-locality/horizon/pair.md
