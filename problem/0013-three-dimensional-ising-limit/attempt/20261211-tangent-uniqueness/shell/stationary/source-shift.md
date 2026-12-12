# 动量中心的高斯重权与三份平方

用[虚平移的共同算子图 (1)–(8)](source-graph.md)、[封顶稿 (2)、(4)](cap.md)、07 [联合闭型 (1)–(2)][form]和 10 [闭梯度热流 (1)–(5)][heat]及所列候选前提。固定实际切线，$A,C,J_i,\mathbf P$ 及 $D$ 沿用共同图，$P=P_1$，$J=J_1$。$K_{\rm m}$ 为全标记生成元，$\mathfrak h$ 为其非负型，它与标记平移强对易。只有在梯度闭像上使用 $K_{\rm m}\ge|\mathbf P|$。内积右线性。

## 三种权

令 $a>0,\ \mathbf a=a e_1$，$q_{\mathbf b,t}$ 是共同图稿任意方向的虚移磁源，取
$$
 \begin{gathered}
     X=\mathbf P-2t\mathbf a,\qquad
     V=V_{a,t}=e^{|X|^2/(8t)}q_{\mathbf a,t},\qquad F=DV,\\
     M=\|F\|^2,\qquad E=\|A V\|^2,\qquad
     R=\langle A V,(A-P)V\rangle\ge0,\\
     L_i=y_i-i X_i/(4t),\qquad
     \mathscr I=E_\pi\iint |y-z|^2 k(y,z)
            \Re(\overline{F_y}F_z)\,M_2(dy)M_2(dz),\\
     \mathscr N=\sum_i\|(P-K_{\rm m})_+^{1/2}y_i F\|^2.
 \end{gathered}
$$
$X$ 是动量差，本页不用它标切线。$M$ 只表一个数。联合谱中 $P-K_{\rm m}$ 的正部在 $F$ 和 $X_i F$ 上均为零。得到
$$
 \boxed{\begin{aligned}
        (tM)'&=-2t\sum_i\|L_i F\|^2,\\
        (tE)'&=-2t\sum_i\mathfrak h(L_i F)
             +2at\langle V,P V\rangle+2t\mathscr I,\\
        (tR)'&=-2t\sum_i\|(K_{\rm m}-P)_+^{1/2}L_i F\|^2
                -2at\langle V,(A-P)V\rangle
                +2t(\mathscr N+\mathscr I).
 \end{aligned}}                                                     \tag{1}
$$
撇号取固定 $a$ 的时间导数。高斯重权使首行右侧是完整的平方，末行中由二次位置和推进各产生的动量项精确消去。误差项的积分上盖见[两份余项](source-cost.md)。

## 用普通虚移给出图

有共同 $\operatorname{Dom}B$ 图中的积分公式
$$
        V=\frac{2t}\pi\int_{\mathbb R^2}
                    e^{-t|\mathbf b-\mathbf a|^2}q_{\mathbf b,t}
                                                         \,d^2\mathbf b .
                                                                    \tag{2}
$$
确实图中绝对收敛及时间可微性由[共同图 (2)](source-graph.md)得到。先截 $\mathbf P$ 在有界集，将 $q_{\mathbf b,t}$ 按 $q_{\mathbf a,t}$ 表示，令 $h=\mathbf b-\mathbf a$。共同乘子是 $\exp(h\cdot X-2t|h|^2)$，积分正给 (2) 左侧。故 $X_i V, |X|^2 V$ 也在同图中，分别用 $h_i,|h|^2$ 加权便可。实参数 $\eta\in\mathbb R^2$ 取 $e^{\eta\cdot X}V$ 时，可在 (2) 的高斯积分里再乘 $\exp(4t\eta\cdot h-2t|\eta|^2)$。于是 $1\le t\le2,\ |\eta|\le2$ 时，
$$
             \|B e^{\eta\cdot X} V\|\le C(1+a)^N .                  \tag{3}
$$
类似地 $X_i^j V$ 可取任意固定阶。以上先按有界动量带检验，再取极限。

令 $b_i=a_i+X_i/(4t)$，此处为动量乘子。在 (2) 内对 $q_{\mathbf b,t}$ 用[共同图 (1)](source-graph.md)，对高斯权微分，得到
$$
    A V'=(1/(2t)-|X|^2/(16t^2)) A V-C V-2i\sum_i J_i b_i V .
$$
用 $[J_i,P_j]=-i\delta_{ij}A$，即
$$
           A V'=-C V-2i\sum_i b_i J_i V
                            -(1/(2t)+|X|^2/(16t^2)) A V .           \tag{4}
