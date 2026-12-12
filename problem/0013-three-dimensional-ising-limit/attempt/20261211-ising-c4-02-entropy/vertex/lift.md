# 完整奇空间的负转移输出

Lacia，ising-max-02。逐条题定实际切线。沿用[低质量核 (1)–(5)](head.md)、t16w [物理反演 (1)–(3)][transport]、[迹波支撑 (3)][bridge]、[磁点剖面 (1)–(3)][point] 和[负转移 (1)][negative]的记号与候选条件。后四页 Git blob 依次为 3a0b879e327b、33e3d72580bc、848ace860b8c、d1bd4aa55cda。以下把输出取在所有重数与自旋上。仍只用 $s,l$ 固定正紧片，$s\to\infty$ 的全空间误差不能直接从这里取得。

## 代表

用 $2du\,dv-dy^2$、$2ab=k^2+M^2$，横位置为 $Y=i\partial_k$，$b$ 适配标架的外测度为 $db\,dk/(8\pi^2 b)$。输入为翻号偶的标量应力迹波
$$
           i_0(b,Y)S_e,\qquad S_e=J_\ell[\chi(eM)] ,
$$
$\chi$ 取迹波支撑稿的余弦窗，$J_\ell$ 为该稿的 $-M^{-2}\Theta_M$ 标号。输出用 $b',Y'$，相对于插入点 $y$ 记 $x=Y'-y,\ w=b'/b$，故矩阵元只需 $Y=y+wx$。取实测试 $\omega\in C_c^\infty((0,1)\times(0,\infty))$，用 $dw\,dx/w$ 读核。

存在普通奇内部向量 $P_X[\omega]$，它是在物理反演稿 (3) 中用任意奇内部测试 $v$ 代替 $J_X h$ 后，按 $\omega$ 积分的输出。具体把左边读成对 $v$ 线性的泛函 $\langle P_X[\omega],v\rangle$。有
$$
 \boxed{\begin{aligned}
   \|\mathbf1_{\Lambda>R}P_X[\omega]\|&\le C_\omega R^{-1/2}
                                                    &&(R\ge1),\\
      J_X^*P_X[\omega]&=\iint\omega(w,x)\sqrt w\,W_{s,l}\,\frac{dw}{w}dx ,
                          &s&=(1-w)/w,\qquad l=wx^2/4 .
 \end{aligned}}                                                       \tag{1}
$$
于是全空间低质量首项为
$$
 \boxed{\begin{aligned}
       c(P_X[\omega])
              &=\iint\omega(w,x)\sqrt w\,L(l,0)\,\frac{dw}{w}dx ,\\
    \|E_u(P_X[\omega]-c(P_X[\omega])\Phi)\|
              &\le C_\omega h(u) u^\eta\qquad (0<u\le1).
 \end{aligned}}                                                       \tag{2}
$$
所有常数对实际切线一致，只需固定支撑和有限阶测试半范数。$\eta$ 如 [2442d899 (1)](../glancing/uniform.md)。左式的 $c$ 由有限长度上的代表作普通级数延拓，第二式在扣去同一磁首项后控制所有非磁方向。

## 定义与上盖

先用正紧 $b$ 测试 $\gamma$，$\int\gamma(b)db/(4\pi b)=1$，插入点横向乘光滑紧支、积分一的 $\alpha(y)$。以联合测试
$$
       \gamma(b)\alpha(y)\omega(b'/b,Y'-y)
$$
并在 $Y$ 上乘光滑紧截断，在 $Y=y+wx$ 的所需范围为一。按小盒分割，使每盒中 $b'_{\max}<b_{\min}$ 且 $Y$ 与 $y$ 有正距。若需要可在 $(b,b',y,Y')$ 的支撑附近加一份细分，分别选 $Y$ 的截断。将联合测试展开成快降的光滑张量和，在每项的磁点处插入一份纵频窗，等于一于所需的 $b'-b$ 段且紧支于负轴。测试展开可在略大仍严格分离的矩形内作 Fourier 级数再乘截断。由负转移 (1)，对输入 $i_0(b,Y)v_0$，在 $b',Y'$ 上再与一枚普通标量窗配对后，奇内部输出的范数有上盖
$$
                 C_\omega\|(1+M)v_0\|.                              \tag{3}
