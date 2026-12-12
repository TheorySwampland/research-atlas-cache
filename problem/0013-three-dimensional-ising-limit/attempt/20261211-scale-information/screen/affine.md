# 同时保持所有线性方向的有限表观测

ising-c4-04，Lacia。查重采用 [按单个磁窗调速](../reveal.md)、[正鞅](../../20261211-ising-kac-fold/martingale.md) 及 [原格逆二点](../../20261211-tangent-uniqueness/rigidity/walk.md)。本页在有限表上直接证明。用全协方差的广义逆调节高斯观测。即使观测中出现硬的仿射约束，仍可继续。下一页处理[两图样配对](pair.md)。

## 构造

取有限集 $\Omega$ 上严格正的概率 $\pi$，信号 $X:\Omega\to\mathbb R^n$ 为单射，允许取题定无限临界自由态在任意有限站集上的自旋向量。记 $p_t$ 为当前概率向量，初值 $\pi$。写 $E_t,C_t$ 表示在 $p_t$ 下的均值、协方差，也写 $m_t=E_t X$、$C_t=C_t(X,X)$、$c_t(F)=C_t(X,F)$。令 $D_t=C_t^+$ 为协方差的 Moore–Penrose 逆，$W$ 是标准 $n$ 维布朗运动。取
$$
       dp_t(\alpha)=p_t(\alpha)(X(\alpha)-m_t)^\top D_t^{1/2}dW_t .
                                                                    \tag{1}
$$
在给定支撑的相对内部，信号仿射包方向空间固定，$C_t$ 在此空间正定，在正交补为零，系数局部 Lipschitz。支撑边界处删去零坐标继续。更明确地，在当前支撑上停止于离开任意给定紧内集的时刻，作递增穷尽。质量和恒为一，各坐标是有界鞅，且每个扩散系数平方至多 $p_t(\alpha)$，因为
$$
 \sum_\alpha p_t(\alpha)
       D_t^{1/2}(X(\alpha)-m_t)(X(\alpha)-m_t)^\top D_t^{1/2}
                                  =\Pi_{\operatorname{ran} C_t}.
$$
若在有限时间到界，各坐标有连续极限。此时仿射维数必严格下降。否则 $D_t$ 临近该时刻仍有界，对数坐标的扩散和漂移也有界，正质量不可能趋于零。初始秩有限，因此按此规则存在唯一强解，支撑只会缩小。一点表为吸收态。支撑可在仿射维数下降时失去多枚图样。

对任意实函数 $F,G$，有
$$
 \begin{split}
     d E_t F&=c_t(F)^\top D_t^{1/2}dW_t,\qquad
                         dm_t=C_t^{1/2}dW_t,\\
     d C_t(F,G)&=b_t(F,G)^\top D_t^{1/2}dW_t
                          -c_t(F)^\top D_t c_t(G)\,dt,\\
     b_t(F,G)&=E_t[(X-m_t)(F-E_tF)(G-E_tG)] .
 \end{split}                                                        \tag{2}
$$
均由有限求和和 Itô 公式直接得到。$c_t(F)\in\operatorname{ran} C_t$，故若 $G$ 是信号的仿射函数，
$$
                        e^t C_t(F,G)\ \text{为鞅}.                    \tag{3}
$$
这里及下文的鞅在每个有限时间区间上取，不声称无穷时一致可积。特别 $E C_t=e^{-t} C_0$。$p_t$ 几乎必然有极限，极限的信号协方差为零。因 $X$ 单射，它是某个随机 $\alpha_*$ 的点质量。因此 $\alpha_*$ 的律为 $\pi$，且 $p_t$ 是给出 $W|_{[0,t]}$ 后 $\alpha_*$ 的条件律。

## 高斯报告及信息率

给定真值 $\alpha_*=\alpha$，$W$ 的条件律在截至 $t$ 的滤过上有密度 $p_t(\alpha)/\pi(\alpha)$。由 (1) 与布朗换测度，在同时给出真值的空间上有
$$
           dW_t=D_t^{1/2}(X(\alpha_*)-m_t)\,dt+dB_t,                \tag{4}
