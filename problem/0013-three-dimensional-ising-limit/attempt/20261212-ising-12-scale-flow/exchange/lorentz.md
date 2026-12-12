# 反向仿射伸缩下的 Hardy 交反测

Lacia，ising-12。把[四维平面反测 (1)–(5)](hardy.md)放进完整的 $SO^+(1,2)$ 酉表示。这里增加了两个相反仿射关系、固定的楔实空间、每个有限参数下的标准实空间交。模型仍不含 Ising 光荷的横向位置平方，不是题定格或任何真实磁切线的反例。

## 协变算子

以 $\mathcal K$ 表四维平面稿的整体系数空间，$A,S,U_\theta=e^{i\theta S},f,\ell$ 保留该稿记号。采用 $(+,-,-)$ 度规，取质量一的未来双曲面 $\mathcal P$，以 $d^2p/p_0$ 为测度。用
$$
   \mathcal H=L^2(\mathcal P;\mathcal K),\qquad
   R_p=\begin{pmatrix}
          p_0&\mathbf p^{\mathsf T}\\
          \mathbf p&I+\mathbf p\mathbf p^{\mathsf T}/(1+p_0)
        \end{pmatrix}
$$
的旋转无扭推进，将 $(1,0,0)$ 送到 $p$。在齐次 Lorentz 群上取
$$
     (V_g h)(p)=U_{\omega(g,p)}h(g^{-1}p),\qquad
     R_p^{-1} g R_{g^{-1}p}=\operatorname{diag}(1,\operatorname{Rot}_{\omega(g,p)}) .
$$
右侧固定时间单位矢量，且满足乘积余循环，故 $V$ 是强连续酉表示。连续性先在紧支光滑向量上核对。可附加平移 $e^{ip\cdot x}$ 及一个独立真空直和项，得到正能量表示。下面都在非真空部分计算。

对非零未来光向量 $n$，令 $\phi(p,n)$ 为 $R_p^{-1}n$ 的空间方向角。置
$$
     (Q_n h)(p)=(p\cdot n) U_{\phi(p,n)} A U_{\phi(p,n)}^* h(p).
$$
按直积分定义正自伴算子。由两次搬回静止标架只差上述旋转，
$$
       Q_{a n}=a Q_n\quad(a>0),\qquad
                     V_g Q_n V_g^*= Q_{g n}.                       \tag{1}
$$
取 $n_\pm=(1,\pm1,0)$，$n_0=(1,0,1)$，$e^{isB}=V_{\Lambda_x(s)}$，其中正向推进将 $n_+$ 乘 $e^s$。则
$$
     e^{isB}Q_{n_\pm}e^{-isB}=e^{\pm s}Q_{n_\pm}.
