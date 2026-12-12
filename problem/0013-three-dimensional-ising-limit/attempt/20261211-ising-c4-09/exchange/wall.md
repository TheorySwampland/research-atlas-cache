# 任意邻胞背景使远探针的增量序失效

Lacia，ising-09。回应 t16x [局部梯度 (7)–(8)](../../20261211-ising-kac-fold/response/gradient.md) 及 10 端[整胞摊开 (1)](../../20261211-ising-c4-10-replica-coupling/tilt/true-probe.md)。沿用本端[远端相对式 (2)、(6)](../entropy/remote.md)、[窗口 (1)–(2)](../cosine/ledger.md)、[三边伸长 (1)](../cosine/stretch.md)与各自上游候选。反测只用于区分重新施场与已经存在背景时的增量。原两稿不依赖这里被否定的命题。

## 两个相邻立方

令 $X$ 是题定模型任一实际磁切线的固定正倍数，$Y=X(k\,\cdot)$，$k\ge1$ 固定，允许 $k=1$。写 $g_Z(r)=\sqrt{K_Z(r)}$，$g=g_X$。两表全尺度的 $g$ 双向可比。记 $b_Z(h;y)=D_y Q_Z(h)$，对非负背景 $w$ 与非负增量 $v$ 定义
$$
       I_Z(w,v;y)=\log b_Z(w;y)-\log b_Z(w+v;y).
$$
观测位置 $y$ 与两份源分离。两胞为最大范数球 $B_s(-s e_1)$、$B_s(s e_1)$，$0<s\le1$，观测点 $y=-s e_1$。$s$ 可随下文 $N$ 任意趋零。$v$ 在左胞，$w$ 在右胞，各为光滑紧支正体源。固定 $0<t<1$ 后可以使
$$
   \boxed{\qquad
             I_Y(tw,tv;y)/I_X(w,v;y)\longrightarrow+\infty
              \quad(N\to\infty).
   \qquad}                                                        \tag{1}
$$
全表在所有球上的原始质量乘该球二点根可以一致趋零。若取 $t=t_N\downarrow0$，还可以同时要求
$$
   \sup_z\sum_{l\in\mathbb Z}
        \left[g_Y(2^l)t_N(w+v)(B_{2^l}(z))\right]^2\longrightarrow0,
      \qquad \inf_z b_Y(t_N(w+v);z)\longrightarrow1 .              \tag{2}
$$
固定 $t$ 版不要求 (2)。两版也都可将 $y$ 换成支在 $B_{s/8}(y)$ 的任意非负光滑概率窗，在取对数之前读窗。可以仅固定 $s$ 而不缩小支撑域。

## 逐圈屏蔽

取固定的非负光滑概率密度 $\psi$ 支在 $B_{1/32}(0)$ 内，$\psi_{r,a}$ 是宽 $r$、中心 $a$ 的保质量缩放。取充分大固定 $M$，置
$$
 r_j=s4^{-j}/M,\qquad
     w_j=\frac{\varepsilon}{g(r_j)}\psi_{r_j,r_j e_1},
 \qquad w=\sum_{j=1}^N w_j,\qquad
     v=\frac{\varepsilon}{g(r_{N+1})}\psi_{r_{N+1},-r_{N+1}e_1}.
$$
记 $h_u=w+uv,\ 0\le u\le1$。单枚脉冲对于任一中心、任一半径 $a$，其 $g(a)$ 乘球质量上盖为
$$
          C\varepsilon\min\{(r_j/a)^\alpha,(a/r_j)^{3-\beta}\}.
$$
这是滑动幂和密度上盖，$1/2<\alpha\le\beta<3/4$。因而全表的相应上盖为 $C\varepsilon$，对二幂半径求平方和至多 $C N\varepsilon^2$，后一式由几何卷积的二次范数得到。对任意 $0<\lambda\le1$ 和 $Z=X,Y$，有
$$
             Q_Z(\lambda h_u)\asymp \lambda\varepsilon/g(r_1).
                                                                    \tag{3}
$$
上盖用总质量，下盖只留第一枚脉冲。其零场方差至多 $C\varepsilon^2$，用[实方向下盖 (4)](../coefficient/charge.md)及 Wick，再沿强度积分。

