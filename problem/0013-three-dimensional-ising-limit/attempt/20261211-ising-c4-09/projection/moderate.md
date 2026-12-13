# 去量后仍很高的盒子只承担幂小的平方费用

Lacia，ising-max-09。候选。用[法向平方和 (1)–(4)](square.md)（84c70d77）、[法向权 (3)](trace.md)（ab175b3d）、[径向积分 (4)](integral.md)（177f976e）、[两荷乘积 (1)](../arbor/product.md)（35993015）及 04 [同盒两点 (1)](../../20261211-scale-information/contact/joint.md)（f2248b16）。单场任意减量。

## 高荷上盖

在法向平方和稿的任一实际切线取恰根体窗 $v$，$0\le b\le v,\ u=v-b$。记 $d_D=\Delta_D(b)$，$T_D(w)=g_s J(w|_D)$，$s$ 为边长，$\tau_D=\min(1,T_D(v))$，$m_D=\inf_D D_xF(v)/g_s$。任一固定二进网上有模型常数 $C,\xi>0$ 使
$$
 \boxed{\qquad
      \sum_{D:T_D(u)\ge M} m_D d_D^2
                      \le C M^{-\xi} D_bF(v)
                          \qquad(M\ge1) .
       \qquad}                                                     \tag{1}
$$
允许两表在某盒上都已碰到首根，此时 $d_D=0$。按 $v$ 的固定行，$u$ 删去非零部分即严格根前。

## 高荷段上追踪两个不同的系数

给定小 $\epsilon>0$。对任一严格根前体窗 $a$，中心 $y$ 任意，$J_r=J(a|_{Q_r(y)})$，$T_r=g_rJ_r$，$H_r=h_y(a|_{Q_r(y)})$，$Y_r=g_r H_r/(1+T_r^2)$。如果在 $p\le r\le q$ 有 $T_r\ge K_\epsilon$，则
$$
      \boxed{\quad
       c\,(q/p)^{-\epsilon}\frac{g_p}{g_q}
                \le \frac{Y_q}{Y_p}
                \le C\,(q/p)^\epsilon\frac{g_p}{g_q}.
         \quad}                                                    \tag{2}
$$
事实上在任一至多两倍的子段 $[s,t]$，由同盒两点的高荷系数，
$$
      \left|\log(H_t/H_s)-2\log(J_t/J_s)\right|
       \lesssim\int_s^t(g_s J_r)^{-1/3}\,d\log J_r
       \lesssim K_\epsilon^{-1/3}.
$$
最后一个界允许本层荷任意大幅上升。先对全段求和，再在两端换成 $Y$，取 $K_\epsilon$ 大得 (2)。局部恰根沿退步取极限，先在假设上留两倍门槛。该估计的重点是两侧保留**同一份** $g_p/g_q$，后面一项会以平方出现，另一项只以一次出现。

## 移给同一层的更大盒

设 $M$ 充分大，$N=2^j$ 取不超过 $M^{1/(2\beta)}$ 的最大二次幂。对每个所计 $D$ 取第 $j$ 代祖先 $B$，以及 $P=8B$。对任意 $y\in D$，$2s\le r\le 32Ns$，所有 $v_t=v-t b,\ 0\le t\le1$ 均有
$$
             g_r J(v_t|_{Q_r(y)})
                           \gtrsim M N^{-\beta}\ge \sqrt M
$$
至固定倍，因为包含 $D$ 且 $v_t\ge u$。记 $G=g_s/g_{Ns}$。由 (2) 和同倍数可比性，
$$
            m_D\lesssim N^\epsilon G\, m_P,\qquad
                      d_P\gtrsim N^{-\epsilon}G\,d_D .             \tag{3}
$$
首项在同一个 $y$ 上按法向权 (3) 分别读两个盒，$m_D\asymp\alpha(y)/Y_s(y;v)$，$m_P\asymp\alpha(y)/Y_{Ns}(y;v)$。次项沿 $b$ 积分，在 $P$ 上只用来自 $D$ 的减量。$D$ 的角导数密度在 $y$ 至多 $C Y_{2s}(y;v_t)$，因为 $D\subset Q_{2s}(y)$。在 $P$ 上同一密度至少为 $c Y_{Ns}(y;v_t)$，因为 $Q_{Ns}(y)\subset P$。用 (2) 逐点下盖后即可沿共同时间积分。

每个 $B$ 只可能来自一枚这样的 $D$。否则 $B$ 中有两枚不交盒，以 $g_{Ns}$ 同时量两份荷均至少 $c M N^{-\beta}$，违背两荷乘积 (1)。因此在每层全部 $P=8B$ 的重叠度有固定上盖，且 $\tau_P=1$。由 (3)
$$
              m_D d_D^2\lesssim (N^{3\epsilon}/G)m_P d_P^2 .
$$
选 $3\epsilon<\alpha_0$，$\alpha_0$ 为滑动下幂，则该系数是 $M$ 的负幂。对 $P$ 按法向平方和 (3) 的重叠版求和，得 (1)。有界的 $M$ 直接用全量上盖。若只计 $D$ 在某个集合内，右边当前仍按全表付费，因为 $P$ 可能越界。
