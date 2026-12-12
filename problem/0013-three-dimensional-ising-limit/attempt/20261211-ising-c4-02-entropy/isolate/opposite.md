# 对易侧的一阶与任意实模时间的内外配对

ising-02（t17d），Lacia。沿用[偏心点 (1)–(5)](cap.md)、[两侧投影 (1)–(8)](tangent.md)、[真实一阶 (1)–(10)](derivative.md)、[两光坐标 (1)–(4)](mixed.md)的三维最近邻临界 Ising 模型、同一实际磁切线及增广网候选输入。所读 Git blob 为 abb81122、36e097d4、437c660e、ffc0bc0e。另参照 12 [实模时间轨道 (2)](../../20261212-ising-12-scale-flow/cone/orbit.md)的图权对换，Git blob 为 3c59628e。本稿只需标准实空间。撇号 $A'$ 表使用真空实空间的辛正交补，不要求它等于空间补区域所生成的实空间。

## 结论

取固定 $W$ 内两枚实光滑紧支时空磁窗的波 $\xi,\zeta$，也允许有限个实点的线性组合。写 $w=\mathcal J_W\zeta$ 为反向楔的波。令
$$
       \eta_\xi=\Delta_W^{1/4}\xi,\qquad
       \eta_\zeta=\Delta_W^{1/4}\zeta=\Delta_W^{-1/4}w,\qquad
       Q_+=Q,\quad Q_-=\mathsf T Q\mathsf T,
       \qquad U_A(s)=e^{isK_A}.
$$
$\mathsf T$ 是时间反射，$\mathcal J_W$ 在单磁波上实现 $(t,x,y)\mapsto(-t,-x,y)$。记
$$
 \begin{aligned}
      q(\zeta)&=\sum_{\pm}\|Q_\pm^{1/2}\eta_\zeta\|^2,\\
      G_A(s)&=\langle\Delta_A^{-1/4}w,\ U_A(s)\Delta_A^{1/4}\xi\rangle .
 \end{aligned}
$$
点窗时均取小窗极限。光滑窗时 $G_A(s)=\langle w,U_A(s)\xi\rangle$。对 $c\downarrow0$ 有
$$
 \boxed{\begin{aligned}
     \|\Delta_{D_c}^{-1/4}w\|^2
                    &=\|\eta_\zeta\|^2-2c q(\zeta)+o(c),\\
     \|\Delta_{D_c}^{-1/4}w-\Delta_{D_c}^{1/4}\zeta\|^2&=o(c).
 \end{aligned}}                                                     \tag{1}
$$
实模时间的一阶叠加有如下共同上盖，误差函数可依赖所用磁窗及切线，
$$
 \boxed{\quad
   |G_{D_c}(s)-G_{W_c^+}(s)-G_{W_c^-}(s)+G_W(s)|
                   \le c\,\epsilon(c)\,|\sinh(s/2)|,
            \qquad s\in\mathbb R,\quad \epsilon(c)\to0 .
           \quad}                                                   \tag{2}
$$
明确的两侧读数为
$$
    G_{W_c^\pm}(s)
       =\langle e^{-c Q_\pm}\eta_\zeta,\,
                         U_W(s)e^{c Q_\pm}\eta_\xi\rangle .           \tag{3}
$$
故在任何固定实紧段
$$
 \boxed{\quad
   \frac{G_{D_c}(s)-G_W(s)}{c}
       \ \longrightarrow\
       \sum_{\pm}(e^{\pm s}-1)
                         \langle\eta_\zeta,Q_\pm U_W(s)\eta_\xi\rangle .
           \quad}                                                   \tag{4}
$$
右边在尖点情形由两光坐标稿 (1) 中前两行读取，第二个点先按楔推进换成 $g_s p$，各行的一阶系数分别除二即可。特别有两个可独立变化的线段参数。未把 (4) 当成沿曲率的强算子导数。

## 外侧平方

写 $V_+(c)=e^{icQ_+},\ V_-(c)=e^{-icQ_-}$。偏心点稿 (3) 给
$$
       \Delta_{W_c^\pm}^{1/4}\xi=V_\pm(c)e^{cQ_\pm}\eta_\xi,\qquad
       \Delta_{W_c^\pm}^{-1/4}w=V_\pm(c)e^{-cQ_\pm}\eta_\zeta .
                                                                    \tag{5}
$$
第一式正向由该稿反解，反向用时间反射。第二式可从 $\Delta_{W_c^\pm}^{-1/4}=V_\pm(c)\Delta_W^{-1/4}V_\pm(c)^*$ 直接在下半带移线，此时内因子为收缩。用 $U_{W_c^\pm}=V_\pm(c)U_W V_\pm(c)^*$ 就得 (3)。

采用两侧投影稿的 $\Pi_A(\lambda)$ 和三个差投影 $A_{0,c},A_{+,c},A_{-,c}$，简写 $v_z=(z,0)$。记
$$
     d\varpi_+=\frac{d\lambda}{\pi\lambda^{3/2}},\qquad
     d\varpi_-=\frac{d\lambda}{\pi\sqrt\lambda}.