以下 $x$ 是 $v$ 支撑中的施场位置，与观测点 $y$ 不同。记
$$
 R_Z(a;x)=\tfrac12\iint\rho_Z(x,z,z')a(z)a(z')\,dz\,dz',
$$
其中 $\rho$ 用[磁荷分配 (2)](../cosine/packet.md)的三标核。在 $\varepsilon\downarrow0$ 时，一致于 $N,s,x,u$ 及 $0<\lambda\le1$ 有
$$
 \begin{aligned}
    -\log b_Z(\lambda h_u;x)
                 &=\lambda^2 R_Z(w;x)+o(1)\lambda^2 N\varepsilon^2
                                    +O(\lambda^2\varepsilon^2),\\
    R_Z(w;x)&\asymp N\varepsilon^2,\qquad R_Y(w;x)\le R_X(w;x).
 \end{aligned}                                                     \tag{4}
$$
可按几乎处处版本读 $x$。核与三点直径的二点值可比。每枚 $w_j$ 与 $x$ 相距可比 $r_j$，本枚的自配对给 $c\varepsilon^2$，相隔 $l$ 代的交叉项至多 $C4^{-\alpha l}\varepsilon^2$。与 $v$ 有关的项合计 $O(\varepsilon^2)$，自项用密度上盖和 $2\beta<3$。末项序用 $Y=X(k\cdot)$ 下三边伸长，$k=1$ 时取等。

为核对第一行，按[梯度稿 (2)](../../20261211-ising-kac-fold/response/gradient.md)的传递把窗口式用在以 $x$ 为心的二幂环上。环荷乘二点根的总平方和至多 $C\lambda^2 N\varepsilon^2$。每段固定 $m$ 环只碰 $C_m$ 枚脉冲，每枚任意限制的磁方差至多 $C\lambda^2\varepsilon^2$。由上引实方向下盖，该窗的真实分配在裸质量的 $[\exp(-C_m\lambda^2\varepsilon^2),1]$ 倍之间，真实分配按从零沿射线积分。故换回裸质量只付 $O_m(\varepsilon^2)$ 倍的二次型。对两个环号 $i,j$，以 $a_i$ 表 $g_Z(2^i)$ 乘该环裸质量，配对至多 $C2^{-\alpha|i-j|}a_i a_j$。窗口平均遗漏比例为 $\min(1,|i-j|/m)$，总代价至多 $C\sum a_i^2/m$。先固定大 $m$ 再缩小 $\varepsilon$，得到 (4)。

## 外部响应

选 $M$ 使[远端相对式 (2)](../entropy/remote.md)的误差小于 $1/2$。所有 $Z=X,Y$ 的 $b_Z(\lambda h_u;y)$ 均至少 $1/2$，由 (3) 及同稿 (6) 从零积分。于是
$$
 I_Z(\lambda w,\lambda v;y)
   \asymp K_Z(s)\frac{\lambda^2\varepsilon}{g(r_1)}
                   \int_0^1 b_Z(\lambda h_u)[v]\,du .             \tag{5}
$$
这里对增量先用 (2)，没有把两份有绝对误差的远端值相减。若用概率窗，窗内 $K_Z$ 都与 $K_Z(s)$ 可比，其余步骤相同。

固定 $0<t<1$。由 (4) 对两场作差，取足够小的 $\varepsilon$，对充分大 $N$ 有
$$
         b_Y(t h_u;x)/b_X(h_u;x)\ge
                             \exp(c(1-t^2)N\varepsilon^2).
$$
这对 $v$ 几乎处处和 $u$ 积分适用，(5) 给出 (1) 的下盖 $c' t^2\exp(c(1-t^2)N\varepsilon^2)$。既可固定 $\varepsilon$ 足够小，也可取 $\varepsilon=N^{-1/4}$。后一个选择再令 $t_N=N^{-1}$，常数统一，仍趋于无穷。此时 $Nt_N^2\varepsilon^2\to0$，由球估计与[同根上盖 (3)](../cosine/ledger.md)得 (2)。

## 使用边界

$w$ 在邻胞中可接近公共壁，尺度横跨任意多层。没有给出两胞距离固定可比胞宽时的反例。$v$ 的添加在两表上都只产生很小的绝对变化。本例排除的是以固定常数跨表比较有任意背景的**增量**，不影响总损失的无背景序、本表撤邻居后的整胞替换、或仅对特定近极值列提出的条件。
