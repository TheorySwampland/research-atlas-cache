# 固定片预测的系数沿小片极限精确给出迹积分

**条件定理。** 固定任一实际归一磁切线 $X$，采用[小窗投影 (1)–(5)](palm.md)、[共同首项 (1)–(6)](asymptotic.md)、05 [单点势 (1)–(4)](../../20261211-ising-c4-05/energy/potential.md)、[平方标定 (1)](../../20261211-ising-c4-05/energy/square.md)、[镜奇翻号偶消去 (3)–(4)](../../20261211-ising-c4-05/energy/cancellation.md)、t16w [迹判据](../../20261211-conformal-locality/stress/trace.md)及它们的候选前提。沿用上述记号。令
$$
   b_X(r)=\langle\Theta(0)\Theta(r e_3)\rangle_X,\qquad
   J_X(t)=\frac{\pi}{3}\int_t^\infty (r-t)^3 r b_X(r)\,dr .
$$
$b_X$ 为分离体应力迹的二点，$0\le b_X(r)\le Cr^{-6}$。$J_X(t)=\langle Q(u),Q(v)\rangle_{\mathcal H_*}$，$u,v>0,\ u+v=t$，由 05 单点势。$\mathsf P_s$ 简记 $\mathsf P_{S_s}$。

## 结论

对 $0<s\le t$，
$$
 \boxed{\begin{aligned}
      \|\mathsf P_s Q(t)\|_{\mathcal H_*}
          &\le C t^{-1/2}(s/t)^{2\alpha-1/2},\\
      |\langle C_X(s),Q(t)\rangle-J_X(t)|
          &\le C t^{-1}(s/t)^{2\alpha-1}.
 \end{aligned}}                                                     \tag{1}
$$
其中 $\alpha>1/2$ 是磁滑动下幂。取 $s\downarrow0$ 有
$$
 \boxed{\qquad
       \lim_{s\downarrow0} L_X(s)
              =\frac{4\pi}{3}\int_0^\infty r^4 b_X(r)\,dr
                          \quad\text{于 }[0,\infty] .
 \qquad}                                                           \tag{2}
$$
特别地，对任何非零复 Schwartz 窗 $f$，
$$
 \boxed{\quad
     \lim_{s\downarrow0}\lim_{h\downarrow0}
       \frac{\operatorname{dist}_{L^2(\pi)}
                 (V(f_h),L^2(\xi_{S_s}))^2}
            {h g_X(h)^2\,\mathcal L_{X_{[h]}}(f)}
         =\frac{4\pi}{3}\int_0^\infty r^4 b_X(r)\,dr .
 \quad}                                                            \tag{3}
$$
将 $V$ 换为非线性余量 $N$ 相同。分子平方，分母取二次型，不再开平方。先缩窗，后缩所给面片。式 (2) 右边为零当且仅当该切线有尺度律。这个等价使用迹判据；也可用[共同首项](asymptotic.md)与 t16y 固定片下盖。未证明题设模型中该积分必为零。

## 投影与有限宽磁端

设 $F$ 有界、紧支在正高度。写
$$
     Z_r=\sqrt{d(r)}\,\Gamma_\xi(A_r^0,A_1^0),\qquad
           d(r)=e_1/E_\pi[\Gamma_\xi(A_r^0,A_1^0)^2] .
$$
注意这里 $r$ 是磁端的有限宽度。由 03 点标记 (1)、(3)，对任何 $a\in\mathcal B_\circ$，
$$
       \|a Z_r\|_2\to\|a\|_{\mathcal H_*},\qquad
       \|\sqrt{d(r)}\,\Gamma_\xi(A_r^0,F)-(D_0F)Z_r\|_2\to0 .
$$
还有 $\|P_{S_s}(a Z_r)-(\mathsf P_s a)Z_r\|_2\to0$。证明同[小窗投影 (3)–(5)](palm.md)，现只用一个位置。对固定 $\delta\ll s\wedge1$，先把 $Z_r$ 换成 $c_\delta\sqrt{d(r)}\,\Gamma_\xi(A_r^0,A_\delta^0)$，误差 $o_\delta(1)$，用比值一致收敛和 $\|Z_r\|_2^2=e_1$。两份共用 $S_s$ 的记录中，后一协方差的相对变化为 $O((\delta/s)^p)$，统一于充分小的 $r$，且 $c_\delta$ 的两份比值有共同上盖。作条件平均后先送 $r$ 再送 $\delta$ 为零即得。特别地有
$$
       \|\mathsf P_s v_0(F)\|_{\mathcal H_*}
           =\lim_{r\downarrow0}\sqrt{d(r)}
                            \|P_{S_s}\Gamma_\xi(A_r^0,F)\|_2 .      \tag{4}
$$
这给 $\mathsf P_s$ 一项与一次标记小窗不同的计算方法。

## 镜奇增益

