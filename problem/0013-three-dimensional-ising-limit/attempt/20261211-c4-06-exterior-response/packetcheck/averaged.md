# 截锥群的时间平均与剪切乘子的高频平移差

Lacia，ising-06。采用[边界剪切乘子 (1)–(2)](boundary.md)、[振荡波的 Mellin 频带 (4)](cone.md#两枚轮廓的-mellin-频带)、[截锥群的比较](../pencil/comparison.md#截锥群的比较)与[整锥等号排除](../pencil/subnet.md)及各自上游候选。用[撤去参考群的公式 (5)](profile.md#先撤去参考群)，本稿不加该页的单侧解析、平移连续或轮廓一致有界条件。回归测度 $m$ 总量可以无穷。

## 结论

外部及参考质量用
$$
        d\mu=\frac{db\,dk\,dM}b,\qquad b,M>0,\quad k\in\mathbb R .
$$
$F=F(b,k,M)$ 任取光滑紧支，支撑上 $b,M$ 离零。$J=J_w$ 真剪切列按物理中心 $X$ 使用，$P$ 为整锥标准部分投影，$U(t)=e^{itD_+}$ 为其模群，$F_t=e^t F(e^t b,e^t k,e^t M)$。记
$$
  A_R(t)F=e^{itK_R}J e^{-it K_{R,1}}F,\qquad A(t)F=U(t)P J F_{-t} .
$$
下标 $R$ 为截锥大小，$K_{R,1}$ 是参考截锥的生成元。对任意 $\psi\in C_c^\infty(\mathbb R;\mathbb C)$ 写
$$
 \begin{aligned}
  c&=\int\psi(t)dt,\qquad S_R(x)=H_w(1/2-iR e^x),\\
  D_{R,\psi}F&=\int\psi(t)A_R(t)Fdt-c JF,\qquad
  D_\psi F=\int\psi(t)A(t)Fdt-c JF,\\
  d_{R,\psi}(x)&=\int\psi(t)\big(S_R(x+t)-S_R(x)\big)dt .
 \end{aligned}
$$
两份物理差均先在单纤维定义。$\|\cdot\|$ 用于物理波时包含整个 $m$ 积分，允许无穷，用于 $S_R$ 时是角范数。则 $D_{R,\psi}F$ 的物理范数有限，且
$$
 \boxed{\quad
    \|D_{R,\psi}F\|^2
       =\int |F|^2
          \big\|d_{R,\psi}\big(\log(M^2/b)\big)\big\|^2 d\mu+o(1).
       \quad}                                                       \tag{1}
$$
余项是绝对误差，即使两项随 $R$ 一起增大仍有效。由此
$$
 \boxed{\quad
    \|D_\psi F\|^2\le
     \liminf_{R\to\infty}\int |F|^2
          \big\|d_{R,\psi}\big(\log(M^2/b)\big)\big\|^2d\mu .
       \quad}                                                       \tag{2}
$$
$m$ 有限时右边有极限且取等。

特别，设 $c\ne0$ 且 $\int e^{i\alpha t}\psi(t)dt\ne c$ 对所有实 $\alpha\ne0$ 成立。每个非负非零的光滑时间窗都满足这个条件。若 $B>0$，则对实轴上每个非空开区间 $I$ 有
$$
 \boxed{\qquad
              \liminf_{R\to\infty}\int_I\|d_{R,\psi}(x)\|^2dx>0 .
       \qquad}                                                      \tag{3}
$$
例如时间窗可有任意多阶消失矩，只要满足上述 Fourier 条件。取一枚积分一的实偶非负光滑紧窗 $\rho$，取 $\psi=\sum_{j=1}^n(-1)^{j+1}\binom nj\rho^{*j}$，则 $c=1$ 且乘子差为 $-(1-\widehat\rho)^n$，在原点消到 $2n$ 阶。这就排除固定宽度频带上任意固定次数多项式的渐近逼近，系数可依赖 $R$ 且无共同上盖。只需在该带内部取更小的 $I$ 及充分窄的 $\rho$。

## 时间积分中的两个变数

记 $a=(M^2+k^2)/(2b)$、$\Phi(x)=be^{2x}/2$、$f_R=\mathcal S[e^{-iRa}F]$，其中 $\mathcal S$ 为正弦酉变换。按[参考群的撤去](profile.md#先撤去参考群)，
$$
        A_R(t)F=e^{iRa} e^{-i(e^t-1)b\Lambda^2/(2R)}
                  V_w\big[e^{i(e^t-1)br^2/(2R)}f_R(r)\big].
                                                                    \tag{4}
$$
外面相位用实际质量。先在有限物理中心集上读 (4)，在 $D_{R,\psi}$ 中撤去共同外酉 $e^{iRa}$。[边界乘子 (2)](boundary.md#结论)中的 $b_w f_R(\lambda)$ 恰被 $cJF$ 的同一项消掉。余下的乘子项都在全中心二次空间，因为固定 $R$ 时输入在 Mellin 变量上任意快降，且
$$
           \int\frac{\|H_w(1/2+i\xi)\|^2}{1+\xi^2}\,d\xi<\infty .
                                                                    \tag{5}
$$
这也给 $D_{R,\psi}F$ 的全中心有限性。

用对数坐标 $x=\log(r/R)$，在输出也用 $x=\log(\lambda/R)$，均按酉换元乘 $\sqrt{R e^x}$。由[完成平方](cone.md#两枚轮廓的-mellin-频带)有
$$
       \sqrt{R e^x}\, f_R(R e^x)
          =\omega_R e^{iR\Phi(x)}g_R(x),
        \qquad |\omega_R|=1,
$$
相位 $\omega_R$ 可依赖外参数。到任意阶迅降误差，$g_R$ 支在固定紧段且各阶导数一致有界，
$$
      g_R(x)=g_0(x)+O(R^{-1}),\qquad
               g_0(x)=\sqrt{b e^x} F(b,k,b e^x).
$$
这里把 Gaussian 的常模因子并入 $\sqrt b$，也可由正弦等距校准。第一式的支撑处理是将完成平方的振幅乘一枚固定紧窗，在正支撑邻域恒一。误差及其各阶导数乘任意固定幂的 $1+e^x+|x|$ 仍以 $R$ 的任意逆幂趋零，故乘上 $e^{iRe^t\Phi}$ 再作用 (5) 的乘子仍可略去。以下 $t$ 在 $\{0\}\cup\operatorname{supp}\psi$，外参数在固定紧集，所有估计在此一致。

写 $H_R(q)=H_w(1/2-iR q)$，对应 $q=-\xi/R$。由 (5)，对每个离零紧段 $Q$，
$$
                    \|H_R\|_{L^2(Q)}=o(\sqrt R).                  \tag{6}
$$
确实变量替换后平方至多 $C R$ 乘 (5) 在 $|\xi|\ge c_Q R$ 上的尾。取 $\chi\in C_c^\infty(0,\infty)$，在所有所用的 $e^t\Phi'(x)$ 的邻域为一，其中 $x\in\operatorname{supp} g_R$。由[频带上盖 (4)](cone.md#两枚轮廓的-mellin-频带)，将乘子换成 $\chi H_R$ 只付任意快降的二次范数误差。该上盖对任意固定紧时间段适用，按所用段扩大正频窗即可。

撤去共同相位 $\omega_R e^{iR\Phi(x)}$ 后，时间积分中乘子部分为
$$
   T_R(x)=\frac R{2\pi}\int \chi(q)H_R(q)
      \iint e^{iR\{q(x-y)+e^t(\Phi(y)-\Phi(x))\}}
                    \psi(t)g_R(y)\,dy\,dt\,dq .                     \tag{7}
$$
令
$$
             \Psi_R(v)=\int\psi(t)S_R(v+t)dt.
$$
有
$$
       \|T_R(x)-g_R(x)\Psi_R(\log\Phi'(x))\|_{L^2(dx;\mathcal N)}
                                 =o(R^{-1/2}).                      \tag{8}
$$

先看 $x$ 在一枚含振幅支撑的固定紧段内。固定 $\chi$ 支撑上的 $q$，(7) 中 $y,t$ 唯一驻点是
$$
               y=x,\qquad t=\log(q/\Phi'(x)).
$$
此处相位为零，二阶矩阵的行列式为 $-q^2$，正负特征值各一。故连同 $R/(2\pi)$ 的内积分等于
$$
                 q^{-1}g_R(x)\psi(\log(q/\Phi'(x)))+O(R^{-1}).
$$
也可直接令 $u=y-x$，$v=e^t(\Phi(x+u)-\Phi(x))/u-q$，取连续商值。相位为 $uv$，变换在振幅支撑上光滑可逆，Jacobian 及逆的一切固定阶导数在紧参数集上一致有界。变换后振幅零延拓有共同紧支。对 $v$ 作 Fourier 变换，再令 $w=Ru$，将振幅变换的第一变量 $w/R$ 换成零，误差由 $C_N |w|(1+|w|)^{-N}/R$ 控制。这给出所用的均匀式。对 $q$ 积分由 (6) 得 $o(R^{-1/2})$，主项换回 $t$ 即为 (8) 的第二项。

在较大紧段之外，$|\Phi(y)-\Phi(x)|$ 在全部振幅支撑上一致离零。先对 $t$ 分部 $N$ 次，所得积分绝对值至多 $C_N R^{-N}$，与 $q$ 无关。固定 $y$，由 Plancherel，
$$
      \left\|\int \chi(q)H_R(q)e^{iRq(x-y)}dq\right\|_{L^2(dx)}
           \le C R^{-1/2}\|\chi H_R\|_2=o(1).
$$
再对 $y$ 用一次范数上盖，取 $N\ge2$，证 (8) 的两端。此处理包括 $x\to-\infty$，无需把一个常数上盖在无穷区间积分。

## 回到同一枚 Mellin 乘子

取
$$
        \theta_R(q)=\chi(q)\Psi_R(\log q)
$$
并在 $q\le0$ 延零。对任意固定 $j\ge0$ 有 $\|\partial^j\theta_R\|_\infty=o(\sqrt R)$，因为所有导数都可移到 $\psi$，再用 (6) 于扩大后的固定紧段。令 $D=-i\partial_x$。则
$$
  \big\|\theta_R(D/R)(e^{iR\Phi}g_R)
            -e^{iR\Phi}g_R\,\theta_R(\Phi')\big\|_2=o(R^{-1/2}).
                                                                    \tag{9}
$$
事实上写 $\theta_R(q)=\int e^{iuq}c_R(u)du$，四次分部给 $\int(1+u^2)\|c_R(u)\|du=o(\sqrt R)$。平移 $x\mapsto x+u/R$ 时，换回原振幅并将相位增量换为 $u\Phi'(x)$，二次范数误差至多 $C(|u|+u^2)/R$。$|u|\le R$ 用紧段 Taylor 公式，其余用等距上盖。这就给 (9)。

因此撤去外酉及 $\omega_R$ 后，$D_{R,\psi}F$ 等于作用在 $e^{iR\Phi}g_R$ 上的乘子
$$
            m_R(q)=\theta_R(q)-c\chi(q)H_R(q)
$$
加二次范数为 $o(R^{-1/2})$ 的波。注意这里已经放回 $e^{iR\Phi}$，所以 (8) 的主项能用 (9)，$t=0$ 的第二项则保留原来的乘子。$\|m_R\|_2=o(\sqrt R)$。在 $\chi$ 的支撑上，$x_q=\tfrac12\log(q/b)$，有
$$
     \frac R{2\pi}\left|\int e^{iR(\Phi(x)-qx)}g_R(x)dx\right|^2
                 =\frac{|g_0(x_q)|^2}{2q}+O(R^{-1}).
                                                                    \tag{10}
$$
这是单变量驻相，$\Phi''(x_q)=2q$。具体在驻点附近取带符号的相位差平方根，把相位化为常数加 $z^2/2$，对新振幅作 Fourier 变换。Gaussian 积分后用 $|e^{-i\eta^2/(2R)}-1|\le\eta^2/(2R)$ 即得振幅归一后的 $O(R^{-1})$ 误差，其余部分两次分部即可。紧参数集上各常数一致。

按 (10)，乘子输出范数是 $o(\sqrt R)$，与上段误差配对仍是 $o(1)$。(10) 中的平方误差乘 $\|m_R\|_2^2$ 也是 $o(1)$。故所求平方为
$$
        \int \|m_R(q)\|^2\frac{|g_0(x_q)|^2}{2q}\,dq+o(1).
$$
在 $g_0$ 的支撑上 $\chi=1$。用 $M=b e^{x_q}$、$q=M^2/b$，再积分外参数，即得 (1)。

## 整锥极限

在每一有限物理中心集上，按[实际模群的积分极限 (7)](profile.md#实际模谱不逃逸)，$D_{R,\psi}F\to D_\psi F$ 于强范数。该式只用整锥图的强极限、参考群在光滑测试上的收敛以及真质量谱的共同线性上盖。对中心集穷尽便得 (2)，$m$ 有限时直接得等号。

最后设 (3) 失效。由 (2)，若 $\log(M^2/b)$ 在 $F$ 支撑上落入 $I$，则 $D_\psi F=0$。这里用 $d\mu$ 按该对数变量的紧窗换元。将 $R$ 换为 $R e^v$ 即将 $S_R$ 的自变量加 $v$，故同样的零下极限在 $I$ 的每个平移上成立。用有限分割得 $D_\psi F=0$ 对所有允许测试成立。取可数光滑稠密测试并按单纤维连续性延拓，在同一满测集上对全部允许测试都有此式。

固定其中一枚切线，$c\ne0$ 给 $P JF=JF$。对实 $u$，将测试改成 $F_{-u}$ 再施 $U(u)$，得到
$$
             \int\psi(t)A(u+t)Fdt=c A(u)F .
$$
右边所用 $A(u)F$ 连续有界，因 $\|J_XF_{-u}\|=\|J_{\sigma_{-u}X}F\|$。对任意标量配对作分布 Fourier 变换，其支撑仅在 $\{0\}$，故原函数是有界多项式，必为常数。于是 $A(u)F=JF$，整锥在奇剪切列上几何化。由[整锥比较稿末节](../pencil/comparison.md#回到整锥)及[剪切子网排除](../pencil/subnet.md)与 $B>0$ 矛盾，证 (3)。

**范围。** 未证明无穷测度时 (2) 自动取等。在时间积分中仍保留 $t=0$ 的原波，故该式也记录标准部分以外的模谱逃逸。
