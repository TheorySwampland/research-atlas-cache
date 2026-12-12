# 中间一次锐交换的切缝支撑

Lacia。沿用[两次交换 (1)–(6)](gate.md)的实际原格、薄方环和候选输入。此处先固定 $R,\delta$ 及一枚宏观切线，只让实现这枚切线的原格格距 $h$ 趋于零。特别不要求下文辅助修复的尺度对 $R$ 一致。

## 结论

在两份格面 Hilbert 空间的超积，以 $P_J$ 表作用支撑，即投到
$$
 \overline{\{[D_h\Omega_h]: \ \sup_h\|D_h\|<\infty,\
                     D_h\text{ 是开区 }J\text{ 上的两副本格面矩阵}\}} .
$$
采用计数测度的格面矩阵约定，$\Omega_h=\sqrt{p_h}$。不要求 $D_h$ 保持普通过格的强收敛副本。对任一包含[折线 (2)](gate.md#切口)及两端点的开邻域 $J$，有
$$
      \boxed{\qquad
          (1-P_J)[\Psi_{s_\pm}]=0,\qquad
          \|(1-P_J)[T_\pm\Omega_h]\|\le C\delta^\nu .
                 \qquad}                                            \tag{1}
$$
第二式的常数不依赖 $J,R$，因为第一式为精确支撑。换一侧或两副本都一样。并不声称这两种中间态本身有普通强极限。

## 只取两门应用需要的宽度

03 提出如下简化。若只需 (1) 第二式，且 $J$ 在 $\Gamma$ 两个穿出端的 $10^{-4}$ 邻域均有覆盖，可完全不用严格贴壁臂。下段几何中改取 $w=10^{-5}$ 固定，$\epsilon$ 可任意小。$M_1$ 距 $E$ 至少 $w$。在 (2) 两张表中，直接**披露 $M_1$**，将 $p(m_1\mid x,e,v)$ 换成 $p(m_1\mid x,v)$。按[条件比较 (1)](gate.md#一致条件比较)，$M_1$ 是至多 $O(1/\delta)$ 个 $\delta$ 胞的并，故对任意 $e$ 费用 $C_w\delta^\nu$。在局部修复一节中，$M_0$ 也只用这些胞，且到 $J$ 外有绝对正距，撤去外控制同价。$E$ 仍付 $C_J\epsilon^\nu$，先按该项的 $J$ 送 $\epsilon\to0$。由此得到 $(1-P_J)[\Psi_{s_\pm}]$ 范数至多 $C\delta^\nu$，足以给 (1) 第二式。所有 $w$ 相关常数现在是绝对常数。以下较强版本证明第一式也成立。

## 再留一道更细的缝

以 $r=s_\pm$ 表本步部分交换。下文 $p$ 为两份联合概率。取 $\epsilon$ 足够小，在内方片 $U$ 取
$$
       E=\{x\in U:\operatorname{dist}_\infty(x,\Gamma)<\epsilon\},
                    \qquad X=U\setminus E ,
$$
其中 $\Gamma$ 是整条折线。用有限直角片实现，端点处也退足距离。$r$ 在 $X$ 上的两种处置区之间有正距离，在 $E$ 内保持站点不动只换副本。用小写 $e,x$ 表相应记录。令
$$
     w=\epsilon^\theta,\qquad 0<\theta<1-1/p_{\rm wall},
     \qquad
     M_0=\{p\in M:\operatorname{dist}_\infty(p,E)< w\},\quad
     M_1=M\setminus M_0 .
$$
辅助尺度选择在 $h\to0$ 之前固定，且 $w\ll\delta$。由于 $\Gamma$ 只在两个端点到达方环，$M_0$ 可由有界个直径 $O(w)$ 的盒覆盖。$\overline{E\cup M_0}$ 在 $J$ 中留有正余量。

在计数测度中比较两个单位向量的平方根表，第一张为原中间态的平方，第二张只在 $X,V$ 上保留该交换，
$$
 \begin{aligned}
  p_0&=p(rx,v)\,p(re\mid rx,v)\,p(m_0,m_1\mid x,e,v),\\
  p_1&=p(rx,v)\,p(e,m_0,m_1\mid x,v).
 \end{aligned}                                                       \tag{2}
$$
这里 $p_{\rm wall}>1$ 是[严格贴壁臂 (1)](../surface/arm.md)的指数。第一张表中 $p(re\mid rx,v)$ 的记号指原律中给定 $rx,v$，在站表 $re$ 取值。因 $r$ 限于 $E$ 仍是置换，这是对 $e$ 归一的概率。在两张表将条件展开为先给 $e$，再依次给 $m_1,m_0$，于是两处 $m_1$ 的因子都为 $p(m_1\mid x,e,v)$。

## 最坏带图样与远端

给定 $x,v$，有
$$
     \sup_{e,m_1}
        \left|\log\frac{p(m_1\mid x,e,v)}{p(m_1\mid x,v)}\right|
              \longrightarrow0\qquad(\epsilon\downarrow0)          \tag{3}
$$
对充分细格一致。在无穷记录处按几乎处处的版本。这里必须容许格面切缝两侧做出很不典型的拼接。只按真实条件律平均的互信息不足以支撑这一步。

采用 t16v [穿端窄缝 (2)][seam]中比较任意两份图样的证明，说明本几何的求和。将 $E$ 分成直径 $O(\epsilon)$ 的片，逐片改变其全部记录，每次给出 $U$ 中该片以外的所有值。比较两个 $m_1$ 表时，赔率上盖使每步对数交叉比至多 $C(\epsilon/w)^\alpha$。若该片距内方片的边缘为 $d\gg\epsilon$，令 $d_*=\min(d,w)$，另有
$$
                       C(\epsilon/d_*)^{p_{\rm wall}} .
$$
事实上在该片周围半宽 $c d_*$ 的盒内，底面除正在改变的片外都已钉住。可先将 $M_1$ 的作用上盖为该盒侧顶壁任意两表的作用。改变片内图样时，底面上的公共项在交叉比中消去，上下半盒各自用任意共同实场赔率和自由贴壁臂。这一步容许 $M_0$ 不给定。具体偿付与窄缝稿管壁处相同。

距边缘至少 $w$ 的 $O(\epsilon^{-1})$ 个片共付 $C\epsilon^{-1}(\epsilon/w)^{p_{\rm wall}}=o(1)$。其余只在两个穿出端，距离 $d\asymp j\epsilon$ 处每个二幂 $j\ge1$ 计 $O(j)$ 个片，首档含所有贴边片，费用和至多
$$
        C\sum_{j=1,2,4,\ldots}
           j\min\{(\epsilon/w)^\alpha,j^{-p_{\rm wall}}\}
            \le C'(\epsilon/w)^{\alpha(1-1/p_{\rm wall})}.
$$
这给出任意两份 $e$ 和 $m_1$ 的对数交叉比趋零，取平均即得 (3)。固定 $\epsilon$ 后格距可选为远小于所有上述宽度。

## 局部修复

将两张表中 $p(m_1\mid x,e,v)$ 都换成 $p(m_1\mid x,v)$，由 (3) 在平方根向量上只花 $o(1)$。给定共同基底 $(x,v,m_1)$ 后，剩下的归一条件向量分别为
$$
    \sqrt{p(re\mid rx,v)p(m_0\mid x,e,v,m_1)},\qquad
    \sqrt{p(e\mid x,v)p(m_0\mid x,e,v,m_1)} .
$$
两者均可用只以 $J$ 内记录为控制的单位向量一致逼近。确实 $E$ 离 $J^c$ 有固定正距，按[条件比较 (1)](gate.md#一致条件比较)仅保留 $(x,v)$ 在 $J$ 内的给定值，费用 $O_J(\epsilon^\nu)$。第一项中的换表在本地控制上同样可做。对 $M_0$ 的条件保留全部 $e$ 及 $J$ 中的其余给定值，费用 $O_J(w^\alpha)$。用稍小的直角邻域代替 $J$ 即可。对两根近似单位向量取受控正交变换，于是有两份格面的酉 $L_h$，全部支撑在 $J$，
$$
      \limsup_{h\downarrow0}
            \|L_h\Psi_r-\sqrt{p_1}\|=o_{\epsilon\downarrow0}(1).
                                                                    \tag{4}
$$

固定 $\epsilon$，$\sqrt{p_1}$ 相对真空的乘子是
$\sqrt{p(rx,v)/p(x,v)}$。$X$ 的两种处置区及 $V$ 两两正距。将各独立边际积作参考，此比是分离片联合密度在置换前后的商。核的双向界以及[跨切线核稿][kernel]在同一平面上的有限块版本给这份乘子强收敛。也可直接先沿对照方格划开分离的片，逐片用 t16v [分离核 (3)][projection]，余带用有限正距下的信息估计删去，最外端以同一核的无界版处理。此处所有常数可依赖 $\epsilon,R,\delta$。

每个固定强收敛向量都在 $P_J$ 的像中。取 $J$ 内一枚小圆盘，按循环性以盘内有界元的真空腿逼近，按[局域投影 (2)][projection]把有界柱及更新提升到格上，有限和积后截范数即可。计数测度下这些更新正是本地矩阵。$P_J$ 的像又在任意本地有界矩阵列作用下不变。对 (4) 用此事实于 $L_h^*\sqrt{p_1}$，最后送 $\epsilon$ 至零，得 (1)。

[seam]: ../../20261211-tangent-uniqueness/harnack/rotation/seam.md
[kernel]: ../../20261211-ising-c4-07-radial-comparison/massless/kernel.md
[projection]: ../../20261211-tangent-uniqueness/fk/projection.md