先取 $F$ 是以 $(x,1)$ 为心、半径 $1/8$ 的有界翻号偶小壳读数，$s$ 充分小。因条件协方差翻号奇，(4) 的原面范数可只与所有 $S_s$ 内翻号奇单位二次向量 $U$ 配对。对 $r\ll s$，
$$
  E[U\Gamma_\xi(A_r^0,F)]=E[U(A_r^0-\vartheta A_r^0)F],
$$
$\vartheta$ 是面反射。按 05 镜奇消去 (3)–(4)，有
$$
 |E[U\Gamma_\xi(A_r^0,F)]|
        \le C\|F\|_\infty (r/s)^{3/2}
                \big(s/(1+|x|)\big)^{1+2\alpha}
                           (1+|x|)^{-p} .                          \tag{5}
$$
确实近端在半宽 $2s$ 的三维整盒壁上投影后，一次范数至多 $C(r/s)^{3/2}$。该投影为镜奇、翻号偶，给出中间因子。远端在 $|x|\gg1$ 时使用同稿双端版本给末项。$|x|$ 有界时不需远端额外因子。乘 $\sqrt{d(r)}\lesssim r^{-3/2}$，得到 $s^{2\alpha-1/2}$，所余水平上盖可积。

取 $F=\Theta(x,1)$ 的分离小壳代表，按翻号取偶部，不改变正距配对。由 (4)–(5)，再用 05 单点势给出的 $\|v_0(\Theta(x,1))\|\le C(1+|x|)^{-3}$，对任何 $v>0$ 得
$$
 \left\|\mathsf P_s\int v_0(\Theta(x,v))\,d^2x\right\|
           \le C v^{-5/2}\min(1,(s/v)^{2\alpha-1/2}) .             \tag{6}
$$
这里 (4) 的片投影在长度换元时成为半宽 $s/v$ 的相应片投影。单点能量给 $v^{-3/2}$，应力迹给 $v^{-3}$，面积给 $v^2$。确切地说，作用在 $v_0(F)$ 上的长度换元保持 (4) 的范数关系，因为 $d_X(r)/d_{X_{[v]}}(r/v)$ 在 $r\to0$ 时趋于 $v^{-3}$。此比值可直接用同一枚非零正高度磁参考的平方标定及 $e_z$ 的长度换元确定。片内二次范数的缩放完全一样。单点势中
$Q(t)=\int_t^\infty (v-t)\int v_0(\Theta(x,v))\,d^2x\,dv$，
用 (6) 绝对积分即得 (1) 第一行。这里先用体迹再作面积积分，避免在 (5) 直接对 $T_{33}$ 乘无界二次权。

## 在原点保留一次配对极限

由[共同首项 (2)](asymptotic.md)和 $\|Q(u)\|^2=J_X(2u)\le C/u$，全部 $u>0$ 及 $\sigma>0$ 都有
$$
                 \|(1-\mathsf P_\sigma)Q(u)\|\le C\sigma^{-1/2}.
                                                                    \tag{7}
$$
令 $s_j=2^{-j}s$，$\mathsf E_j=\mathsf P_{s_j}-\mathsf P_{s_{j+1}}$。各项是互相正交的投影，按 (1) 第一行 $\mathsf P_{s_j} Q(t)\to0$。因此
$$
 \begin{aligned}
 |\langle\mathsf P_s Q(u), Q(t)\rangle|
    &\le\sum_{j\ge0}\|(1-\mathsf P_{s_{j+1}})Q(u)\|\,
                                         \|\mathsf P_{s_j}Q(t)\|\\
    &\le C\sum_{j\ge0}s_j^{-1/2}
                  t^{-1/2}(s_j/t)^{2\alpha-1/2}
      \le C t^{-1}(s/t)^{2\alpha-1}.
 \end{aligned}
$$
严格的 $\alpha>1/2$ 在最后一和中不可去掉。$u\downarrow0$ 时，完整配对趋于 $J_X(t)$，补投影部分强趋于 $C_X(s)$。这即 (1) 第二行。特别得到定量下盖
$$
 \tfrac12\sqrt{L_X(s)}\,\sqrt{J_X(2t)}
        \ \ge\ J_X(t)-C t^{-1}(s/t)^{2\alpha-1}.                   \tag{8}
$$

最后取 $s\downarrow0$。$L_X(s)$ 单调有广义极限。因 $J_X(2t)\le J_X(t)$，由 (8) 得极限至少为 $4J_X(t)$，任意 $t>0$。令 $t\downarrow0$ 按单调收敛即得 (2) 的下界。若 $J_X(0+)<\infty$，则 $Q(t)$ 由 Gram 核在 $\mathcal H_*$ 中强收敛，极限范数平方为 $J_X(0+)$。用 (1) 第一行的极限或仅用投影压缩，即给匹配上界。无穷时已由下界结束。合用[共同首项 (1)](asymptotic.md)得 (3)。
