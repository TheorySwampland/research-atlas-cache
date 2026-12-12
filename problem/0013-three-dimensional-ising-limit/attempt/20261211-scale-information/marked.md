# 标记终站的场极限与积分分部

ising-c4-04，Lacia。沿 [自适应揭示稿](reveal.md)。本页不假设全尺度极限或任何正则变化。把有限格直接传至题定模型的任一实际切线。初站和终站的联合密度由该切线二点核确定。条件在它们之下的环境需要进一步研究。

## 终站带标记的极限

在 $D=(0,1)^3$ 取光滑 $f$，在闭立方有正的上下界。写 $X$ 为任一方差一实际切线在 $D$ 的限制，$K$ 为其协方差。记
$$
          V=E X(f)^2,\qquad
            \pi(dx)=V^{-1} f(x)Kf(x)\,dx .
$$
把盒上光滑函数用于 $X$ 时在盒外补零，以均方定义。给有限组盒上光滑实窗 $h_i$，以 $\Phi$ 为光滑柱函数
$$
       \Phi(Z)=\phi(Z(h_1),\ldots,Z(h_n)),\qquad
       \partial_y\Phi(Z)=\sum_i h_i(y)\partial_i\phi(Z(h_1),\ldots,Z(h_n)).
$$
允许 $\phi$ 及其一阶导数有固定指数增长。

有一份随机三元组 $(U,J,Z)$，$U,J\in D$，$Z$ 为支在 $\overline D$ 的随机分布，使
$$
 \begin{gathered}
      \Pr(U\in dx,J\in dy)
             =V^{-1} f(x)f(y)K(x,y)\,dx\,dy,                        \tag{1}\\
   E[X(g)\Phi(X)]
           =V E\left[\frac{g(U)}{f(U)}
                        \frac{\partial_J\Phi(Z)}{f(J)}\right],       \tag{2}\\
             \operatorname{Var}\Phi(X)
                    \le V E\left[\left|\frac{\partial_J\Phi(Z)}{f(J)}
                                      \right|^2\right].              \tag{3}
 \end{gathered}
$$
$g$ 是任意盒上光滑实窗。所有等式共用一份三元组，并且对 $\|h\|_\infty\le1$ 有
$$
                      E[e^{s |Z(h)|}\mid U]\le C_s
                           \qquad(s>0) .                            \tag{4}
$$
每个固定 $s,h$ 分别按几乎处处理解。常数只依赖 $s$、$f$ 的上下界和共同二点估计。

## 原格取极限

取实现 $X$ 的格宽分母 $R\to\infty$，盒中站集为 $D_R=\{i:i/R\in D\}$，$c_R=1/A_R$，$f_i=c_R f(i/R)$。记 $S=\sum_{D_R} f_i\sigma_i$，$V_R=\operatorname{Var} S$。用 [揭示稿 (6)–(9)](reveal.md) 的标记概率，令
$$
       U_R=I_0/R,\qquad J_R=I_\infty/R,\qquad
       Z_R=c_R\sum_{i\in D_R,\ i\ne I_\infty}\sigma_i\delta_{i/R}.
$$
这里用的是吸收时刻已揭示的自旋，最后一枚没有取值。由 [全尺度二点及强收敛](../20261211-tangent-uniqueness/entropy/mismatch.md) 的输入，$V_R\to V>0$，(1) 由揭示稿 (9) 直接得到。两坐标边际均为 $\pi$。

先证 (4) 的格上版本，条件在 $I_0=i$。对 $q$ 介于 $s_0 f$ 和 $s_1 f$ 之间且 $s_1\ge s_0>0$，用揭示稿 (8) 对 $F=e^{X_R(q)}$，
$$
 \begin{split}
 s_0 E_{\mathbb Q}[e^{Z_R(q)}\mid I_0=i]
 &\le E_{\mathbb Q}\!\left[
             e^{Z_R(q)}
             \frac{\sinh(c_R q(J_R))}{c_R f(J_R)}
                                     \mid I_0=i\right]\\
 &=\frac{E[\sigma_i e^{X_R(q)}]}{a_i(0)}
       \le s_1 E e^{X_R(q)} .                                      \tag{5}
 \end{split}
$$
最后把加场均值从零积分到该场，由实场协方差上盖或 GHS 得 $m_i\le s_1 a_i(0)$。Wick 上盖控制矩母函数。翻号给负方向。将 $s h$ 写成 $s h+M f$ 减 $M f$，$M$ 固定足够大，使这两个正窗都有上述上下界，按条件 Cauchy 得 (4) 的格上版。

