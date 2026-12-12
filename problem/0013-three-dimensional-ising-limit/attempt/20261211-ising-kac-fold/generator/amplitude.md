# 单腿体迹的预测振幅与小窗全范数

**条件定理。** 采用[上平面平方和 (1)–(5)](bessel.md)、[小窗投影 (1)](palm.md)、[小片极限 (1)–(8)](limit.md)，t16y [体应力迹表示 (1)–(7)](../../20261211-scale-rigidity/traceprobe/bulk.md)、05 [单点势 (1)–(4)](../../20261211-ising-c4-05/energy/potential.md)和所引候选输入。对一条实际归一切线 $X$，写 $b(r)=\langle\Theta(0)\Theta(r e_3)\rangle_X$，
$$
    k(s)=2\pi\int_s^\infty r b(r)\,dr,\qquad
                     a(s)=s^2\sqrt{k(s)}\le C.
$$
与 t16y 用于局部壳上确界的 $a_X$ 区分。本页只用投到一张整面后的二次范数。记 t16y 的单腿体迹为
$$
     Y_s(f)=-2s^2\int f(y)D_y
                   \left[\int\Theta(z,s)\,d^2z\right]Q_1(dy).
$$
$Q_1$ 为一次标记，$D_y$ 为其移动参考相对梯度，水平无穷权按 t16y 截断。给定 $f$ 光滑紧支，允许复窗，写 $f_h(x)=h^{-2}f(x/h)$。

## 结论

在任意 $s,h>0$，
$$
  \boxed{\qquad
        \|Y_s(f_h)\|_2\le C_f a(s)
        \begin{cases}
                 \sqrt{h/s}\,g(h),& h\le s,\\
                 g(s),&h>s .
        \end{cases}
  \qquad}                                                         \tag{1}
$$
若附加小高度可积性
$$
                       \int_0^1 a(s)g(s)\,\frac{ds}s<\infty ,       \tag{2}
$$
则有同一个实数 $\Delta_*$ 使每枚上述窗均满足
$$
         (V-\Delta_*\xi)(f)=\int_0^\infty Y_s(f)\frac{ds}s
                     \quad\text{于 }L^2(\pi)\text{ 绝对收敛},
                                                                    \tag{3}
$$
且每个非零窗都有
$$
 \boxed{\qquad
       \lim_{h\downarrow0}
          \frac{\|(V-\Delta_*\xi)(f_h)\|_2^2}
               {h g(h)^2\,\mathcal L_{X_{[h]}}(f)}
              =\frac{4\pi}{3}\int_0^\infty r^4 b(r)\,dr<\infty .
 \qquad}                                                          \tag{4}
$$
此式的分子没有取面片外投影。(2) 的一个充分条件是 $\int_0^1 r^{5-2\beta-\epsilon}b(r)\,dr<\infty$ 对某个 $\epsilon>0$，用 $g(s)\lesssim s^{-\beta}$ 和 Cauchy 即可，$\epsilon$ 可先缩小。此处**尚无** (2) 或其充分条件在每条切线上成立的证明。只假设 $\int r^4 b(r)\,dr<\infty$ 时，(1) 第二档不能直接保证可积。

## 同一高平面的多处测试

先取 $s=1$。令 $\chi$ 是支在 $[-3,3]^2$ 内、在 $[-2,2]^2$ 恒一的光滑窗，$R\gg1$，
$$
         F_R=\int \chi(z/R)\Theta(z,1)\,d^2z .
$$
用半径 $1/8$ 分离小壳的有界代表，$\eta$ 为高度 $1/2$ 的磁面。给出 $\eta$ 后两侧独立，故
$$
 \begin{aligned}
     \|E[F_R\mid\eta]\|_2^2
          &=\iint\chi(y/R)\chi(z/R)
                    b\big(\sqrt{1+|y-z|^2}\big)d^2y\,d^2z\\
          &\le C R^2 k(1).
 \end{aligned}                                                     \tag{5}
$$
这里两应力读数在反射后有单位间距。取 $[-R,R]^2$ 内步长 $4$ 的格点 $x_i$，固定 $h\le1$。先设 $f$ 的支撑如[平方和 (5)](bessel.md)。该式和 (5) 给
$$
       \sum_i\left\|\int f_h(y-x_i)D_y F_R\,Q_1(dy)\right\|_2^2
                          \le C_f R^2 h\,g(h)^2 k(1).
$$
每一项在乘 $-2$ 后与 $Y_1(f_h(\cdot-x_i))$ 的二次距离随 $R\to\infty$ 一致趋零。确实以 $x_i$ 为心，截断误差只在距离 $d\gtrsim R$ 出现，按 t16y 体迹稿 (4)–(5) 取原上界 $a_X=1$，每个二幂档付 $C_f d^{1-p}\sqrt{h/d}\,g(h)$。所示系数在当前极限只须固定 $h$。位置数与 $R^2$ 可比，完整的 $Y_1$ 平移不改范数，于是除以个数并送 $R\to\infty$ 得 (1) 首档。

