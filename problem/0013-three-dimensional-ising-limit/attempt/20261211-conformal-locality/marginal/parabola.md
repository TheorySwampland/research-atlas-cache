# 横质心小窗与真长度四次权

Lacia。三维最近邻、单位耦合、临界零场无限体积自由态，$X$ 任一实际磁切线。采用[三次取样 (5)–(7)](central.md)的乘子计算、02 [环带 (1)][ring]、[任意横窗 (1)][profile]的主证、[内部速度 (1)][internal]、[转动链式 (3)](rotation.md)、[单磁源 (2)][variance]和[逐预解的横尾 (3)](../escape/far/analytic.md)的候选前提。这里只取含磁列的奇扇区。对转动图的调用以 02 任意横窗的主证为准，避开转动稿勘误中的单频步骤。

## 结论

记 $G(f)=p(f)=\mu(f)$，$p$ 是居中位置概率，$P_t=p([-t,t])$，
$$
      Q=p(x^2)=\Lambda^2,\qquad
      u=J_X[(m^2+z)^{-j}],\quad
      j\ge1,\quad z\in K\Subset(0,\infty).
$$
令 $E F=\langle u,F u\rangle$，不除以范数。对每个 $0<\gamma<1/2$ 有
$$
        \boxed{\qquad E[P_t Q^2]\le C_{\gamma,j,K} t^\gamma ,
                              \qquad 0<t\le1 .\qquad}              \tag{1}
$$
特别在 $\Lambda$ 的任何正紧段，指数可严格大于 $2\delta_+=2\beta-1$。旧的[三次取样 (1)](central.md)对 $p(\min(1,x^2))^2$ 可取更高幂，但这个权在正长度上仍可能任意小。以下付出转动图中随横宽增长的费用，保留完整的 $Q^2$。

## 有限段抛物线

取 $\chi\ge0$ 实偶 Schwartz 函数，$\chi(0)=1,\ \chi\le1$，Fourier 支撑在环带稿允许的零邻域。可用偶非负小窗 Fourier 变换的归一平方。令
$$
          g_R(x)=x^2\chi(x/R),\qquad G_R=G(g_R),\qquad R\ge1 .
$$
则 $0\le G_R\le Q$，$|g_R'|\le C|x|$。由余弦支撑，$E Q^k$ 对各固定正整数一致有界。由远横尾 (3)，
$$
      E\,p(|x|\ge W)\lesssim_\epsilon W^{-3+\epsilon}
                   \qquad(W\ge1).
$$
按 $|x|\le R$ 使用 $1-\chi(x/R)\le C x^2/R^2$，其外直接用二次矩，逐环求和得 $E(Q-G_R)\lesssim_\epsilon R^{-1+\epsilon}$。再分 $Q\le R^{\epsilon}$ 及其补集，用高次长度矩，在改小中间的 $\epsilon$ 后即有
$$
              E(Q^2-G_R^2)\lesssim_\epsilon R^{-1+\epsilon}.
                                                                    \tag{2}
$$
另一方面，写 $D=(1+M^2)^{1/2}$，$\mathcal J=MS$。对 $1/3<r<1$，02 环带 (1) 用固定函数 $x^2\chi(x)$，给
$$
          \|D^{-r}\mathcal J G_R u\|
                         \lesssim_{\epsilon,r} R^{1-r/2+\epsilon}.
                                                                    \tag{3}
$$

## 双重对易子

取[三次取样 (5)](central.md)的 $f_t$，仍记该处大常数为 $H_0>4$。取 $F_t=G(f_t)$，$Y_t=F_t G_R$。记 $T(t)=E(P_t Q^2)$。该稿 (6) 给
$$
     2\Re\langle Y_t u,\mathcal J G_R u\rangle
        = E\left[G_R\mathcal B(f_t,g_R)+F_t\mathcal B(g_R,g_R)\right],
   \qquad
     \mathcal B(f,g)=p(xf'g'-(fg)')+p(f')p(g)+p(g')p(f).
                                                                    \tag{4}
$$
固定 $t,R$ 在共同图内使用。$g_R$ 的紧支逼近直接用 02 任意横窗的连续性，$F_t$ 的导数和所有乘子只需在相应的质量图上取极限。

第一项中
$$
        \mathcal B(f_t,g_R)=p(f_t')G_R+O_{H_0}(t^2+t\sqrt Q)
$$
由 $|x|\le C H_0t$ 上的 $g_R,g_R'$ 界以及 $|p(g_R')|\lesssim\sqrt Q$。第二项中
$$
   E|\mathcal B(g_R,g_R)|
    \lesssim E\,p\!\left(|x|^3(1+|x|/R)^{-4}\right)
                + E Q^{3/2}\lesssim_\epsilon R^\epsilon
$$
由同一三次横尾。故 (2)、(4) 和 $f_t'$ 的下盖给
$$
  T(t)\le\frac C{H_0}T(CH_0t)
       +C_{\epsilon,H_0}\left(tR^\epsilon+R^{-1+\epsilon}\right)
       +2|\langle Y_t u,\mathcal J G_R u\rangle| .
                                                                    \tag{5}
$$
$C$ 不依赖 $H_0$。

在另一槽直接有
$$
       \|Y_t u\|\le Ct\sqrt{T(CH_0t)},\qquad
       \|D Y_t u\|^2\le C\big(T(CH_0t)+t^2\big).
                                                                    \tag{6}
$$
第一项由 $|F_t|\le CtP_{CH_0t}$。第二项中质量梯度平方由 $C(G_R^2P_{CH_0t}+t^2Q)$ 控制。$j=1$ 时 $Y_t^2$ 在 $p=\delta_0$ 取零，故磁源项消去。$j\ge2$ 时 $(M^2+z)u$ 普通有界，用 $\|Y_t^2u\|\le Ct^2\|Q^2u\|$ 即够。各处常数均无需随 $R$ 增长。

## 平衡

由 (3)、(6) 与插值，
$$
 \begin{aligned}
 2|\langle Y_t u,\mathcal J G_R u\rangle|
   &\le C_{\epsilon,r} t^{1-r}R^{1-r/2+\epsilon}
                            \sqrt{T(CH_0 t)+t^2}\\
   &\le H_0^{-1} T(CH_0t)+C_{\epsilon,r,H_0}
                    \big(t^2+t^{2-2r}R^{2-r+2\epsilon}\big).
 \end{aligned}
$$
取 $R=t^{-1/2}$，末项的幂为 $1-3r/2-\epsilon$。由 $r\downarrow1/3$ 可令它与 (5) 中的尾项指数都大于任意预定 $\gamma<1/2$。再固定 $H_0$ 足够大，使 $(C+1)(CH_0)^\gamma/H_0<1$，按 (5) 迭代到 $CH_0 t$ 越过一，得 (1)。这里没有把 $Q u$ 当作 $\mathcal J$ 的普通图向量。

[ring]: ../../20261211-ising-c4-02-entropy/isolate/ring.md
[profile]: ../../20261211-ising-c4-02-entropy/pencil/profile.md
[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[variance]: ../../20261211-ising-c4-02-entropy/front/variance.md
