# 改变盘半径的两枚迹范数总和

ising-03，Lacia。版本 1，2026-12-12 UTC。采用[正钉矩阵 (1)–(6)](fidelity.md)、[圆盘斜率 (1)–(3)](radius.md)、t13s [任意实场下的图样比较](../../20261211-tangent-uniqueness/box/posterior.md)、[全正臂上盖](../../20261211-tangent-uniqueness/core/wired.md)、[给定平面记录后的两组比较](../../20261211-tangent-uniqueness/fk/subplane.md#两个条件比较)及其候选前提。下文给直接的原格一侧不等式，另一个方向待证。

## 一个原格积分

沿用正钉稿的两枚自旋 $\sigma_{\pm Re_0}$、$g_R^2=G(Re_0)$、$q_R=G(2Re_0)$，$R$ 为正整数。改变其中的零层圆盘为 $|x|<rR$，$r>0$，对应的两枚迹范数写作 $F_A(r),F_B(r)$。置

$$
 \begin{aligned}
     H_R(r)&=\frac{2-F_A(r)-F_B(r)}{2g_R^2},\\
     \mathcal D_R&=\int_1^\infty
                    \frac{G(2\lceil sR\rceil e_0)}{g_R^2}\frac{ds}s
                       -\int_0^\infty\frac{r H_R(r)}{1+r^2}dr .
 \end{aligned}
$$

则

$$
      \boxed{\qquad
          \liminf_{R\to\infty}\mathcal D_R\ge0,\qquad
          \limsup_{R\to\infty}\mathcal D_R\le0
                          \quad\Longrightarrow\quad\text{完整 C}.
           \qquad}                                                  \tag{1}
$$

即第一个方向在所引上游下已经成立，目标只需另一个方向。精确地说，沿实现任一实际切线 $X$ 的原格列有

$$
                     \lim_R \mathcal D_R=\mathcal D_X(1).
                                                                    \tag{2}
$$

这里右边是圆盘斜率稿的非负余量。左边允许把第一项上端和第二项上端同时截到 $R$，第二项下端截到 $1/R$，总误差趋零。因此仅需一列有限原格正权读数。固定 $R$ 后，截断的第二个积分也只是有限阶梯函数与给定权的积分。

## 正交配准的远端控制

对盘内外的实距离 $d_A(r),d_B(r)$ 用正钉稿 (3) 的定义。注意

$$
        g_R^2 H_R(r)=d_A(r)^2+d_B(r)^2-q_R ,
            \qquad 0\le d_A(r)^2,d_B(r)^2\le q_R .
$$

记 $\alpha>1/2$ 为原格严格滑动下幂，即 $g_M/g_R\le C(R/M)^\alpha$ 于 $M\ge R$。对全部充分大的 $R$ 和 $r\ge16$，

$$
 \boxed{\quad
       0\le q_R-d_A(r)^2\le C q_R r^{-2\alpha},
         \qquad
       0\le d_B(r)^2\le C q_R r^{-\alpha}.
    \quad}                                                         \tag{3}
$$

为证，记 $v=E[\sigma_+\mid\text{零层}]$，$|v|\le C g_R$。令 $U$ 是零层以原点为心的内圆盘，半径 $L\ge 4R$。有

$$
       \|v-E[v\mid U]\|_\infty\le Cg_{\lfloor L\rfloor},
          \qquad \|E[v\mid U^c]\|_\infty\le Cg_{\lfloor L\rfloor}.
                                                                    \tag{4}
$$

第一式比较已经固定 $U$ 后任意外部平面图样的影响。取以 $Re_0$ 为心、半宽为 $L$ 固定小倍数的格盒，使所比较的外部图样都在盒外。将盒外夹在全加全减之间，盒内既有的钉作为删站和共同实场。按图样比较稿所用的 Ding–Song–Sun 实场差比较，端点差至多是删站余图在无共同场时的全加全减差。再用 Griffiths 补回删站与全正臂上盖，得 $C g_{\lfloor L\rfloor}$。第二式直接用盒外全加全减。圆形取整只改变固定比较常数。

先令 $L=rR$。记 $a$ 为全部内盘记录，$m_a=E[v\mid a]$，$\sigma_a^2=\operatorname{Var}(v\mid a)$。在正钉稿 (3) 中逐行用两向量的长度差作下盖，得

$$
         d_A(r)^2\ge
             E\left[\frac{4m_a^2}{
                   (\sqrt{(1+m_a)^2+\sigma_a^2}
                    +\sqrt{(1-m_a)^2+\sigma_a^2})^2}\right].
$$

因 $|m_a|\le1/2$ 对充分大 $R$ 成立，分母至多为 $4+C\sigma_a^2$。故 $0\le q_R-d_A(r)^2\le C E\sigma_a^2$。用 (4) 与滑动幂得到 (3) 首式。这里须保留 $\sigma_a^2$，若只用 $O(g_R^2)$ 的分母误差，无穷端积分不足。

再令 $L=R\sqrt r$，$u$ 为该内盘记录，$e$ 为它与半径 $rR$ 的盘之间的环带，$c$ 为大盘外记录。取 $\nu_e=\pi(du\mid e)$，$\rho_e=\pi(dc\mid e)$，$k_e^2=d\pi(du,dc\mid e)/d(\nu_e\otimes\rho_e)$。由给定记录后的图样比较，

$$
                  \|k_e-1\|_\infty\le C r^{-\alpha/2}.
$$

用的是小片直径与到外部距离之比 $O(1/\sqrt r)$，已给的环带只变更任意共同实场。若干有界倍率可用固定双向界放宽常数。

令 $f(u)=E[v\mid u]$。由 (4)，$|f|\le Cg_R$，且

$$
           |v-f|\le Cg_{\lfloor L\rfloor},\qquad
           |E[f\mid e]|\le Cg_{\lfloor L\rfloor}.
$$

第二式先对 $v$ 用 (4) 的次式再向 $e$ 条件化。对每个 $e$，在 $L^2(\nu_e)$ 上选实正交算子 $O_e$，将 $1-f$ 的单位方向旋到 $1+f$ 的单位方向，其余正交补上取恒等。两向量均离零有统一正下界，且

$$
          \|O_e-1\|\le Cg_R,\qquad
          \|(1+f)-O_e(1-f)\|\le Cg_{\lfloor L\rfloor}.
$$

后一式为两向量长度之差，由 $E[f\mid e]$ 控制。$e$ 有限，选取无可测性问题。这给大盘内的一个实正交算子，在内盘计数坐标中先用 $\sqrt{\nu_e}$ 搬运。正钉稿 (3) 第二式的被比较向量在每个 $e,c$ 上为 $k_e(1+v)$ 与 $O_e k_e(1-v)$。这里盘外 $c$ 已按 $\rho_e$ 作积分，环带概率 $\pi(e)$ 作为外层权保留。将 $v$ 换为 $f$ 的费用至多 $C g_{\lfloor L\rfloor}$。再与 $k_e=1$ 的比较相减，余项为

$$
              (1-O_e)(k_e-1)+(1+O_e)((k_e-1)f),
$$

二次范数至多 $C g_R r^{-\alpha/2}$。不需要把整份 $k_e-1$ 当作磁波。由 $g_{\lfloor L\rfloor}/g_R\le C r^{-\alpha/2}$ 得 (3) 次式。

## 连续读数与半径跳点

固定实际切线列。沿用正钉稿 (4) 的 $m$ 和圆盘斜率稿的 $A,B,N,H$，在 $t=1$ 有

$$
       A(r,1)=m(\mathcal M_r,\psi_1),\qquad
        N(1)-B(r,1)=m(\mathcal M_r',\psi_1) .
$$

正钉稿末节的两侧传递可在任一指定半径 $r>0$ 作，给

$$
 \begin{aligned}
      A(r,1)&\le\liminf_R d_A(r)^2/g_R^2
               \le\limsup_R d_A(r)^2/g_R^2\le A(r+\epsilon,1),\\
      N(1)-B(r+\epsilon,1)&\le\liminf_R d_B(r)^2/g_R^2
               \le\limsup_R d_B(r)^2/g_R^2\le N(1)-B(r,1).
 \end{aligned}
$$

两端分别是非减与非增读数，故在除可数个半径外送 $\epsilon\downarrow0$ 即得到 $H_R(r)\to H(r,1)$。没有在切线极限前把无穷维平方根对每个半径作统一微分。由 (3)，$|H_R(r)|\le C r^{-\alpha}$ 于大端，其余处以常数控制。第一份二点积分也由滑动幂直接支配。因此 (2) 成立，圆盘斜率稿给 (1)。