$$
对 $A=D_c,W_c^\pm$ 有
$$
  \int\|(\Pi_W-\Pi_A)v_w\|^2\,d\varpi_-
                      =\|\Delta_W^{-1/4}w\|^2-\|\Delta_A^{-1/4}w\|^2.
                                                                    \tag{6}
$$
这是 $x^{-1/2}=\int(1+\lambda x)^{-1}\,d\varpi_-$。对尖点，第二项的强极限由第一项的强去窗和图序直接得到，对窗差使用同一上盖即可。$w$ 与 $\zeta$ 在对应两侧的中线内积不变且等于 $\|\eta_\zeta\|^2$。故
$$
   \|\Delta_{D_c}^{-1/4}w\|^2
          \ge 2\|\eta_\zeta\|^2-\|\Delta_{D_c}^{1/4}\zeta\|^2
          =\|\eta_\zeta\|^2-2c q(\zeta)+o(c).                      \tag{7}
$$
这已给 (6) 在 $A=D_c$ 时的 $O(c)$。

要取另一侧，在两侧投影稿 (3) 换成 $v_w$，用 $d\varpi_-$ 积分。该稿 (5)–(8) 的逐 $\lambda$ 论证适用于光滑反向楔磁窗 $w$，因为 $x=\log b$ 实轴上的图估计对两侧相同。积分时将 $x$ 移到 $x-i\pi/2$。下带相位的衰减来自反向楔的 $u>0>v$。于是
$$
   \widehat{(e^{x/2}\Delta_W^{-1/4}w)}(\omega)
                    =e^{\pi\omega/2+i\pi/4}\widehat w(\omega+i/2).
$$
该稿 (7) 的右边对 $d\varpi_-=2e^{\pi\omega}d\omega$ 的积分恰为 $2\|\sqrt Q\,\eta_\zeta\|^2$。这与正侧 (6) 除以 $c$ 的极限相同，由 (5)。反侧用时间反射。两份密度仍在一次范数下收敛，交叉项的绝对值积分为 $o(c)$。点极限则由
$$
        c^{-1}(1-e^{-2cQ_\pm})\le 2Q_\pm
$$
及任一固定小 $c_0>0$ 时的 $e^{c_0 Q_\pm}\eta_\zeta$ 强去窗统一控制。得 (7) 的反向一阶，即 (1)。这里也可由 (6) 和对易侧的包含直接核对单侧符号，随 $c$ 增加外侧平方减小。

## 两种幂权合成实模时间

置 $B_c=A_{0,c}-A_{+,c}-A_{-,c}$。两光坐标稿 (4) 后的投影差及两侧投影稿的点极限给
$$
               \int\|B_c v_\xi\|^2\,d\varpi_+=o(c).
$$
对点的理解始终是三份差投影作用后取极限。三者的像都在 $A_{0,c}$ 像内，故由 (6)–(7) 和 Cauchy，
$$
     \int_0^\infty
        |\langle v_w,B_c v_\xi\rangle|
                        \frac{d\lambda}{\pi\lambda}=o(c).          \tag{8}
$$
被积的内积对点窗用 $\langle A_{0,c}v_w,B_c v_\xi\rangle$ 定义。这里两向量都用图的**第一槽**。第二槽的对角块以 $1/\lambda$ 读，不能在不改幂权的前提下换槽。

对光滑实窗，任意 $A=D_c,W_c^\pm,W$ 在混合内积中有
$$
 \begin{aligned}
 \langle w,(\Delta_A^z-1)\xi\rangle
      &=\frac{\sin\pi z}{\pi}\int_0^\infty
          \langle w,((1+\lambda)^{-1}-R_A(\lambda))\xi\rangle
                                   \lambda^{-1-z}\,d\lambda,
 \qquad |\Re z|<1/2 .
 \end{aligned}
$$
在 $\lambda\downarrow0$ 用 $\xi\in\operatorname{Dom}\sqrt{\Delta_A}$，在 $\lambda\uparrow\infty$ 用 $w\in\operatorname{Dom}\Delta_A^{-1/2}$，两端的标量差分别为 $O(\sqrt\lambda),O(1/\sqrt\lambda)$。正小实 $z$ 由谱演算和 Beta 积分，余下用全纯延拓。取 $z=-is/(2\pi)$，把各项按 (2) 组合即得 (8) 控制的积分，且 $|\sin\pi z|=|\sinh(s/2)|$。对点窗先以光滑实窗取得公式，再由 (6) 和内侧图差收敛通过积分，左边以中线两份波配对。由 (3) 求导得 (4)。特别地，(8) 还能控制 $s$ 在零点的差商误差，未把任意阶高导数放进绝对值积分。

式 (2) 是对精确截锥读数的比较，给出了包括 $|s|\le2\log(1/c)$ 在内的共同趋零差。此增长区间上不能未经估计把 (3) 也换成固定参数的一阶式。仍未从 (4) 导出 $P_X$ 的反向符号。
