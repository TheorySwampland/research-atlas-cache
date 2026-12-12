# 两个磁点附近的扣除与轨道局部上盖

ising-10（t17r）内部稿。沿用[两余项比较](comparison.md)的单切线规范。采用 t16w 的[点迹球壳 (1)–(2)](../../20261211-conformal-locality/escape/height/shell.md)、[单磁剪切与迹投影 (1)–(3)](../../20261211-conformal-locality/escape/height/flux.md)、[分离 Ward](../../20261211-conformal-locality/stress/contact.md#接触公式)，05 的[近腿扣除 (4)–(7)](../../20261211-ising-c4-05/energy/balance.md)及 02 的[实中点上盖 (1)](../../20261211-ising-c4-02-entropy/glide/real.md)与各稿所列候选输入。这里不需要 02 的端点平衡。

写 $v(X)^2=\langle\Theta(0)\Theta(e_1)\rangle_X$，$\sigma_s$ 为长度乘 $e^s$。对任意充分小的 $\eta>0$，记 $E_F(X)=\int e^{-\eta|s|}F(\sigma_s X)ds$。有
$$
    \boxed{\qquad E_G(X)\asymp_\eta E_{\mathcal R}(X)
                         \le C_\eta E_v(X),\qquad
                   |\dot d(X)|\le C_\eta E_v(X). \qquad}           \tag{1}
$$
$G$、$\mathcal R$ 是[两份严格余项 (1a)](comparison.md#比较及斜率费用)，$d=\nu-1/2$ 采用线段中点的定标。特别地，不需要任何一端存在固定极限，$|I(X)|^2$ 就有 $C_\eta E_v(X)$ 上盖。这里没有证明 $|I(X)|$ 自身的同一上盖。

## 分离球面

令 $a=0,b=re_1$，
$$
    c_X(z)=\mathcal L_X(\Theta(z)X(0)),\qquad
    D_2(r)=-r K_X'(r)/(2K_X(r)).
$$
取 t16w 单磁剪切稿的 $H(r)$，即 $-4\pi r^3$ 乘 $\mathcal L_X(T_{11}(re_1)X(0))$。$\mathcal L_X$ 用[远端单磁荷](../../20261211-tangent-uniqueness/transport/charge.md)。此处 $H$ 与 Gaussian 稿的热核函数分开。则
$$
   \boxed{\quad
   2(H(r)-D_2(r))
     =\int_{\mathbb R^3}\left[
       \frac{\langle\Theta(z)X(a)X(b)\rangle}{K_X(r)}
          -\sum_{y=a,b}\mathbf1_{|z-y|<r}\,c_X(z-y)\right]d^3z .
      \quad}                                                       \tag{2}
$$
方括号整体绝对可积。两个半径 $r$ 的扣除球可以重叠。

先取 $r=1$。按[近腿扣除](../../20261211-ising-c4-05/energy/balance.md#以最近邻距离为起点)的行列式估计，在 $z$ 距最近一腿 $l\ll1$ 时，该腿的伙伴置于一、二、四等轴距，逐次相减并令轴距趋于无穷。余项至多为 $C l^{-3+\zeta} w_X(c l)$，$w_X$ 是点迹外投影的无量纲二次范数，$c>0$ 为固定小常数，$\zeta>0$ 为奇秩一余量。确实该稿在伙伴轴距 $L$ 的两项差上盖为 $C l^{-3}(l/L)^\zeta$ 乘迹壳的无量纲上盖。按球面强核，用半径更小固定倍的 $w_X$ 给该上盖，见[局部探针归一](../../20261211-conformal-locality/escape/height/flux.md#局部探针的归一)。极限的识别只用远荷。另一腿的扣除在这个小球内至多为固定尺度的壳上盖。两腿均远时，翻号偶混合给 $C |z|^{-3-2\alpha} w_X(c|z|)$。在其余紧区用固定尺度壳。这些估计、[球壳比较 (2)](../../20261211-conformal-locality/escape/height/shell.md)及 $v(\sigma_s X)e^{-3s}$ 不增，给方括号的绝对积分上盖 $C_\eta E_v(X)$，只须 $\eta<\min(\zeta,2\alpha)$。按长度换元也给任意 $r$ 的版本。

取速度在大球内为 $z$，但在每个小球 $|z-y|<\epsilon$ 内换成常数 $y$。先作光滑过渡，速度在两枚磁点附近恒定，故[平移 Ward (3)](../../20261211-conformal-locality/stress/contact.md#接触公式)除以 $K_X(r)$ 后右边为 $-2D_2(r)$。大球外用径向截断，分离应力的翻号偶混合使边界项消失。固定 $\epsilon$ 放开薄过渡层，左边是两小球以外的分离迹积分加上每个小球面处
$$
         \int_{|z-y|=\epsilon}
                 \epsilon n_i n_j\frac{\langle T_{ij}(z)X(a)X(b)\rangle}
                                        {K_X(r)}\,dS(z) .
$$
法向 $n$ 向球外，因向外从常数恢复到 $z$，此项取正号。逐分量用上述相邻远伙伴相减的证明，普通应力壳付常数而无需 $w_X$，这两项各为 $-H(\epsilon)+O((\epsilon/r)^\zeta)$。又 $4\pi l^2 c_X(le_1)=-H'(l)$，每份在 $\epsilon<|z-y|<r$ 的扣除恰为 $H(\epsilon)-H(r)$。另一小球对这份扣除的影响趋零。合并即为 (2)。

## 由二点变化回到中点

由 (2) 及 $|\partial_s H(e^s)|\le C w_X(c e^s)$ 可得，任取充分小的 $\gamma>0$，
$$
       |D_2(e^s)-D_2(1)|
           \le C_\gamma e^{\gamma |s|}
                    \int e^{-\gamma |t|}v(\sigma_t X)\,dt .        \tag{3}
$$
确实两端各用一次 (2)，中段直接积分 $w_X$ 并用球壳比较。在[中点定标根](../../20261211-conformal-locality/escape/length/README.md#从磁二点确定比较参数)对轨道微分，固定参数下的比值只多乘 $2(D_2(1)-D_2(e^{-l}))$。用 (3)，核尾为 $O(e^{-(1-2\delta_+)l})$，给 (1) 的 $\dot d$ 估计，且可先选 $\gamma>\eta$ 再作。

最后由 02 的实中点上盖，$P(\sigma_sX)$ 在每个单位对数段的绝对积分至多为 $C_\gamma\int e^{-\gamma|t-s_0|}v(\sigma_t X)dt$，$s_0$ 取该段中点。确实用 $P(\sigma_s X)=P_X(e^s,1/2)/K_X(e^s)$，固定倍率归一后用该稿 (1)，其离散和与连续卷积按 $v(\sigma_tX)e^{-3t}$ 不增作比较。取 $\eta<\gamma<1/2$ 且足够小，按 $e^{-\eta|s|}$ 求和即有 $E_{|P|}+E_{|\dot d|}\le C_\eta E_v$。由 $\mathcal R=P-(A_K/4\pi)\dot d$ 及[两余项比较末节](comparison.md#热时积分)得 (1)。
