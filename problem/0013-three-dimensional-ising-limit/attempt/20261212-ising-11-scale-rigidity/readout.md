# 一枚固定标量读出预解压力

Lacia，ising-11。采用题定三维最近邻临界 Ising 自由态的每枚实际磁切线及增广网，$K_X(1)=1$。用[推进频率 (1)–(5)](fiber.md)、[08 磁预解 (1)–(2)][magnet]、[02 原格回归 (1)][balance] 和各自候选上游。只在最后的换元选择中用后两稿，先固定任意一条实际切线。以下无须在质量零端取导数，也不要求任何角截断。

## 检验

约定 $\langle\ ,\ \rangle$ 第二槽线性。两根相反光荷为 $A=Q_n$ 和 $B=Q_{-n}$，$C$ 是 [推进频率 (3)](fiber.md) 的 $C_1(1)$，即 $\Pi[A^i,B^i]\Pi$ 的推进频率一处的连续代表。取任意固定 $\psi\in C_c^\infty(-1,1)$，$\int|\psi|^2=1$。令
$$
 \begin{gathered}
     f(m)=(1+m^2)^{-1},\quad F=f^2,\quad N=(k^2+m^2)/4,\qquad
     y_j=e^{\pi j/2},\quad K_j=y_j^{1/5},\\
     v_j^\pm(k,m)=e^{-iy_j k}\psi(k-K_j)N^{\pm i/2}F(m).
 \end{gathered}
$$
这是推进纤维 $L^2(dk\,d\rho_X(m))$ 中的普通磁测试，不归一。前几个 $K_j\le2$ 的项可略去。则
$$
 \boxed{\qquad
     \lim_{j\to\infty} K_j^4 y_j^2
                     \Im\langle v_j^+,C v_j^-\rangle
         =2\left(\int|f'|^2d\rho_X-\|\Lambda Jf\|^2\right)
         =j_X(1,1).
     \qquad}                                                        \tag{1}
$$
因此在保留上游前提下，完整 C 等价于**每条实际切线**上 (1) 左边的下极限非正。这里所有实参数、两个测试的形状、横移和横动量的同一列都可预先固定。若 C 失败，在 [02 回归稿][balance] 的非固定部分不变 Radon 测度下，将极限除以 $8\int f^3d\rho_X$ 再积分，得严格正且有限的数。没有在取极限之前对可能无限的测度使用支配收敛。

## 质量大端的图

设 $\delta_+=\beta-1/2<1/4$。对每个 $D\ge1$，支于 $[D/2,2D]$ 的光滑质量窗 $g_D$ 满足
$$
     |\partial_m^l g_D(m)|\le C_l D^{-l}
$$
时有
$$
       \|\Lambda^n Jg_D\|\le C_n' D^{\delta_+-n},\qquad n=0,1,\ldots .
                                                                    \tag{2}
$$
在 $m/D$ 上作偶延拓后余弦原像具有共同 Schwartz 半范数。先取时间支撑 $|t|\le 2$ 的分片，再取 $|t|\asymp2^l$ 的分片。各片换回原质量时普通范数至多 $C_B 2^{-Bl}D^{\delta_+}$，由[磁谱 (1)][scalar]及任意次时间分部积分。真长度上端至多 $C2^l/D$，由[余弦支撑 (2)][scalar]。按任意固定 $n$ 求和得 (2)。只需有限多个导数上盖。靠零的一块用光滑偶延拓的共同半范数，取 $D=1$ 即可。

因 $\delta_+<1$，有界符号 $g(m)$ 在 $m\ge1$ 的各二幂段满足上述条件、且零端光滑偶时，$\Lambda Jg$ 可按光滑分片绝对求和，即使 $Jg$ 不是普通向量。定义与分片无关，按任意两套单位分解的共同细分即可。还有
$$
                             \Lambda J1=0                            \tag{3}
$$
按此义成立。确实 $e^{-\epsilon m^2}$ 以统一的各阶符号上盖趋于一，可按 (2) 取极限，左边趋零由[热窗界 (3)][scalar]。本文只在这种分片极限中对常数列使用一次长度。

## 两个上端一起放大

在 [推进频率 (3)](fiber.md) 取 $t=p=1$，于是 $\alpha=i,\lambda=0,\mu=-i$。两槽的 $N$ 相位正好消去。记 $T(g,g)=\|\Lambda Jg\|^2$。在 $k\ge1$ 定义
$$
    l_k(m)=\log(1+m^2/k^2),\qquad
    B_k=2T(F,F)-T(e^{il_k}F,e^{il_k}F)-T(e^{-il_k}F,e^{-il_k}F)
                  +8\int\frac{m^2 F^2}{(k^2+m^2)^2}\,d\rho_X .
$$
由该稿 (4)，
$$
       y_j^2\Im\langle v_j^+,C v_j^-\rangle
                      =\int|\psi(k-K_j)|^2 B_k\,dk+O(y_j^{-1}).
                                                                    \tag{4}
$$
确实 $y_j^{4i}=1$，$(\lambda,\mu)$ 两份的长度项各自读实二次型。固定的 $k$ 正幂或内部质量幂不必从相位中移到测试上。$N^{i\theta}$ 的 $k$ 导数与 $D$ 档的缩放质量导数在 $k\ge1$ 时一致可控，$F$ 又使每档多付 $O(D^{-4})$ 的小因子。由 (2)，用于两次 $L^i$ 展开的单磁输入在三阶长度与横坐标图都一致有界，含左槽伴随。故 (4) 的余项对 $K_j$ 一致。外窗的每个导数的界与宽度也固定。先取质量光滑截断，再按上述图界去掉，因而上游的紧质量计算适用。$K_j^4/y_j\to0$，放大余项仍趋零。

置 $u=m^2$。当 $k\to\infty$，
$$
 \begin{aligned}
    k^2\Lambda J[(e^{\pm i l_k}-1)F]&\to \pm i\Lambda J[uF],\\
    k^4\Lambda J[(e^{i l_k}+e^{-i l_k}-2)F]&\to-\Lambda J[u^2F].
 \end{aligned}                                                       \tag{5}
$$
两式均为普通内部范数收敛。在 $m\asymp D\le k$ 上，用 $l_k=O(D^2/k^2)$ 及相同的缩放导数界；在 $D>k$ 上用指数的模一和缩放导数上盖。于是第一行的符号在每档有 $O(D^{-2})$，第二行有 $O(1)$，包括任意指定的有限个缩放导数。由 (2) 可以逐档取极限。第二行的极限允许用 (3)。

展开 $B_k$ 的两个平方，用 (5)，得到
$$
  \lim_{k\to\infty} k^4B_k
       =2\Re T(F,u^2 F)-2T(uF,uF)+8\int m^2F^2\,d\rho_X .
$$
这里混合 $T$ 取相应极化。因 $uF=f-F,\ u^2F=1-2f+F$，前两项合成 $-2\|\Lambda J f\|^2$，最后一项为 $2\int |f'|^2 d\rho_X$。在外窗上 $K_j/k\to1$ 一致，代回 (4) 得 (1)。由 [08 磁预解 (1) 后的选择][magnet] 及固定点的反向，得到所称全律判别。

本页已手核两槽相位、正负号、两种横向放大速度和质量大端截断。这个极限的符号仍待真实网的输入。特别 $C$ 的普通算子范数至多二只给远大于所需阶的上盖。

[magnet]: ../20261211-ising-c4-08-even-spectrum/cluster/magnet.md
[balance]: ../20261211-ising-c4-02-entropy/front/balance.md
[scalar]: ../20261211-conformal-locality/light/scalar.md
