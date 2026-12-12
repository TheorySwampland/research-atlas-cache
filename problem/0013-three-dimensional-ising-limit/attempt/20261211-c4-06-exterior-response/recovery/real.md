# 只用实输入频率的纯对数纪录

Lacia，ising-06，2026-12-12 UTC。续[复平面与椭圆 (1)](ellipse.md)。仍用其所列 07 全阶极点、t16x 真实顶点、t16w 一次导数等候选输入。这里不在复频率上选纪录，所得实频率同时满足原点与移动点的统一复邻域上盖。与 07 [近对数 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/bending/almost.md)相比，不把紧支延拓的 Fourier 权取成真正的指数。

## 陈述

沿用 $P_L=\mathbf1_{\{M\le LL_0\}}$，$U_q=(1+m^2/q^2)^{-1}$，$m_X(L)=L^{-1/2}\sqrt{K_X(1/L)}$。对 $A_q=\mu(\cos qx)$ 或 $\mu(\sin qx)$ 分别计算，$V_{X,q}(f)=A_qJ[U_q f(U_q)]$。$D_{X,q}(f)$ 为在 $P_1$ 上扣去 $J1$ 方向后得到的整份内部波，具体见前页。令 $e_s(u)=e^{isu}$，$\delta=\beta-1/2$，$\eta$ 为[前页 (1)](ellipse.md#复频率)共同的严格内指数。取固定的 $0<\epsilon\le1$，置
$$
   \ell_q=\log(e q),\qquad
   \Phi_q(s)=\frac{\epsilon^2s^2}{\ell_q+|s|},\qquad
   h(z)=\max(0,-\Im z).
$$
以实频率选取
$$
 \begin{split}
    R(q)&=\sup_{X,\ s\in\mathbb R}
           e^{-\Phi_q(s)}\|P_1D_{X,q}(e_s)\|,\\
    B(q)&=q^{-\eta}\max\left\{1,\sup_{1\le p\le q}p^\eta R(p)\right\}.
 \end{split}
$$
有绝对常数 $C_0$，使所有 $q,L\ge1$、所有实 $s$、复 $z$ 都满足
$$
 \boxed{\qquad
   \|P_LD_{X,q}(e_{s+z})\|
    \le C_\eta L^{\eta+\epsilon^2}m_X(L) B(q)
              \exp\big(\Phi_q(s)+h(z)+C_0\epsilon |z|\big).
        \qquad}                                                       \tag{1}
$$
这里 $C_0$ 不随 $\epsilon$ 增大。若只在 $P_1$ 读，式中 $C_\eta$ 可取一。

当 $q^\eta B(q)$ 无界，以下两个结论同时成立。

* 对每个固定复紧集 $K$ 和每个固定导数阶 $j$，
  $$
      \sup_{X,\ z\in K}\|\partial_z^jP_1D_{X,q}(e_z)\|
                                              =o(B(q)).             \tag{2}
  $$
* 必有任意大的 $q_i$、实际切线 $X_i$ 与**实数** $s_i$，使
  $$
   \begin{gathered}
       r_i=\|P_1D_{X_i,q_i}(e_{s_i})\|
             \ge (1-o(1))e^{\Phi_{q_i}(s_i)}B(q_i),\\
       \boxed{\quad
          |s_i|\to\infty,\qquad
          |s_i|\le C\epsilon^{-2}\log(e q_i).
       \quad}                                                       \tag{3}
   \end{gathered}
  $$
  所有满足首行且 $q_i\to\infty$ 的列均有 (3)。在 $s_i$ 处平移的内部波除以 $r_i$ 后，(1) 给每个固定复盘的共同上盖。特别 $L$ 的额外幂损失只有 $\epsilon^2$。

## 复延拓的代价

先证明 $L=1$。写 $F(z)=P_1D_{X,q}(e_z)$。$\|F(z)\|\le C q^\delta e^{h(z)}$，故上半平面上 $F(z)$ 有界，下半平面上 $e^{-iz} F(z)$ 有界。在实轴有
$$
         \log\frac{\|F(v)\|}{B(q)}
                        \le \min\{\Phi_q(v),C_1\ell_q\},
$$
这里用 $B(q)\ge q^{-\eta}$，$C_1$ 可共同选定。取任意范数一的固定线性泛函，利用半平面有界全纯函数对数模的 Poisson 上盖，然后在所求点取上确界，得到对 $y\ne0$
$$
   \log\frac{\|F(x+iy)\|}{B(q)}-h(x+iy)
         \le \int_{\mathbb R}
                 \frac{|y|\,\min\{\Phi_q(x+t),C_1\ell_q\}}
                      {\pi(t^2+y^2)}\,dt .
$$
此处只对原来的增长函数取 Poisson 积分，因而每个固定 $q$ 都有界。也可直接在大半圆内取对数模的次调和上盖，令半径趋于无穷，弧上统一上盖的调和测度趋零。

$\Phi_q$ 二次连续可微，$|\Phi_q'|\le\epsilon^2$，$0\le\Phi_q''\le 2\epsilon^2/\ell_q$。在 $|t|\le\ell_q/\epsilon$ 以 $\Phi_q(x)+t\Phi_q'(x)+\epsilon^2 t^2/\ell_q$ 为上盖，线性项按对称积分消去，二次项花 $C\epsilon |y|$。外段直接用 $C_1\ell_q$，仍为 $C\epsilon |y|$。因此
$$
          \|F(x+iy)\|\le B(q)
                     e^{\Phi_q(x)+h(x+iy)+C_2\epsilon |y|}.
                                                                    \tag{4}
$$
取 $x=s+\Re z$，横移代价至多 $\epsilon^2|\Re z|$，即得 (1) 在 $P_1$ 上的版本。若直接用不随 $q$ 改变的 $c|s|$，原点的局部 Poisson 上盖会有对数损失。

## 输出质量带

对 $1\le L\le q$，
$$
        B(q/L)\le L^\eta B(q),\qquad
        0\le \Phi_{q/L}(s)-\Phi_q(s)\le\epsilon^2\log L.
$$
第二式由分母的精确差得到。以 $1/L$ 为物理单位作[07 的换元 (5)](../../20261211-ising-c4-07-radial-comparison/pole/record.md#取余项的纪录)，用 $\alpha_L$ 表 $P_L$ 上的最佳复系数。则
$$
   \|P_L(V_{X,q}(e_{s+z})-\alpha_L J1)\|
       \le m_X(L)L^{\eta+\epsilon^2}B(q)
                        e^{\Phi_q(s)+h(z)+C_0\epsilon |z|}.
$$
比较 $L$ 和 $tL$，$1\le t\le2$、$tL\le q$，在共同带 $P_L$ 中用 $\|P_LJ1\|\ge c m_X(L)$。由 $m_X(tL)\asymp m_X(L)$，系数差至多为上式右侧除以 $m_X(L)$ 再乘共同常数。沿倍长段相加时只付 $C_\eta$，因 $\eta>0$。将 $\alpha_L$ 换回 $\alpha_1$ 即证 (1) 在 $L\le q$ 的结论。$L\ge q$ 时，$\alpha_q$ 由 $\|V_{X,q}(e_{s+z})\|\le C m_X(q)e^{h(z)}$ 及 $\|P_q J1\|\gtrsim m_X(q)$ 控制，$m_X(q)\lesssim m_X(L)$。$q^\eta B(q)\ge1$，故同一系数差上盖足以控制全部大带。

## 固定与移动频率

$q^\eta B(q)$ 单调不减。若无界，则由 [固定阶 (1)](ellipse.md) 对每个固定 $j$ 有
$$
           \sup_X\|\partial_z^j F(0)\|/B(q)
                                    \le C_j q^{-\eta}/B(q)\to0 .
$$
在任一固定大圆上用 (4) 控制 Taylor 尾，先取有限项再去截断，即得 (2)。可在逐渐增大的过去窗内取上确界的相对近极值，此时所选的 $q_i$ 也必须趋于无穷，且 $q_i^\eta B(q_i)\to\infty$。由 (2) 得到 (3) 的下端，实轴粗界给 $\Phi_{q_i}(s_i)\le C_3\ell_{q_i}$。当 $|s_i|\ge\ell_{q_i}$ 时 $\Phi_{q_i}(s_i)\ge \epsilon^2|s_i|/2$，即得上端。

有一份不依赖跨切线同构的附加信息。以 $u_i=F_i(s_i)/r_i$，$F_i$ 表所选切线和参数的 $F$。则
$$
        g_i(z)=\frac{\langle u_i,F_i(s_i+z)\rangle}{r_i}
$$
在子列上局部一致趋于某个整函数 $g$，$g(0)=1$。若同时令 $\lambda=\lim_i \Phi'_{q_i}(s_i)$，则 $|\lambda|\le\epsilon^2$，且
$$
 \boxed{\qquad
       |e^{-\lambda z}g(z)|\le e^{h(z)+C_2\epsilon|\Im z|}.
       \qquad}                                                       \tag{5}
$$
这是 (4) 和 $\Phi''_{q_i}=O(\ell_{q_i}^{-1})$ 的直接后果。特别 $e^{-\lambda z}g(z)$ 在实轴有界且 Fourier 支撑按 $e^{izu}$ 的约定限于 $[-C_2\epsilon,1+C_2\epsilon]$。可对支在两外开半轴的光滑紧测试把 $z$ 的路径向相应上下半平面移，按 (5) 的严格指数差及分部积分即得。此处并无正定性断言。

## 正虚度

取任意非空正紧段 $I$。令 $\epsilon$ 足够小，使
$$
       C_0\epsilon |d-1|\le\tfrac12\min(1,d)
                                   \qquad(d\in I).
$$
记 $f_d(u)=d/(1+(d-1)u)$，由
$$
       f_d(u)=d\int_0^\infty e^{-t} e_{i(d-1)t}(u)\,dt
$$
及 (1) 在 $s=0$ 的版本，任一固定 $k\ge0$ 满足
$$
  \sup_{d\in I,\ X}\|P_1 D_{X,q}(\partial_d^k f_d)\|
            \le C_{I,k} B(q).
$$
对参数导数可在 $d$ 的共同小复邻域先用同一指数余量，再以 Cauchy 估计。若 $q^\eta B(q)$ 无界，右侧还可换成 $o(B(q))$，因固定有界 $t$ 先用 (2)，其余积分由共同指数尾支付。若 $q^\eta B(q)$ 有界，已得 $O(q^{-\eta})$。

因此在任何固定的正虚度紧段，若所需共同幂失败，须有 (3) 的实频率及 (5) 的非零归一轮廓。这里仍须排除此种逃逸。$r_i$ 是实际余项的范数，(2) 不是绝对小量。

**版本。** 本目录椭圆稿 Git blob 为 `c5454cb3a28e`，07 全阶与近对数分别为 `032579adb6d7`、`c375dda6f2a4`。