可将 $\overline D$ 放进一个较大三维环面的内部。用三角基和 (4) 得这些随机分布在任意固定 $H^{-m}$ 中二次矩一致有界，$m>3/2$。取更弱的负阶空间，紧嵌入给联合紧性。任一子列极限支在 $\overline D$，并由 (5) 及对初点测试非负连续函数得到 (4)。对任意指定的光滑窗均可用环面光滑延拓，固定有限组有统一指数尾。原场读数的收敛由格胞逼近、二点与 Wick 上盖，格胞和点取值的差在均方趋零。相应离散梯度有
$$
  \frac{\nabla_{I_\infty}\Phi(X_R)}{f_{I_\infty}}
     =\frac1{2 f(J_R)}\int_{-1}^1
              \partial_{J_R}\Phi(Z_R+c_R z\delta_{J_R})\,dz .
$$
因 $c_R\to0$，按联合收敛和指数尾，可传该式的一、二阶矩与初点混合矩。揭示稿 (8) 先在初点平均时乘 $g(U_R)/f(U_R)$，给 (2)。揭示稿 (11) 给 (3)。特别 (3) 以 $\Phi=X(f)$ 取等。

## 柱函数的零偏变换

给定初点，可读出终站场的一维投影。若 $p_x(s)$ 定义为使
$$
         \int g(x)p_x(s)\,dx=E[X(g)\mathbf1_{\{X(f)>s\}}]
$$
的密度，则几乎处处
$$
      \Pr\{U\in dx,\ Z(f)\in ds\}
                          = V^{-1} f(x)p_x(s)\,dx\,ds .              \tag{6}
$$
更精确地，可先把右边作为 $(x,s)$ 的联合测度定义。对非负测试 $g$，正关联使上式右侧非负。Cauchy 及 $K$ 在盒内的算子上盖给 $L^2(dx)$ 密度，可用一组可数正交基取联合可测版本。对实 $\varphi\in C_c^\infty(\mathbb R)$，取 $\phi(u)=\int_{-\infty}^u\varphi(s)\,ds$，把 (2) 用于 $\Phi(X)=\phi(X(f))$，再用 Fubini，即得 (6)。积分掉初点得到通常的零偏律，密度为 $E[X(f)\mathbf1_{X(f)>s}]/V$。该式固定了一个投影，并未给出 $(U,J,Z)$ 联合律的唯一性。
## 两条末站环境

还可取上述 $(J,Z)$ 的一份可交换耦合 $(J,Z),(J',Z')$，使 (1) 中 $U$ 换为 $J'$ 后仍成立，且
$$
           \operatorname{Cov}(\Phi(X),\Psi(X))
              = V E\frac{\partial_J\Phi(Z)\partial_{J'}\Psi(Z')}
                              {f(J)f(J')} .                        \tag{7}
$$
事实上 (2) 还允许将三元组的 $U$ 同时取为 $J'$。在格上用 [指数时刻分支 (14)–(15)](reveal.md)，其两份环境各自边际有 (5) 的无条件版。按相同紧性进一步抽取联合极限，离散梯度公式过极限即得 (7) 和位置律。再令 $\Psi(X)=X(g)$ 给 (2)。在这个新三元组中，取 $\Phi(X)=e^{X(q)}$ 仍可由 (2) 先在格上证明 (5) 对条件 $J'_R$ 的版本，因为另一侧线性窗梯度仅依赖终站位置，故新三元组也满足 (4)。

特别地，$\operatorname{Var}\Phi(X)$ 的上盖 (3) 与真值之差是 $V/2$ 乘两条末站梯度比值之差的二次矩。该结论没有把末站场当作原场，也未由 (4) 推出它关于原场的绝对连续性。尚待研究的是 (7) 的联合耦合在从同一原格取得的不同切线之间能否比较。
## 查重

[ising-c4-01 的两种速度 (4)](../20261211-c4-01-dilation-order/motion/velocity.md) 已给出 (6) 积掉初点的投影。该端的 [对称路径 (2)–(3)](../20261211-c4-01-dilation-order/phase/path.md) 还可直接给出 (2) 型的分部积分。此处使用同一对**终站**环境同时给出 (2)、(3) 和交叉恒等式 (7)，并能把它们接回有限自旋表的逐时刻最大相关。没有证明两种构造给出相同的场环境。
