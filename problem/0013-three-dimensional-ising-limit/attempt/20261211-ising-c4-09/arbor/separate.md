# 分离时只计一侧的近根

Lacia，ising-max-09。候选。用[联合增长 (2)–(3)、(6)](joint.md)及其中所列 04、01 输入，再用 05 [清洁点 (1)][point]（49a80232）。本稿只计一侧的排名。另一侧只须磁荷有固定小下盖，允许该侧磁谱任意分散，允许其终点荷无界。

## 一侧门槛

沿用[联合稿](joint.md)的原格或实际磁切线，两表 $a,b\ge0$ 同在 $Q_R$、$F(a+b)<1$。另设两支撑距离至少 $\eta R$，$\eta>0$ 固定。为免单位混淆，写
$$
       U(t,s)=g_R J(ta+sb),\qquad \alpha=g_R|a|,\qquad
       m_a(\delta)=\#\{j:\lambda_j(a)\ge1-\delta\} .
$$
存在只依模型与 $\eta$ 的 $\epsilon>0,C$ 使若 $U(0,1)\ge2\epsilon$，则对所有 $0<\delta\le1/4$，
$$
 \boxed{\quad
       \log(1+g_R J(a))\le
          C\left[1+m_a(2\delta)+\alpha/\delta+\log(1/\delta)\right].
 \quad}                                                            \tag{1}
$$
例如取 $\delta=1/4$，右边至多 $C'(1+m_a(1/2))$。没有使用合窗或 $b$ 的根数。$a$ 的 $1/2$ 以上根数若趋无穷，仍可换用更窄的谱带。下文 (5) 还允许按背景采用不同的实际费用。

## 直接换成磁荷坐标

使用联合稿 (2) 的矩阵与无量纲向量。以 $z=U(0,s)$ 参数化 $s$，在 $z\in[\epsilon,2\epsilon]$ 上 $0<s\le1$，$h_0=\partial_s U(0,s)=\|V b_b\|^2>0$。允许 $s<1/2$。记
$$
    P(t,z)=U(t,s(z)),\quad w=V b_b/\sqrt{h_0},\qquad
            L=VQ^*/\sqrt{h_0},\qquad \|w\|=1 .
$$
有 $P(0,z)=z$，且
$$
 \begin{aligned}
       P(t,z)&=z+t\langle c,(I-tA)^{-1}c\rangle,\\
       \partial_z P(t,z)&=\|w+t L(I-tA)^{-1}c\|^2,\qquad
                \partial_z A=L^*L .
 \end{aligned}                                                      \tag{2}
$$
关键是
$$
    \boxed{\qquad
        \operatorname{tr} L^* L\le C\alpha,\quad
        0\preceq A-D,\quad \operatorname{tr}(A-D)\le C\alpha z .
    \qquad}                                                         \tag{3}
$$
事实上 $\Gamma_{ab}(sb)=\operatorname{tr}(Q V^2 Q^*)$。对[双窗行列式][marker]的对数先取 $t$ 导数于零，$-\partial_t\log M(ta+sb)|_{t=0}=s\operatorname{tr}(QVQ^*)$，再取 $s$ 导数即可。因支撑相隔，05 [清洁点 (1)][point]给
$$
     \Gamma_{ab}(sb)\le C g_R^2 |a|\,D_b J(sb)
                        =C\alpha h_0
$$
于 $0\le z\le 2\epsilon$，只需 $\epsilon$ 充分小。对原格中 $R$ 受限而半径不足一时可用[单站 (2)][dir]，或只在足够大 $R$ 使用本稿，小 $R$ 由下述有界尺度说明处理。对实际磁切线逐固定试验用对应格胞表取限，预留分离距离及小荷余量。积分即得 (3)。还由 $s QVQ^*\preceq I-D$ 得 $\|c\|^2\le C(\alpha+z)\le C'$，不需 $s$ 的下盖。

令 $m_z=\operatorname{rank}\mathbf1_{[1-\delta,1)}(A)$。在去掉 $D$ 中 $\lambda\ge1-2\delta$ 的子空间后，对 $A$ 达到门槛的其余部分每维都要花至少 $\delta$ 的 $A-D$ 迹。由最小最大原理
$$
                   m_z\le m_a(2\delta)+C\alpha z/\delta .           \tag{4}
$$

## 每个背景各自增长

令 $W_z$ 为 (2) 中的向量，只把 $(I-tA)^{-1}$ 限于上述 $m_z$ 维的谱。其余部分所费的范数至多 $C/\delta$，由 (3) 得出，常数与 $z$ 无关。定义 $\mathcal C_z$ 为[斜率 (4)](slope.md)允许的一份费用，取实轴区间覆盖下文使用的 $1-t$ 范围即可，或直接取 $1+2m_z$。分母可约去没有向量留数的极点。

对每个 $z$，04 [混合导数 (1)][relay]给
$$
       \partial_t\log(\partial_zP)
             \ge c_\epsilon\partial_t\log P ,
$$
因 $P\ge z\ge\epsilon$。而 $\partial_zP(0,z)=1$。它保证 $P\ge P_*=C_1\delta^{-C_2}$ 后，$\sqrt{\partial_zP}$ 与 $\|W_z\|$ 可比。常数可使 $P(1/2,z)<P_*$。在首次达到 $P_*$ 后套用[对数坐标 (2)](slope.md)，用 $U=P,\ V=\sqrt{\partial_zP}$，和联合稿同取 $r=-\log(1-t)$。在此前直接用 $\partial_zP\ge1$。两种区间合得
$$
 \boxed{\qquad
       \frac{\partial_z P(t,z)}{P(t,z)^2}
            \ge \exp\{-C[1+\log(1/\delta)+\mathcal C_z]\},
                         \qquad 0\le t\le1 .
 \qquad}                                                           \tag{5}
$$
没有对谱簇的间距或留数模长作假设。读 $t=1$ 时先在 $t<1$ 证明再取极限。给任意可测的逐点上盖费用，积分得
$$
   \frac1{g_R J(a)}\ \ge\
   \frac1{P(1,\epsilon)}-\frac1{P(1,2\epsilon)}
        \ \ge\ \int_\epsilon^{2\epsilon}
                    \exp\{-C[1+\log(1/\delta)+\mathcal C_z]\}\,dz .
                                                                    \tag{6}
$$
第一步由 $J(a)\le J(a+s b)$。取 (4) 的共同上盖即 (1)。这一步不需要在整段中固定同一份近谱。

小尺度说明。若 $R$ 小于由 $\eta$ 固定的常数，在原格中可选 $\epsilon$ 使 $J(sb)$ 本身充分小，$q_i(sb)\lesssim J(sb)$（由 05 [清环单站 (3)][barrier]的微分上盖，在这里取常数倍即可）。于一站 $i$，$D_b\Phi_{\{i\}}=\Gamma_{ib}/(1+q_i^2)$，同一单站上盖给 $\Gamma_{ib}\lesssim D_bJ$，足够推出 (3)。所有小尺度使用 $\lesssim$，不需要常数为一。

[point]: ../../20261211-ising-c4-05/zero/point.md
[dir]: ../../20261211-ising-c4-05/zero/direction.md
[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[marker]: ../../20261211-c4-01-dilation-order/polar/marker.md
[relay]: ../../20261211-scale-information/gap/relay.md