$$
令 $L_R=V_{\Lambda_y(\log R)}$，定义与[条带稿 (5)](../strip.md#共向极限)相同的共轭，
$$
   A_{\pm,R}=\frac1{2R}L_R Q_{n_\pm}L_R^*
       =\frac{1+R^{-2}}4 Q_{m_{\pm,R}},\quad
   m_{\pm,R}=(1,\pm\sin\theta,\cos\theta),\quad
                  \theta=2\arctan(1/R).
$$
由 (1) 或逐动量的有界收敛，两个算子都强预解收敛到 $A_*=Q_{n_0}/4$。

## 有限参数的标准性

令 $j$ 为反转第二空间坐标的反射，$(Jh)(p)=\overline{h(jp)}$，用四维稿构造的实基作复共轭。$j$ 与 $\Lambda_x(s)$ 对易且将静止旋转角反号，故 $J B J=-B$，$J Q_{n_\pm}J=Q_{n_\pm}$。于是
$$
     G=\{h:J e^{-\pi B}h=h\},\qquad
             G_\pm=e^{\pm icQ_{n_\pm}}G,\qquad c>0
$$
中 $G$ 为标准实空间。确实 $J e^{-\pi B}$ 是稠密定义的闭反线性对合。由仿射关系在 $0<\Im s<\pi$ 作延拓，$e^{\pm ic e^{\pm s}Q_{n_\pm}}$ 有界，两端的值在 $s=0,i\pi$ 时互为伴随。因此 $G_\pm\subset G$ 且两份 Tomita 算子为同一闭对合的限制。可先取 $B$ 谱紧向量，在条带两端用谱截断检验，再在 $e^{-\pi B}$ 的图中逼近。

说明 $G_+\cap G_-$ 也标准。对不平行的一对方向 $m_+,m_-$，固定任意紧动量集 $K$，两个静止方向的角距在 $K$ 上一致远离零。四维稿 (3) 的行列式只在两角相同处消失，故其合成下界在该紧集上一致正。任意高谱切口 $N$ 对应的共同低谱投影可逐纤维取两份子空间交，例如用交替投影的强极限取可测版本。在 $K$ 上两动量因子 $p\cdot m_\pm$ 有上盖。故如四维稿 (3)，两份 $Q_{m_\pm}$ 的共同紧谱向量的并在 $\mathcal H$ 中稠密。此处先固定方向，再取谱上盖趋于无穷。原来两枚轴方向相反也适用。

用 06 [Hardy 图 (1)–(2)](../../20261211-c4-06-exterior-response/disk/hardy.md#hardy-范数与-tomita-图)，对 $\operatorname{Dom}S_+\cap\operatorname{Dom}S_-$ 的可测截面，两份图域公式同时成立，无须先知道交标准。若 $h$ 正交于这个共同图域，则对任意两份 Hardy 值域交的条带函数 $F$，有
$$
                         \langle h,e^{isB}F(s)\rangle=0
                                   \quad\text{几乎处处 }s .
$$
这是在上边按 06 的变换作 Fourier 唯一性。取共同紧谱向量的可数稠密族，对每枚向量乘相应足够大的标量 $e^{ib(e^{-z}-e^z)}$ 和同一个处处非零的条带 Gaussian 即在交内。故上式迫 $h=0$。共同图域就是 $(G_+\cap G_-)+i(G_+\cap G_-)$，因为可用共同的闭对合取实部与虚部。分离性由 $G$ 继承。由此 06 [最小公共倍数 (3)](../../20261211-c4-06-exterior-response/disk/hardy.md#盘的最小性)精确成立，这里只用该稿的实空间论证。

## 共向极限中的相消

以 $P_R$ 表下半平面上 $e^{i A_{+,R}/t}\mathscr H\cap e^{-it A_{-,R}}\mathscr H$ 的投影。固定一个有正测度的紧动量集 $K$。在其上取
$$
       \phi_\pm(p)=\phi(p,m_{\pm,R}),\quad
       \phi_c=(\phi_++\phi_-)/2,\quad
       d_p=(\phi_+-\phi_-)/2 .
$$
角差取短弧。因 $R_p^{-1}$ 在光向圆上的作用为光滑微分同胚，$|d_p|\asymp_K R^{-1}$，且 $\phi_c\to\phi(p,n_0)$ 一致。可逐小片选角度分支。

把[四维稿 (4)](hardy.md#会留下的相消方向)的角度换成 $d_p$，各块编号统一取 $j_R=\lfloor R\rfloor$，两份高谱向量都再乘 $U_{\phi_c}$。分母取 $2i d_p c_{j_R} y(p)$。该差商在 $K$ 上一致趋于
$$
                  \ell(p)=U_{\phi(p,n_0)}\ell .
$$
两个高谱值都至少为 $c_K m_{j_R}$，而差商只付 $O_K(R^2)$。乘任一 $L^2(K)$ 标量后作为评价测试，故有界的 $F_R\in\operatorname{ran}P_R$ 的任意弱极限均满足
$$
     F\in e^{i(1/t-t)A_*}\mathscr H,\qquad
       \langle\ell(p),F(t,p)\rangle_{\mathcal K}=0
                             \quad\text{几乎处处 }p\in K .           \tag{2}
$$
此处可先取固定内点 $t$，实际只需 $-i,-2i$。第一句按共同极限算子谱分解，用四维稿的标量论证。

选非零 $\chi\in L^2(K)$，取 $f_*(p)=\chi(p)f$。两荷在它上面都具有与 $R$ 无关的共同紧谱上盖。因 $U_\phi f=f$，对任何 $a>0$，
$$
     \langle\ell(p),e^{-a A_*}f_*(p)\rangle
       =\tfrac12\chi(p)\langle\ell,P\rangle
          \left(e^{-a (p\cdot n_0)/4}-e^{-a (p\cdot n_0)/2}\right).
$$
这里 $P$ 为四维稿的低谱单位向量 $Wp$，和动量变量无关。故在 $\chi\ne0$ 处配对非零。按四维稿 (1) 的最后一步，在 $k_{-i}f_*$ 投影及 $F(-i)=f_*$ 的最小范数两处仍分别有严格损失。借用 06 的精确值域交后，这些也是相应模乘子的损失。

**范围。** (1) 真正给出了 Lorentz 协变的正光向算子族和同一固定楔下的两份相反伸缩，各固定夹角实交标准。此族与所有平移对易，缺少实际 $Q=b(Y^2+\Lambda^2)$ 的 $bY^2$ 项，也未证明由不同切点得到的盘交彼此相同。不能把 (2) 当成真实模型上的否定结论。
