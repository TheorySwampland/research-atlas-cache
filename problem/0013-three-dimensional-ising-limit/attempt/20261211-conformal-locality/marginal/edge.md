# 边界商上的压力与大自旋

Lacia。采用[长度零端的质量型商 (1)–(7)](quotient.md)及相同候选前提。下文先只使用 $V,V_0,B$、$D_t$、$\Pi,T_t$ 及 $u$ 的记号。沿同一份磁权，$M$ 质量，$\Lambda$ 真长度。这里的边界波本身是普通向量，边界源则在 $V^*$。

## 两份矩

每个 $v\in B$ 都满足
$$
  \boxed{\quad
    \|\Lambda v\|\le 2\|Mv\|,\qquad
    \|M\Lambda^k v\|^2+\|\Lambda^k v\|^2
               = k^2\|\Lambda^{k-1}v\|^2\qquad(k=1,2,\ldots).
  \quad}                                                            \tag{1}
$$
特别 $\|e^{s\Lambda}v\|_V\le C_s\|v\|$ 对 $0\le s<1$。第一式对小质量端保留了比 $\|\Lambda v\|\le\|v\|$ 更窄的位置。

证明。取 $f=f(\Lambda)$ 为实光滑内紧窗。由正交和[型商稿 (3)](quotient.md#内部振子给出的衰减)，
$$
       \|M f v\|^2+\|f v\|^2=\|f' v\|^2 .
$$
可取 $f$ 为 $r=\Lambda$ 的截断，在 $0$ 处仍为零，逐点趋向 $r$，且 $|f'|\le 1+o(1)$。例如用 $(r-\epsilon)_+$ 在大半径以后线性降到零再作窄卷积。对两份窗之差的等式和支配收敛给出 $rv\in V_0$ 及第二式的 $k=1$。递推时用该窗的 $k$ 次幂，导数由 $C_k r^{k-1}$ 上盖，得全部等式。任一 $k$ 的范数至多 $k!\|v\|$，故指数图收敛。用 $k=2$ 及 $v\perp_V\Lambda^2v$，
$$
       \|\Lambda v\|^2=-\langle Mv,M\Lambda^2v\rangle
                    \le2\|Mv\|\|\Lambda v\| .
$$
这即第一式。

## 边界伸缩

令 $P$ 为 $B$ 上的有界正算子
$$
             (x,P y)_V=\langle Mx,My\rangle .
$$
则对每个 $v\in B$ 有
$$
 \boxed{\begin{aligned}
    \frac{d}{dt}\|T_t v\|_V^2 &=-2\|M T_t v\|^2 ,\\
      T'_0 u&=\delta u-2P u,\qquad
                        (u,P u)_V=\delta\|u\|_V^2 .
 \end{aligned}}                                                     \tag{2}
$$
确实对 $x\in B$，
$$
   \|(1-\Pi)D_h x\|_V
    =\sup_{\substack{y\in V_0\\\|y\|_V=1}}
       |(e^{-2h}-1)\langle M D_{-h}y,M x\rangle|
                        \le C|h|\|x\|_V\qquad(|h|\le1) .
$$
用了 $D_{-h}y\in V_0$。所以
$$
        \|T_h x\|_V^2=\|x\|_V^2+(e^{-2h}-1)\|M x\|^2
                                        +O(h^2)\|x\|_V^2 .
$$
取 $x=T_t v$ 得首式。对 $x=u$，用 $T_h^*u=e^{-\delta h}u$ 及实部求导可得最后一式，也可直接按下面的展开核验。按算子范数有 $T_h^*T_h=I-2hP+O(h^2)$。故
$$
 T_hu-e^{\delta h}u
       =(T_h^*)^{-1}(T_h^*T_h-I)u
               =-2h P u+o(h)\quad\text{于 } V .
$$
这里逆群的强连续性由原群及图伴随直接得到。于是 $T'_0u=\delta u-2Pu$，与左特征关系配对得最后一式。

更确切地，若 $\lambda_0>\delta$ 且全部系数为一，则
$$
               P u\ne\delta u,\qquad
                  \inf\sigma(P)<\delta<\sup\sigma(P).              \tag{3}
$$
若首个不等式失败，则 (2) 给 $T_tu=e^{-\delta t}u$，违反型商稿的判据。第二项由 $P$ 的谱定理及 (2) 得出。反向若 $P\ge\delta I$，(2) 直接给 $e^{\delta t}\|T_t\|\le1$，这时任意 $v$ 的接触非零即可。

## 高静止自旋的必要性

设另采用 07 [低质量逃逸 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/commutator/low.md)的全扇区候选输入。$S$ 为静止自旋。若 $v_j\in B$ 的图范数为一而 $(v_j,Pv_j)_V\to0$，则
$$
      \boxed{\quad
           \|\mathbf1_{\{|MS|\le R\}}v_j\|\longrightarrow0
                     \qquad(R<\infty).
            \quad}                                                  \tag{4}
$$
确实由 (1) 及假设，$\|v_j\|\to1$，$\|M v_j\|+\|\Lambda v_j\|\to0$。07 稿允许任意实际切线列。若 (4) 在直积分上失败，按各条向量的范数平方作概率，取一列纤维，使正规化后的 $M,\Lambda$ 两范数趋零而所需投影有共同正下界。此与该稿矛盾。特别，在 $B$ 中任何 $MS$ 谱统一紧的非零向量族，如果都在图单位球面上，则 $P$ 的 Rayleigh 商有严格正下界。这个结论并未给出 $\delta$ 的数值下界。