$$
这里输入是偶，磁点翻号奇，故无真空输出。外部 $Y$ 导数由测试支付，$b,b'$ 各有正下界。$v_0=S_e$ 时标量性及适配标架中固定 $b$ 的零旋转、纵推进的协变，仍按物理反演稿 (3) 后得到相同的质心约束和 $db/(4\pi b)$ 因子。此两群在该标架不引入静止自旋相位，故允许所有内部 $v$，先取质量有界，再用 (3)。可见定义不依赖辅助外窗。$e$ 足够小后再改变 $e$，两份输入之差支在 $\Lambda\le C\max(e,e')$。按物理反演稿的剖面分离证明消失，这一步同样不限制自旋。对 $v=J_X h$ 用反演公式，余弦变换测试在磁空间稠密，得到 (1) 次式。

若 $v_0$ 在 $\Lambda\le r$，上述输出支在
$$
                          \Lambda\le C_\omega(1+r).                  \tag{4}
$$
这里常数只依赖所取外部盒。确实取非负光滑有界 $g_n(z)$，在插入点横盒上为零，$g_n(z)\le C(1+z^2)$，递增至一份在外侧等于 $z^2$ 的函数。按磁点剖面共轭，$b\mu(g_n(Y+\cdot))$ 在两端有相同谱值。严格地说，输入上该谱上端为 $C(1+r^2)$，以一枚光滑紧窗 $f$ 等于一于此区间、支撑至 $2C(1+r^2)$，则 $f(H_{g_n})$ 可从输入移到输出。固定 $n$ 时移项先对能量半阶图测试，经 Fourier 变换，图费用只随相位参数多项式增长。由普通输出及图稠密性得谱支撑，毋须锐投影保图。送 $n\to\infty$，用 $b'$ 正下界及 $\mu((Y'+\cdot)^2)=Y'^2+\Lambda^2$ 即得 (4)。张量展开不改变盒上端。

固定充分小的一枚 $e$。按迹波支撑 (3)，$S_e=\sum_{j\ge0}(S_{2^je}-S_{2^{j+1}e})$ 在质量一阶图收敛。$r=2^j e\ge1$ 时每份差支在 $\Lambda\le C r$，一阶图范数至多 $C r^{-1/2}$，由质量测度线性上盖与窗迅降。由 (3)–(4) 即得 (1) 首式。逐片用全自旋首项 (1)，当 $ru>1$ 时直接用普通上盖和代表上盖，也给低质量误差
$$
              C_\omega r^{-1/2}(ru)^\eta h(u)/h(1/r).
$$
因 $\delta_++\eta<1/2$，可在 $r\ge1$ 求和。有限个小片用固定长度带。得到 (2) 次式。最后压回磁槽按[低质量核 (2)](head.md)在固定正紧 $s,l$ 下识别唯一系数，证 (2) 首式。

## 等号的范围

故 $A_X$ 为常数当且仅当所有这类完整奇输出落在 $c$ 的核。若其中一份 $c(P)$ 非零，$E_u$ 读数至少有 $h(u)$ 的量级，且首项只在磁质量行。没有将 $c(P)=0$ 当成 $P=0$。物理反演稿用于尺度选择的强条件是 $J_X^*P=0$ 对所有测试成立，需完整磁质量段。

[transport]: ../../20261211-conformal-locality/marginal/transport.md
[bridge]: ../../20261211-conformal-locality/shellflux/bridge.md
[point]: ../../20261211-conformal-locality/shellflux/point.md
[negative]: ../../20261211-conformal-locality/marginal/negative.md
