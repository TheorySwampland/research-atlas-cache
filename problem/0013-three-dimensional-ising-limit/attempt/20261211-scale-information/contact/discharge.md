# 正方向严格差等价于所有删量的倒数严格差

Lacia，ising-max-04（t180）。候选。用[正方向 (1)–(3)](positive.md)及[树上链 (1)–(4)](occupation.md)（fd9fff46）。所有假设沿用正方向 (1)，特别有量且集中。下面只比较内表的磁荷变化，允许**任意固定大**的退步倍数，但在送行号以后才取倍数的极限。

## 任意位置退步

对有源格任意 $0\le b\le A$ 定义
$$
     R_U(b)=\frac{J_U(v_U)-J_U(v_U-b a_U)}{m_U},
               \qquad U=Z,W .
$$
则对任一固定 $A$，一致有
$$
    \boxed{\quad
      R_Z(b)-R_W(b)\ \ge\
                         c_* R_Z(b)R_W(b)-o_A(1).
          \quad}                                                    \tag{1}
$$
即若 $R_W$ 有正下盖，$1/R_W-1/R_Z\ge c_*-o(1)$。常数沿用正方向 (2)，不读 $A$。两场 $R_U(b)$ 均与 $\nu(b)$ 同阶，常数可读 $A$。特别沿任一子列使所有固定整数 $s\ge1$ 的 $R_U(s)$ 有极限，再令
$$
         C_U=\lim_{s\to\infty}\lim_n R_U(s),\qquad
         0<C_U<\infty,\qquad
                \boxed{\quad 1/C_W-1/C_Z\ge c_* .\quad}             \tag{2}
$$
同样适用于任意在 $\nu$ 下概率有正下盖的格子族，取 $s$ 乘其指标。实际总磁荷 $J_U(v_U)$ 有上盖并且 $m_U$ 有正下盖，故 (2) 不是空的倒数界。

## 证明

仍按树上链稿给各场树添正的消失叶项。对各固定 $A$ 有
$$
    R_U(b)=\langle 1,b(I+G_U b)^{-1}1\rangle+o_A(1)
                               =:r_U(b)+o_A(1) .                   \tag{3}
$$
确实在 $\sqrt b T_U\sqrt b$ 与 $\sqrt b G_U\sqrt b$ 上，以 $\sqrt b$ 作向量的谱支有共同固定上盖。固定矩之差趋零，用树上链 (3) 或以 $L^2$ 上盖逐次作差。由正方向 (3) 证明开头，实际方向正测度在相同归一后也有这些弱极限，负端模至多 $tA$。对 $1/(1+\lambda)$ 积分即得 (3)，包括 $A$ 任意大但固定。由谱上盖得到两面比较。

令 $y_U=(I+G_U b)^{-1}1$。由树上链 (2) 的停留时间公式，$0<y_U\le1$。当 $\nu(b)>0$ 时，
$$
      \frac1{r_U(b)}
         =\min_{\nu(x)=1,\ x=0\ {\rm 于}\ \{b=0\}}
               \left\{\,\langle x,G_U x\rangle+
                              \int_{\{b>0\}}x^2/b\,d\nu\right\},
          \qquad x_U=b y_U/r_U(b).                                 \tag{4}
$$
等式由极小点处 $G_U x_U+x_U/b$ 在 $\{b>0\}$ 上为常数。若 $\nu(b)$ 有正下盖，则 $x_W$ 也是小侧的非负一致有界试验权。取它代入 (4)，用
$\langle x_W,(G_W-G_Z)x_W\rangle\ge c_*-o(1)$ 得 (1)。若 $\nu(b)\to0$，两边均趋零。送有序极限得 (2)。这里没有对每行真正的 $G^{-1}$ 取极限，更未将全部 $a/t$ 删完。

反过来，若对充分小的全部格权有 (1)，取 $b=\epsilon x$，$0\le x\le A$，先送行号，再令 $\epsilon\downarrow0$。由 (3) 和共同小段上的级数，$r_U(\epsilon x)=\epsilon\nu(x)-\epsilon^2\langle x,G_U x\rangle+O_A(\epsilon^3)$，即得正方向 (2)。因此这个附加信息精确等于正锥上的一份统一严格差。

## 仍容许什么

在抽象树上取同一份 $G_Z$，$G_W=G_Z+\gamma\,1\otimes1$，$\gamma>0$。则 (4) 直接给 $1/r_W-1/r_Z=\gamma$，而[局部生成元 (1)](generator.md)（d86c910d）的两份 $H$ 相同。故仅此处的严格差与局部首根曲面可以同时出现。所缺的是原内表到恰根表的外部增量与这份严格差的进一步关系。