任意固定紧支窗可分成固定多个足够小的片再分别平移。若 $h>1$，按单位小片分开，$O_f(h^2)$ 枚片各付 $C_f h^{-2}\sqrt{k(1)}$，由首档单位窗得到。所用常数只需单位支撑及窗的一致范数。最后长度单位改为 $s$，有 $k_{X_{[s]}}(1)=s^4 k_X(s)$，单腿读数换回原场单位乘 $g_X(s)$，窗宽改为 $h/s$，得到 (1)。

## 单点向量和小窗范数

把 05 单点势稿中的
$$
          D(s)=\int v_0(\Theta(z,s))\,d^2z
$$
看作 $\mathcal H_*$ 的向量。注意 $D(s)$ 与 $D_y$ 的意义不同。对固定 $0<u<v<\infty$，
$$
 \lim_{h\downarrow0}
   \frac{\|\int_u^v Y_s(f_h)\,ds/s\|_2^2}
        {h g(h)^2\,\mathcal L_{X_{[h]}}(f)}
          =4\left\|\int_u^v s D(s)\,ds\right\|_{\mathcal H_*}^2 .
                                                                    \tag{6}
$$
先截断应力水平积分于有限区域。按[共同首项](asymptotic.md)的固定正高度证明，$Y_s(f_h)$ 除了 $o(\sqrt h\,g(h))$ 误差，就是 $-2s^2$ 乘相应 $D(s)$ 代表与 $Q_1(f_h)$ 的乘积。对给定两个高度极化，按[小窗投影 (1)](palm.md)首行得配对极限。水平截断尾在左侧除以 $\sqrt h\,g(h)$ 后按 (5) 后的二幂档估计一致消失，右侧按 05 单点势的 $(1+|z|/s)^{-3}$ 上盖消失。在 $[u,v]$ 上两边用统一上盖，可在两个高度积分变量上应用支配收敛，证得 (6)。这也给
$$
                   \|s^2 D(s)\|\le C a(s)/\sqrt s .
                                                                    \tag{7}
$$
确实先在单个高度使用上述极限，再用 (1) 及一枚非零窗的 $\mathcal L$ 共同下盖。也可由 $\|D(s)\|^2=-k'(2s)$ 和单调性得到。

## 取两头极限

由 (2) 和 $\sqrt s\,g(s)\gtrsim1$ 于 $0<s\le1$，
$$
          \int_0^\infty a(s)s^{-1/2}\frac{ds}s<\infty .
$$
故 $\int_0^\infty s D(s)\,ds$ 按 (7) 绝对收敛。这正是 05 单点势 $Q(t)=\int_t^\infty(s-t) D(s)\,ds$ 于 $t\downarrow0$ 的极限。由 Gram 核，其范数平方为 $(\pi/3)\int_0^\infty r^4 b(r)\,dr$。

在原面上 (2) 及 (1) 给 $\int Y_s(f)\,ds/s$ 绝对收敛。t16y 体迹稿 (1) 的末式说明它与 $V(f)$ 相差同一标量乘 $\xi(f)$，因为 $\mathcal P_X$ 只在给定参考窗处取一份共同校准。即 (3)。也可用该稿首两式推出磁接触校准 $q_X(t)\to\Delta_*$。最后在 (6) 左边取两头极限，$s\ge h$ 部分按 (1) 在除以 $\sqrt h\,g(h)$ 后由 $C_f a(s)/\sqrt s$ 控制，$s<h$ 部分在未归一范数下已经由 (2) 一致趋零。用 $\mathcal L$ 的共同正下盖即得 (4)。

## 楔实域下的推论

若还满足[楔条件 (H)](mass.md)，则 (2) 强迫尺度律。确实，在该稿 (1) 中取方向 $(-\Delta_*,1)$。若相应的非负质量测度不为零，则在某有界质量段有正质量。对任意非零窗 $f$，取一枚避开原点、$\widehat f$ 模有正下界的小球，将水平频率 $p$ 限于 $hp$ 属此球，得到
$$
                   \|(V-\Delta_*\xi)(f_h)\|_2^2\gtrsim_f h^{-1}.
$$
另一方面 (4) 给 $O_f(h g(h)^2)=o(h^{-1})$，矛盾。于是该方向质量测度恒零，得到 $V=\Delta_*\xi$，由[逐槽判据](velocity.md)成立。只给 (H) 而没有 (2) 时尚不能如此使用。
