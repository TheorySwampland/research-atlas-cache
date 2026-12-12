# 面磁压强的形变费用至多为真实相对熵

ising-c4-10 内部 tilt。沿用[双包比较](packet.md)和[统一伸缩速度](speed.md)的候选输入，特别使用 t13t [实轴压强逐边式 (2)](../../20261211-conformal-locality/choice/magnetic/pressure.md)。光滑紧支面窗 $f\ge0$，$T_t$ 是面内的光滑流，$T_0=\mathrm{id}$，初速度 $v$。置
$$
      P(f)=\log E e^{X(f)},\qquad
      \mathcal H(f)=D P(f)[f]-P(f)=E[W_f\log W_f].
$$
这里 $W_f=e^{X(f)-P(f)}$。存在与形状、强度、场单位和切线无关的 $C_0$，使
$$
 \boxed{\quad \left|\partial_t|_0\, P((T_t)_\# f)\right|
                \le C_0 \operatorname{Lip}(v)\,\mathcal H(f).
        \quad}                                                     \tag{1}
$$
只用支撑上速度的 Lipschitz 常数。任一保持各点距离非减的流使 $P$ 非增。又 $0\le\mathcal H(f)\le P(f)$，由凸性及 GHS 对 $t\mapsto DP(tf)[f]$ 的凹性。故若沿流 Lipschitz 常数积分为 $l$，则
$$
               e^{-C_0 l}P(f)\le P((T_1)_\# f)\le e^{C_0 l}P(f).
                                                                    \tag{2}
$$

## 两包的正相互作用

沿用[双包稿 (3)–(4)](packet.md#分子分母的估计)的记号。由该稿的正投影和外场缓冲，$\mu=m_C(x)/g(r)\le C L^{-a_*}$，$a_*>1/2$ 为滑动幂下端。因此
$$
   0\le\alpha_A\alpha_B\le C(L^{-a_*}+\delta^\gamma)^2 a b,
             \qquad c a b\le \beta\le C a b .
$$
取 $\delta$ 足够小，$L$ 足够大，给出
$$
 \begin{aligned}
 D_P(A,B\mid C)
    &:=P(C+A+B)-P(C+A)-P(C+B)+P(C)\\
    &=\log\left(1+\frac{\beta-\alpha_A\alpha_B}
                          {(1+\alpha_A)(1+\alpha_B)}\right)
                       \asymp K(r) q(A)q(B).
 \end{aligned}                                                       \tag{3}
$$
即使磁荷的一阶响应在空球里很小，这个压强相互作用仍有正的下盖。这里 $q$ 为同一切线的远端磁荷。

## 对网格求和

如[伸缩稿 (7)–(8)](speed.md#删除源的树上增量)，在嵌套二幂网格中对盒 $U$ 定义
$$
 \Delta_U=P(f)-P(f\mathbf1_{U^c}),\qquad
       E_{U,m}=\sum_{V\in U^{(m)}}\Delta_V-\Delta_U .
$$
$U^{(m)}$ 为深度 $m$ 的全体子盒。因 FKG，增加其它非负场使每份增量非减。故不交盒删源的损失之和至少等于删去并集的损失，$E_{U,m}\ge0$。若 $A,B$ 为 $U$ 内的两份子源，未同时碰到任一深度 $m$ 子盒的正质量部分，按两组分子盒即得
$$
          E_{U,m}\ge D_P(A,B\mid f\mathbf1_{U^c}).
$$
这是因为两整组产生的差恰是 (3) 第一行，而 $D_P$ 对每枚输入由 FKG 非减。任一层的 $\Delta_U$ 总和介于 $P(f)$ 和 $D P(f)[f]$ 之间，分别由并集和一阶切平面比较。因此
$$
                    \sum_U E_{U,m}\le m \mathcal H(f).             \tag{4}
$$

按伸缩稿的[九套网格](speed.md#有限网格和求和)分距离层，对距离 $\asymp r$ 的一对小块取 $A,B$ 为其上的源，并选一枚充分大固定倍的缓冲盒 $U$，使 $C=f\mathbf1_{U^c}$ 满足 (3) 的条件。由[伸缩稿 (4)、(6)](speed.md#两点正测度和填回其它内场)、[双包稿 (2)](packet.md)与 (3)，
$$
      r^2\iint A B\,K_f^\perp
         \le r^2\iint A B\,K_{A+B}^\perp
         \le C_1 K(r)q(A)q(B)\le C_2 E_{U,m}.
$$
这里 $m$ 可统一选取。逐边压强式的空间权绝对值至多 $\operatorname{Lip}(v)|z-w|^2$。于是每对小块使用上述上盖，按有界重数及 (4) 求和得 (1)。这一步只撤下两包以外的场，保留其自身剂量引起的法向协方差损失。

此证明没有使用压力差在全体实窗上的符号，也未控制高斯平滑后任意递增测试的伸缩导数。
