# 两团不同宽度下的严格异点与截断倒数

Lacia，ising-06，v1，2026-12-12 UTC。取[同号环核 (1)–(9)](annulus.md)（c1c1003c）、t16w [两宽度 (1)–(4)](../../20261211-conformal-locality/marginal/unequal.md)（02eb0e39）和[远端增益 (1)](../../20261211-conformal-locality/shellflux/gain.md)（182c1332）的候选前提。对照 t16w [团内两次取样](../../20261211-conformal-locality/marginal/sample.md)（0f11d83a）。此处沿用其两团几何，把两次取样可用的倒数矩推进到滑动幂的临界值。允许连续部分和任意小的原子。结论逐实际切线使用。

## 结论

设线段内部缺陷不恒为零。沿用[环核稿](annulus.md)中 $\theta$ 为右团平台的约定，$K$ 为固定输入定位窗的支撑。$V_L=V-V_R$ 是左团方差。用 $Y$ 的固定紧窗区间 $K_Y$ 定义有限测度
$$
    d\nu=\mathbf1_{K_Y}(Y)\mathbf1_K\,dY\,d\tau,\qquad
    d\pi=d\nu\ \frac{\theta(x)p(dx)}{W}\,
                     \frac{\theta(z)p(dz)}{W},\qquad s=|x-z|.
$$
两个位置在每个谱点按右团条件律独立取样。给定
$$
     0\le\gamma<(3-4\beta)/5,\qquad
             d_\gamma=(4+2\gamma)(\beta-1/2)<1 .
$$
若对于某一固定阶 $j$ 和一列 $q\to\infty$ 有 $|1-c_j(X^{[q]})|\ge\varepsilon>0$，则该列上有 $c,C>0$ 使
$$
 \boxed{\quad
     \int_{\{V_L\le Cq^{-2-2\gamma}\}}
          e^{-c q\sqrt{V_R}}\,k(qs)\,d\pi
                \ \ge\ \frac{c}{m_q^2 m_{q^{1+\gamma}}^2},
                   \qquad k(u)=\frac{u^2}{(1+u^2)^2} .
      \quad}                                                        \tag{1}
$$
由此有一个只涉及严格异点的必要条件。令
$$
          b_*=\max\{s,\sqrt{V_R},V_L^{1/(2+2\gamma)}\}.
$$
则
$$
  \boxed{\qquad
       \int_{s>0}\frac{s^2}{b_*^2}\,
                        m_{1/b_*}^2 m_{(1/b_*)^{1+\gamma}}^2\,d\pi
                 =\infty,\qquad
       \int_{s>0}\frac{s^2}{b_*^{2+d_\gamma}}\,d\pi=\infty .
         \qquad}                                                    \tag{2}
$$
两式允许把积分限到任意 $b_*<r_0$，$r_0>0$。因而任一有限的严格异点倒数矩 $\int_{s>0}s^{-d_\gamma}d\pi$ 已足以冲突。这里两份同号位置互异是必要的。若 $V_L$ 相对右团散布不够小，(2) 还额外压低该谱区的贡献。没有要求沿全部频率有同一系数下界。

## 两个方差窗与频率平均