$$
这里 $J_i b_i V$ 有定义，由平移共轭的差商即得 $b_i J_i V$ 的定义及所写等式。对标记位置有 $[y_i,P_j]=-i\delta_{ij}$，因为移支平移 $\tau_x$ 满足 $y_i\tau_x=\tau_x(y_i+x_i)$。故由 (3) 及 $D$ 交织平移，$\|e^{\eta\cdot X} y_i F\|$ 在同一参数段也有多项式上盖。此式可直接在标记水平 Fourier 表示中对乘子作分布微分，约定 $y_i=-i\partial_{p_i}$。尤其 $y_iF$ 在 $P$ 的域中。

## 动量交叉项

用 $H=1,A,A-P$，令 $\widetilde H=1,K_{\rm m},K_{\rm m}-P$，分别对应；$\widetilde H D V=D H V$ 在下文只按型和交织理解。置 $\mathcal R=\langle A V,H V\rangle$，$H_i=0,P_i,P_i-\delta_{i1} A$，即 $[H,J_i]=i H_i$。有
$$
   2\Im\sum_i\langle H V,b_i J_i V\rangle
                 =\sum_i\langle V,b_i H_i V\rangle+\mathcal R/(2t).
$$
这是在联合谱上对 $H b_i$ 的刚体推进求导。为避开乘积域，可先在 $A\le n$ 取光滑截断，截断的对数导数有一致上盖，微分后所有乘子由固定倍的 $(1+A)^2$ 支配。两边取极限，左边用 $b_i H V\in L^2$，右边用 $V\in\operatorname{Dom}A$。同样可用 $H X_i$ 作此计算。将 (4) 配 $2H V$，得
$$
 \mathcal R'=-2\Re\langle H V,C V\rangle
       -\frac1{8t^2}\sum_i\langle X_iF,\widetilde H X_i F\rangle
       +2a\langle V,H_1 V\rangle
       +\frac1{2t}\sum_i\langle V,X_i H_i V\rangle .                \tag{5}
$$
各处含联合算子的标记配对均可用型值解释。

对 $H=A$，另有
$$
     \Re\langle A V,C V\rangle
                     =\sum_i\mathfrak h(y_i F)-\mathscr I.          \tag{6}
$$
由[封顶稿 (4)](cap.md)及[共同图 (4)](source-graph.md)的说明，$\Re\langle A V,B V\rangle$ 可写作 $\Re\mathfrak h(F,(1+|y|^2) F)$ 的带权延拓。对位置紧支的标记向量展开，只有跳项在将两枚位置因子分到两槽时产生差，恰为 $-\mathscr I$。传递时取 $w=(1+|y|^2)^{1/2}$，以 $w F$ 的联合型逼近，$F,y_i F$ 均由有界 Lipschitz 乘子给出；$\mathscr I$ 绝对可积及连续性可用[余项稿 (1)](source-cost.md)的 $a=1$ 版本，该估计不使用 (6)。减 $\mathfrak h(F)=\|A V\|^2$ 得 (6)。对 $H=1$ 相应第一项就是 $\sum_i\|y_iF\|^2$，无余项。对 $P$ 有
$$
               \Re\langle P V,C V\rangle
                       =\sum_i\langle y_iF,P y_i F\rangle ,
$$
因 $P V$ 在 $\operatorname{Dom}B$，位置交换的常数项纯虚。

再计算
$$
    2\Im\sum_i\langle y_i F,\widetilde H X_i F\rangle
                   =-2\mathcal R-\sum_i\langle V,X_i H_i V\rangle .
                                                                    \tag{7}
$$
确实左端等于 $2\Im\sum_i\langle J_i V,H X_i V\rangle$，用 $D^*y_i D=J_i$ 及梯度交织。为核对型域，可先将 $H X_i V$ 用有界物理能量带截断，再传极限，因为 $y_i F$ 在 $\operatorname{Dom}\sqrt{K_{\rm m}}$，$X_i F$ 亦然。对 $P$ 部分用 (3) 的动量图。于是与 (5) 相同的刚体微分给 (7)。

把 $\sum_i\langle L_i F,\widetilde H L_i F\rangle$ 完全展开，交叉项是 (7) 右侧除以 $4t$。代入 (5) 得
$$
  (t\mathcal R)'=-2t\sum_i\langle L_i F,\widetilde H L_i F\rangle
                    +2at\langle V,H_1 V\rangle
                    +2t\,\mathbf1_{H\ne1}\mathscr I .
$$
最后在 $H=A-P$ 时，标记负谱部分只读 $y_i F$，得 (1)。首行也给
$$
            M'=-2\sum_i\|y_i F\|^2-\frac1{8t^2}\||X|F\|^2 .        \tag{8}
$$
还原平方时用 (7) 在 $H=1$ 的数值。这里 $M$ 已带高斯重权，和 10 原稿未加权的 $M(t,\mathbf a)$ 分开。

[form]: ../../../20261211-ising-c4-07-radial-comparison/shell/form.md
[heat]: ../../../20261211-ising-c4-10-replica-coupling/orbit/heat.md