$$
其中 $B$ 是独立于 $\alpha_*$ 的标准布朗运动。可以先停在正密度的紧子区间应用换测度，再用任一有限时刻该真值在其条件律下仍有正质量去掉停止。漂移的平方范数在时间积分上的期望至多 $nt$，由给定报告路径后取真值的条件均值即得。中心化使这条公式可跨越秩降。式 (4) 是自适应的连续高斯观测，减项 $D_t^{1/2}m_t$ 只用已有资料。

以自然对数记离散熵为 $\mathsf H$，有
$$
 \begin{split}
    I(\alpha_*; W|_{[0,t]})&=\mathsf H(\pi)-E\mathsf H(p_t)
                         =\tfrac12\int_0^t E\operatorname{rank} C_v\,dv,\\
    \mathsf H(\pi)&=\tfrac12\int_0^\infty E\operatorname{rank} C_v\,dv .
 \end{split}                                                        \tag{5}
$$
实际上，先对 $\sum_\alpha(p_t(\alpha)+\epsilon)\log(p_t(\alpha)+\epsilon)$ 求 Itô 漂移，再令 $\epsilon\downarrow0$。二阶项单调增加至 $\tfrac12\operatorname{Tr}(D_t C_t)$，另一侧由有限表收敛，得第一行。第二行用极限支撑为单点。因为非吸收时秩至少一且不增，故吸收时间几乎必然有限。

本构造在对信号作任意单射仿射换元后给同一后验过程的律。确实在任一固定支撑上，(1) 的扩散协方差由
$$
     \sqrt{p(\alpha)p(\beta)}
       (X(\alpha)-m)^\top D (X(\beta)-m)
$$
所成矩阵及坐标权决定。该矩阵是到各居中信号坐标分别乘 $\sqrt p$ 所张成子空间的正交投影，仿射换元不改此空间。支撑内部的局部唯一性给到界前的律唯一，再按下降的维数继续。

## 最大相关与线性投影

记 $\mathscr P_t$ 为 $L^2(p_t)$ 中到居中信号线性张成的正交投影。由 (2)，
$$
      e^t E C_t(F,F)= C_0(F,F)
              +\int_0^t e^v E\|F-E_vF-\mathscr P_vF\|_{p_v}^2\,dv .
                                                                    \tag{6}
$$
有限支撑下即使 $D_t$ 接近秩降而增大，$c_t(F)^\top D_t c_t(F)=\|\mathscr P_t F\|_{p_t}^2$ 始终至多 $\operatorname{Var}_t F$，所以以上积分恒成立。令 $K_t$ 是从输入真值到上述路径再按 $p_t$ 重抽图样的 Markov 算子。则
$$
                0\preceq K_t|_{\mathbf1^\perp}
                              \preceq (1-e^{-t})I .
$$
若信号不恒定，则任一 $t>0$ 时，最大特征值恰为 $1-e^{-t}$，对应空间正是信号的全部居中线性张成。因 $E[F K_tG]=E[(E_t F)(E_t G)]$，线性方向用 (3) 达到等号。非仿射函数在初始时的投影余量严格为正，(6) 中的积分严格为正。故原信号与报告的最大相关系数为 $\sqrt{1-e^{-t}}$，所有线性方向同时最优。对此无需选择一个特定磁窗。

## 不假设后验保持铁磁

精度矩阵 $D_t$ 只用半正定性。一般有实场的铁磁自旋表，其逆协方差非对角元也可为正。例如四个站 $x,y,u,v$，分别从 $x,y$ 到 $u,v$ 各有同样正键 $J$，没有其它边，给 $x,y$ 相反非零场 $h,-h$。给定 $u,v$ 两自旋后，$x,y$ 条件独立，条件均值为 $\tanh(\pm h+J(\sigma_u+\sigma_v))$。这两枚条件均值在四个图样上的 $\sigma_u\sigma_v$ 系数相反且非零，因为 $h>0$ 时
$$
            \tanh(h+2J)+\tanh(h-2J)-2\tanh h<0
$$
由双曲正切加法公式得到。故将两枚自旋分别线性回归到 $1,\sigma_u,\sigma_v$ 后，两份余量的协方差严格为负。相应二阶 Schur 补的逆在非对角位置严格正。以下配对不主张分歧只沿同一方向发生。
