# 临界径向水平权的正向光动量输运

本端 ising-c4-07，Lacia。采用[临界收缩 (1)](critical.md)、[水平乘子](../review-heat/profile.md)、t16v [推进配对 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)、t16x [磁质量表示](../../20261211-ising-kac-fold/generator/loss.md#磁质量变量中的计算)和 05 [磁波粗界 (3)](../../20261211-ising-c4-05/energy/packet.md)及各自候选前提。

令 $Y=X_{[h]}$，$0<h\le1$。以下所有算子和物理动量均取在 $Y$ 的真面二次空间。在此单位中 $X$ 的 $e^p G_t e^{-p}$ 按长度换元为
$$
    T_t^{(h)}=e^{p/h}\exp[-t(A/h+h Q)]e^{-p/h},\qquad
       Q=L_{|y|^2},\qquad p=|\mathbf P|.
$$
它在全空间是强连续收缩，也可直接在管内乘子证明中用下面的封顶计算。$\mathbf n=\mathbf P/p$，$\mathbf J$ 为两根推进。$A/h+hQ$ 按最大型理解，$Q$ 始终可作型配对。

## 耗散比较

取时间 $[0,t]$ 上二次连续可微的试探 $\psi_s$，有共同紧水平动量支撑 $0<p_- \le p\le p_+<\infty$。设 $\psi_s$ 在 $Q$ 型域及 $A,\mathbf J$ 算子域，且以下各项可积。写
$$
            S=2i\mathbf n\cdot\mathbf J+A/p,\qquad
                       E_s=(\partial_s+S)\psi_s .
$$
则
$$
 \boxed{\quad
    \|T_t^{(h)}\psi_0-\psi_t\|
           \le \left(h\int_0^t Q[\psi_s]ds\right)^{1/2}
                        +2\int_0^t\|E_s\|\,ds .
       \quad}                                                       \tag{1}
$$
尤其不要求 $Q\psi_s$ 是向量。

取 $N>p_+$，$\phi=(p\wedge N)/h$。写 $b_h$ 为 $A/h+hQ$ 的型，
$$
       b_{h,N}(W,Z)=b_h(e^\phi W,e^{-\phi}Z).
$$
由 Fourier 梯度表示，记 $\mathcal F_W=\widehat{D W}$。则
$$
    \operatorname{Re} b_{h,N}(Z,Z)
          =h Q[Z]+\int (h^{-1}-h|\nabla\phi|^2)\|\mathcal F_Z\|^2
                           \ge h Q[Z].
$$
若第二槽为 $\psi_s$，则有精确等式
$$
             b_{h,N}(W,\psi_s)
                     =h Q(W,\psi_s)+\langle W,S\psi_s\rangle .
                                                                    \tag{2}
$$
事实上一次交叉项为 $\langle\mathbf n\mathcal F_W,\nabla\mathcal F_{\psi_s}\rangle
 -\langle\nabla\mathcal F_W,\mathbf n\mathcal F_{\psi_s}\rangle$。第二项分部后给两倍第一项及 $\operatorname{div}\mathbf n=1/p$。平移取 $e^{ixP}$，位置乘子对应 $-i\partial_{P}$，故第一项由推进型表示为 $i\langle W,\mathbf n\cdot\mathbf J\psi_s\rangle$。这里可将 $\mathbf n$ 在带外光滑截断。为核对一般共同型域上 $\mathbf J$ 的识别，只要先让测试 $W$ 在 $B=A+Q$ 算子域，该处由[推进配对的图核](../../20261211-tangent-uniqueness/shell/ground/boost.md#算子及符号)识别，再将 $\mathbf J$ 移到 $\psi_s$，最后取 $B$ 型极限。水平乘子乘测试仍在型域，需要移槽时也可先用平移的 Schwartz 线性组合，其保持 $B$ 算子域。

对 $Z_s=e^\phi\exp[-s(A/h+hQ)]e^{-p/h}\psi_0$ 和 $W_s=Z_s-\psi_s$，有 $W_0=0$。用 (2) 得
$$
   \tfrac12\partial_s\|W_s\|^2
      \le-h Q[W_s]-h\operatorname{Re} Q(W_s,\psi_s)
                            +\|W_s\|\|E_s\|
      \le \tfrac h4 Q[\psi_s]+\|W_s\|\|E_s\|.
$$
在正时间求导，零端由连续性传递。积分后对 $0\le s\le t$ 的 $\|W_s\|$ 上确界解二次不等式，再送 $N\to\infty$，即得 (1)。

## 固定时间的等距右移

在 $Y$ 的磁波空间用[径向磁质量规范](critical.md#径向分量的精确主项)。记 $a=\sqrt{m^2+p^2}$、$c=a+p$、$\varphi$ 为水平动量角。令
$$
      \mathcal I_Y f=(2\pi p)^{-1/2} f(c,m,\varphi)\,\xi_Y(0).
$$
这是从 $c>m$ 上测度 $d\rho_Y(m)\,dc/c\,d\varphi/(2\pi)$ 的二次空间到磁波空间的等距，因 $dc/c=dp/a$。给实时间 $t\ge0$ 定义
$$
      (\mathcal S_t f)(c,m,\varphi)=
         \mathbf1_{\{c>e^{2t}m\}} f(e^{-2t}c,m,\varphi).
$$
这是等距右移。对固定 $t$，若 $f$ 光滑、支在 $c>m$ 内部及 $c$ 的正紧段，关于 $m$ 为光滑偶延拓，则
$$
 \boxed{\qquad
       \|T_t^{(h)}\mathcal I_Y f-\mathcal I_Y\mathcal S_t f\|
                         \le C_{t,f}\sqrt h .
       \qquad}                                                     \tag{3}
$$
常数一致于实际切线。因而固定 $Y$ 时在整个磁波空间强收敛到所示右移。这里 $h$ 的变化按 $Y$ 的单位读成一族算子，无须把各 $X$ 的空间先验等同。

确实在磁谱上 $\mathbf J=-i a\nabla_{\mathbf P}$，号数由 $J_i u_t=i tP_i u_t$ 核对。于是
$$
      S\mathcal I_Y f
         = (2a\partial_p+a/p)\mathcal I_Y f
         =\mathcal I_Y(2c\partial_c f).
$$
乘子的导数恰消去 $a/p$。在 (1) 取 $\psi_s=\mathcal I_Y\mathcal S_s f$，全过程离开 $p=0$ 且共同紧支。$E_s=0$，$Q[\psi_s]$ 有统一固定上盖，因为它是共同有界 Schwartz 半范数的一组磁波，用 05 [磁波粗界 (3)](../../20261211-ising-c4-05/energy/packet.md)在单位推进参数即可。具体在 $p$ 离零处取 $m^2=a^2-p^2$ 延拓，能量频率和平面频率均有固定紧支。证 (3)。

对于只依赖 $c$ 的 $f$，这个右移的伴随作用正是[反向磁波 (4)](critical.md)中的 $D_t f$。正向时指示函数保留，故即使输入只读 $c$，也一般进入含独立 $m$ 的部分。该稿 (5) 计出的质量差对应于右移像缺少 $m<c\le e^{2t}m$ 的区带。

## 一段长度无界的平移

取 $g$ 光滑紧支于 $(0,\infty)$，$d(m^2)$ 取 05 [全纯质量窗](../../20261211-ising-c4-05/energy/holomorphic.md#质量窗)中的固定一枚，无额外预解分母。设
$$
       \psi_R=(2\pi p)^{-1/2}g(p/R)d(m^2)\,\xi_Y(0),\qquad R\ge1 .
$$
则对任意 $1\le R_0\le R_1$，
$$
 \boxed{\qquad
      \left\|T_{\frac12\log(R_1/R_0)}^{(h)}\psi_{R_0}
                       -\psi_{R_1}\right\|
                    \le C_{g,d}\big((hR_1)^{1/2}+R_0^{-2}\big).
       \qquad}                                                     \tag{4}
$$
这次的 $R$ 是 $Y$ 单位下的水平动量，换回 $X$ 单位要再除以 $h$。不要求 $R_1/R_0$ 有上盖。

确实取 $R=R_0 e^{2s}$，(1) 的误差向量为
$$
          E_s=(2\pi p)^{-1/2}
                  \frac{2(a-p)}R\,g'(p/R)d(m^2)\,\xi_Y(0).
$$
在支撑上 $a-p\le C m^2/R$，故 $\|E_s\|\le C R^{-2}$，由磁质量的滑动上盖及 $d$ 快降。还需
$$
                         Q[\psi_R]\le C_{g,d} R .                   \tag{5}
$$
在 05 [单磁角分解](../../20261211-ising-c4-05/energy/angle.md)的规范中，梯度 Fourier 像沿角的酉转动前为 $(2\pi p)^{-1/2} g(p/R) W_p d$，其中 $W_p$ 是质量空间到单点标记空间的等距，质量测度若按不同常数归一则同换等距。取正紧段 $I$ 覆盖 $g$ 的支撑。沿径向和角向分别求导，导数打在确定包络上的代价为 $C/R$。其余至多
$$
   C R\int_I\left[
     \|(\partial_p W_p d)|_{p=Rx}\|^2+
      \sum_j\frac{j^2}{(Rx)^2}\|\Pi_j W_{Rx}d\|^2
                     \right]dx .
$$
统一上盖分别用 05 [径向稳定 (5) 后的无分母窗](../../20261211-ising-c4-05/energy/radial.md)和[角频率二次矩 (1)](../../20261211-ising-c4-05/energy/holomorphic.md)，只用上盖、不用取极限。证 (5)。将两项沿时间积分，$\int R\,ds\le R_1/2$，$\int R^{-2}ds\le R_0^{-2}/4$，代入 (1) 得 (4)。

本式在 $hR_1\to0$ 且 $R_0\to\infty$ 时给无损传递。若 $hR_1$ 为固定正数，必须保留标记位置能量的作用，不能在该处直接说右移仍等距。
