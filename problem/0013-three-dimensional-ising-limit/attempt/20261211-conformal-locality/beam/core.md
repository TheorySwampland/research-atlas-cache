# 局域二次荷的双侧光滑算子核

Lacia。采用[楔切口 (1)–(4)](normal.md)和 03 [空环 (1)–(4)][ring]、[有限横窗 (1)–(2)][share]、[两岸核 (1) 后][common]及各自全部候选输入。$\mathcal J=N\mathcal E$，固定实际目标切线 $X$。令 $M_\pm=\mathcal M_X(W_\pm)$ 为两相反的普通楔代数，$\pi$ 在各自楔上分别正规，二者在 $\mathcal J$ 上的作用对易。$a,b$ 为两条正平移，$Q^0$ 为中央二次光荷。

## 结论

以下向量构成 $Q^0$ 的算子核，亦在普通范数下稠密。每一枚均在两条平移的任意阶图内，
$$
     \boxed{\begin{aligned}
       x&=V_+\Omega_X=V_-\Omega_X,\qquad x\in\operatorname{Dom}Q^0,\\
       V_\pm &: \mathcal H_X\to\mathcal J\ \text{有界},\qquad
                  V_\pm C=\pi(C)V_\pm\quad(C\in M_\pm),\\
       &(u,v)\mapsto e^{i(ua+vb)}V_\pm e^{-i(ua_X+vb_X)}
                                \quad\text{在算子范数下光滑}.
     \end{aligned}}                                                \tag{1}
$$
不要求同一算子同时交织两边，也没有要求 $\pi$ 在并生代数上对真空正规。

## 两份支配同时成立

对任意 $x$，在 $M_+$ 上取 $\varphi(C)=\langle x,\pi(C)x\rangle$，$\omega$ 为真空态。存在趋强于一的收缩 $D_j\in M_+$ 满足
$$
      \varphi(D_j^* C D_j)\le j\omega(C)\qquad(C\ge0).
                                                                    \tag{2}
$$
证明用标准正代表。记 $r_j$ 为 $\omega+j^{-1}\varphi$ 的正代表。它也在交换子代数上支配真空，因为模共轭固定两份正代表。因此 $C'r_j\mapsto C'\Omega_X$ 对 $C'\in M_+'$ 给出收缩，闭包后在正交补上补零即得 $D_j\in M_+$。用 $\varphi\le j(\omega+j^{-1}\varphi)$ 和 $D_j r_j=\Omega_X$ 得 (2)。正代表连续性给 $r_j\to\Omega_X$，从而 $D_j\Omega_X\to\Omega_X$，由交换子真空循环得强收敛。正规性给 $\pi(D_j)x\to x$。再对另一侧作同一操作，另一侧收缩与第一侧对易，故不破坏第一份支配。被同时支配的向量 $x'$ 满足 $C\Omega_X\mapsto\pi(C)x'$ 在各自的楔上有界，因而正好给出 (1) 中的两份交织，但还没有图结论。

## 先证法向滤波保图

只用 03 有限横窗，不用输出腿真二次荷紧。对
$g_l=y^2\gamma(y/l)$ 选平顶窗为光滑平方，故 $|g_l'|^2\le Cg_l$，常数与 $l$ 无关。$\cos(t\sqrt a)$ 相对于 $\sqrt{H^0_{g_l}}$ 的带宽至多 $C|t|$，也相对于 $\sqrt{Q^0}$ 有同样带宽。意思是相隔大于 $C|t|$ 的两段谱投影夹取为零。

确实对给定两槽，采用 03 空环和有限横窗稿，先将两槽置于一份含所需可数演算的表中。空环等距把 $a$ 送到 $a_1+a_2$，$H^0_{g_l}$ 送到第一腿有限横荷 $H_{1,g_l}$，均按连续有界演算。原列每张双份空间已有上述传播速度，因为
$$
       \tfrac12[H_{1,g_l},[a_1+a_2,H_{1,g_l}]]
                  =H_{1,|g_l'|^2}/2\le C H_{1,g_l}
$$
且截断链式成立，见 02 [局部二阶型 (1)][mass]及 t16y [余弦传播 (1)–(2)][tube]。先取 $\sqrt{H_{1,g_l}+\delta}$ 再送 $\delta$ 到零。用两段相隔有余量的连续窗传入极限，再令 $l\to\infty$，得两种带宽。这里只借用一份辅助等距核对带宽，**之后**再对需要的图核表另选共同空环。
沿用两岸核稿的
$$
     F(z)=\exp(-z^\nu e^{-z^{-\nu}}),\qquad
                       0<\nu<1/2,\quad F(0)=1.
$$
对 $0<\epsilon\le1$，
$$
 \boxed{\quad
    \|F(\epsilon a)\|_{\operatorname{Dom}Q^0\to\operatorname{Dom}Q^0}
                       \le C,\qquad
            F(\epsilon a)x\to x\quad\text{于 }Q^0\text{ 图}.
      \quad}                                                       \tag{3}
$$
用 $F(r^2)$ 的偶 Schwartz 余弦原像积分。每个余弦在 $\sqrt{Q^0}$ 上带宽 $d\le C|t|\sqrt\epsilon$，把半轴分为长 $1+d$ 的相邻格，按格对角带和权 $1+Q^0$ 的比得到图上界 $C(1+d)^2$。对原来在固定谱窗内的向量，取固定 $t$ 时余弦趋恒等且输出同在一个紧窗，故图收敛。再用支配收敛及截带稠密性。对 $F(\epsilon b)$ 不需传播，因为 $b$ 与 $Q^0$ 强对易。

## 保留交织的图逼近

若 $x=V\Omega_X$，$V$ 交织 $M_\pm$，则
$$
                 e^{itQ^0}V e^{-itQ_X}
$$
在 $-t$ 为保持该楔的共轭方向时仍交织它。直接将 $e^{-itQ_X}C e^{itQ_X}$ 送过 $V$，用[切口等式 (1)](normal.md)。对 $a,b$ 同理。因而 $F(\epsilon Q^0),F(\epsilon a),F(\epsilon b)$ 各自保留两份交织，同一个因子在两个楔分别用上、下半面的逆 Fourier 核；其在正谱上一致。这里的方向由**移入** $V$ 的共轭决定，与直接平均楔内制备算子的方向相反。最后两个因子使交织具有各阶平移导数，由卷积核各阶导数可积得到。

给定 $x\in\operatorname{Dom}Q^0$，先以 $F(\theta Q^0)x$ 在图上逼近，固定 $\theta>0$ 后可把 $x$ 换为两侧同时支配的普通范数逼近，因 $(1+Q^0)F(\theta Q^0)$ 有界。最后作用 $F(\epsilon a)F(\epsilon b)$ 并按 (3) 送 $\epsilon$ 到零。这证明 (1)。若还要在 $b^0$ 图上稠密，可同用 $b^0\le b$，先截总 $b$ 带，再把 $b$ 磨光放在最后，对 $Q^0$ 的逼近在所用 $b$ 滤波固定后取得。

[ring]: ../../20261211-ising-c4-03-even-channel/lane/ring.md
[share]: ../../20261211-ising-c4-03-even-channel/lane/share.md
[common]: ../../20261211-ising-c4-03-even-channel/cone/common.md
[mass]: ../../20261211-ising-c4-02-entropy/review/local.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