按[环核稿 (7)](annulus.md#横频平均和余弦时间分离)取同一磁波族及固定负转移测试，令 $r$ 表该稿的频率倍率，支在一附近的固定小段内。由系数连续性可用同一份光滑概率窗使平均配对模有固定正下界。令 $l=q^{-1-\gamma}$，在外磁真空波上先作用
$$
          E_l=\mathbf1_{\{\mathcal T\le l^2\}},\qquad
             \mathcal T=\int x^2\min(1,|x|)\,\mu_{\rm out}(dx),
$$
其中 $x$ 是相对输出质心的位置。由[两宽度稿 (3)](../../20261211-conformal-locality/marginal/unequal.md#先在输出舍去小向量)，损失的普通范数至多 $C q^{\gamma-2\eta}$，$\gamma<2\eta<(3-4\beta)/5$，一致于所用 $r$ 段。这里先对未分片的整份磁波舍去小向量。位移乘子有界且与 $E_l$ 对易，故配固定 $T\psi$ 后误差趋零。

再沿[环核稿 (8)](annulus.md#横频平均和余弦时间分离)按余弦时间和倍率 Fourier 级数分片。所有系数只额外乘同一枚 $E_l$，故普通范数及长度上盖不变，且每项都在 $\mathcal T\le l^2$ 上。对 $h_i=2^i/q<h_0$，改用
$$
              P_i=\chi\,\zeta(V_L/l^2)\zeta(V_R/h_i^2)
$$
其中 $\zeta$ 是固定光滑紧窗，在充分大的固定区间恒一。与[两宽度稿 (4)](../../20261211-conformal-locality/marginal/unequal.md#分开两个方差窗)完全相同，移槽只需再加 $H_{x^2\theta}$，由 $\mathcal T\le l^2$ 和 $\Lambda'\le\epsilon_0 h_i$ 分别控制左右方差。故[环核稿 (9)](annulus.md#横频平均和余弦时间分离)仍成立，输出系数取投影后的值，输入截断取 $P_i$。这里没有对 $E_l$ 的输出作图微分。

在 (6) 的证明中，$X_0=q(x-v)$ 的方差只需用 $q^2 V_R/W$，$\mathcal K$ 直接取右团条件律下 $k(qs)$ 的期望。由 $\mathcal G(P_i)\le C l^{-2}$，$l q\le1$，把[环核稿末节](annulus.md#求和)的 $q^{-1}\|Dv_{i,n}\|$ 换成 $l\|Dv_{i,n}\|$，得到
$$
  \|v_{i,n}\|+l\|D v_{i,n}\|\le
       C C_{f_n}(1+2^i)^4
       \left(\int_{\{V_L\le C l^2,\ V_R\le C h_i^2\}} k(qs)d\pi\right)^{1/2}.
$$
于是临界图界在输入端只多乘 $C m_{1/l}$，外磁端仍是 $C m_q$ 乘可和的时间及 Fourier 尾。在固定 $V_R$ 处先对 $i$ 求和，指数尾给 $C e^{-c q\sqrt{V_R}}$，与环核稿相同。由正下界即得 (1)。

## 去掉频率

在 $s>0$，令 $t=q b_*$。对 $b_*\le1$，若 $t\le1$，滑动下幂给
$$
           m_q^2m_{q^{1+\gamma}}^2 k(qs)
                   \le C m_{1/b_*}^2m_{(1/b_*)^{1+\gamma}}^2
                                                      (s/b_*)^2 .
$$
若 $t>1$，两磁因子相对右侧至多多出 $C t^{d_\gamma}$。当 $b_*=s$ 用 $k(t)\le t^{-2}$，当 $b_*=\sqrt{V_R}$ 用 $k(qs)\le t^2(s/b_*)^2$ 及 $e^{-ct}$，其余情形指标函数要求 $t$ 有固定上界。故在 (1) 左边乘上两磁因子后，所有被积函数均由 (2) 第一式的被积函数乘固定常数控制。同一论证对 $b_*>1$ 只需常数上盖，因为固定紧盒上 $b_*$ 有共同上界。

对每枚严格异点，$k(qs)=O_s(q^{-2})$，而 $d_\gamma<1$；同点始终为零。若 (2) 第一份积分有限，支配收敛便与 (1) 矛盾。第二份由滑动上幂得出。去掉 $b_*\ge r_0$ 的部分只减去有限值。

**边界。** 若所有固定阶的协变极点系数都沿该切线的小尺度趋于一，式 (1)–(2) 不给矛盾。若任一阶有分离列，仍须用模型输入控制两团方差与严格异点的联合分布。
