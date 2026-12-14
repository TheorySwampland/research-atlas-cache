# 最优损失仍然看得见全部累计应力迹

## 1　结论

沿用[一致谱隙 (1)–(2)](gap.md)及其候选前提，另用 03 [相对比较 (1)–(3)][rel] 的共同指数、变动切线紧性与正规化迹波。不取测度平均时也适用。固定偏移一，记
$$
 \begin{split}
    D_X g&=(1-\Pi)e^{ix}\mathcal T_X g,\\
    \delta_*(X)&=\inf_{\|g\|_{\mathcal H_X}=1}\|D_X g\|^2
                  =1-\|A_X(1)\|,\\
    b(X)&=\langle\Theta(0)\Theta(e_3)\rangle_X,\qquad
    P_*(X)=\sum_{j\in\mathbb Z} e^{-\delta|j|}\sqrt{b(\sigma_jX)} .
 \end{split}
$$
$\delta>0$ 取[相对比较][rel]允许的值。$\delta_*$ 可测，因导数范数用连续谱核 $k_X$，对每枚固定离零光滑紧窗，全范数用等距式，投影范数可由[谱隙稿 (3)、(5)](gap.md)用有限长度带近似而连续。取可数稠密表即可，实际这也给出上半连续性。对任一固定 $K<\infty$，
$$
 \boxed{\begin{aligned}
  0\le\delta_*(X)&\le C P_*(X)^2,\\
  P_*(X)\le K\sqrt{b(X)}
       &\quad\Longrightarrow\quad \delta_*(X)\ge c_K b(X).
 \end{aligned}}                                                    \tag{1}
$$
因此在任意实际切线上和任意有限对数区间 $I$，有
$$
 \boxed{\qquad
 c\int_I b(\sigma_t X)\,dt-C\le\int_I \delta_*(\sigma_t X)\,dt
                  \le C\int_I b(\sigma_t X)\,dt+C .\qquad}         \tag{2}
$$
在伸缩不变正测度上，只要求 $0<\int b<\infty$，两边可去掉端点常数。故使用全部窗随当前理论优化，仍须在原格反例平衡测度上付出有共同正下界的总损失（取 $\int b=1$）。这个量本身无量纲，结果未给在无限对数区间上的有限总额。

## 2　归一迹的方差不能趋零

记 $b_1(y)=e^{iy}-1-iy+y^2/2$，它的源范数有共同上下盖。由[代价稿 (9)](cost.md)，
$$
            D_X b_1=-(1-\Pi)e^{ix}\iota Z,\qquad
 \|D_X b_1\|^2=\int (1-|P_\omega(e^{ix})|^2)|Z(\omega)|^2d\omega .
                                                                    \tag{3}
$$
首式只在长度带内先写，右侧作为差有全局平方范数。因 $1-|z|^2\le 2(1-\Re z)$，按 03 [相对比较 (1) 前后][rel] 得上盖 $C P_*^2$，故有 (1) 第一式。

在 $P_*\le K\sqrt b$ 且 $b>0$ 时，写 $a=\sqrt b$。有
$$
          \|(1-\Pi)e^{ix}\iota Z/a\|\ \ge c_K>0.                    \tag{4}
$$
说明与[相对比较][rel]的差别。那里的 $\|\nu(1)Z\|$ 检查 $|1-P(e^{ix})|$，不能逐点下推到方差。但其正规化紧性直接适用。若 (4) 失败，取所选列 $X_i\to X$。对 $\chi$ 为实偶 Schwartz、Fourier 支在 $[-d,d]$ 的任意测试，$u_i=J_{\ell,i}\chi/a_i$ 有该稿“除以迹幅以后”的同时强极限 $u=J_*\chi$，$J_*1$ 非零且仅在静止自旋零。令 $C_i=(1-|G_{e^{ix},i}|^2)^{1/2}$。在 $r_i>d$，$C_i u_i=-2\chi(0)C_i Z_i/a_i$ 趋零。按 02 [有界乘子][op]，$C_i u_i\to C u$ 强，且其极限支在 $r\le d$。后一句用[相对比较][rel]中的有界测试 $(G_{\min(x^2,R)}-d^2)_+$ 后令 $R\to\infty$。无原子使 $|G_{e^{ix}}|<1$ 于共同谱，故 $u$ 也支在 $r\le d$。余下正是该稿最后的点源矛盾，$J_*1$ 的质量增长由该稿 (3) 控制，按 02 [全偶首项][even] 非零点源必须含角二部分。证得 (4)。

还可在 (4) 中保留**固定紧长度带和两枚有界样本**。事实上按[相对比较 (3)][rel] 和[正长度边界 (1)][zero]，在 $d\le r\le2d$，
$$
         \|\mathbf1_{d\le r\le2d}Z/a\|
                    \lesssim_K d^{-1/2}\max(d^\delta,d^{-\delta}).
$$
用 $\chi(0)=1$ 且 Fourier 支半宽 $d/2$ 的缩放窗按质量二幂积分即可。方差平方根至多 $\min(1,r)$，故两端都有可和余幂。在固定长度带上将方差写成
$$
                 \tfrac12\iint |e^{ix}-e^{iy}|^2\,dP(x)dP(y).
$$
丢弃 $|x|$ 或 $|y|$ 很大的部分只损一致小量，由二阶矩。由此 (4) 可用光滑紧长度窗和两枚光滑紧样本窗实现。

## 3　若能一阶抵消，就要在固定切线上解一个不可能的方程

反设 (1) 第二式不成立。有好点 $X_i$，$a_i>0$，单位输入 $g_i$ 满足
$\|D_{X_i}g_i\|=o(a_i)$。由谱隙稿的一致严格性，取子列可令 $X_i\to X$，$X$ 固定，$a_i\to0$。作正交分解
$$
                  g_i=c_i b_1+a_i f_i,\qquad f_i\perp b_1 .
$$
$|c_i|$ 有界。由 (3) 上盖、三角不等式及谱隙稿 (1)，$f_i$ 一致有界，故取子列 $c_i\to c\ne0$。按[代价稿 (3)](cost.md) 的共同范数，$f_i$ 可取弱极限 $f$，在每个离零紧段上一致收敛。于是
$$
        \|(1-\Pi_i)e^{ix}
               (\mathcal T_i f_i-c_i\iota Z_i/a_i)\|\to0 .         \tag{5}
$$
这里差仍按长度带定义再取全空间方差。要传递此式，不能直接把 $Z_i/a_i$ 换成极限固定切线的 $Z$，后者等于零。

给定同一谱点，独立抽 $x_1,x_2,x_3$，对向量函数 $U$ 写三行的行列式
$$
          \mathcal D(U)=
    \det\big(1,\ e^{ix_j},\ e^{ix_j} U(x_j)\big)_{j=1}^3
$$
按第三列线性展开。常向量加到 $U$ 不改结果，给 $e^{ix}U(x)$ 加常向量也不改结果。故 (5) 立即给 $\|\mathcal D(\mathcal T_i f_i)\|\to0$，由六项三角不等式。这样消去了未知的归一迹波。

乘任意紧正长度窗和三枚紧样本窗，可按[谱隙稿第 3、4 节](gap.md)传到 $X$。具体用输入分带，给定目标长度及样本紧段后，两端由 (3) 前两式统一略去，中间有限带有共同强逼近。多次独立抽样只用同一个谱点上有界位置乘子的积。穷尽得
$$
                         \mathcal D(\mathcal T_X f)=0 .
$$
因 $P_\omega$ 无原子，几乎每个谱点可以固定两个相位不同的样本并对第三个用 Fubini。故在 $P_\omega$ 几乎处处有
$$
                     (\mathcal T_X f)(x)=u(\omega)+e^{-ix}v(\omega).
                                                                    \tag{6}
$$
这两份系数可以只有局部意义。由[代价稿第 2 节](cost.md) 在每个正长度紧带上将 (6) 延至所有实 $x$。在 $0,\pi$ 代值即可把两系数恢复为该带的 Hilbert 向量。

对自由变量取 Fourier 变换。由代价稿 (6) 的同一论证，$\widehat f$ 只能支于 $0,1$。用该稿 (7) 消去频率一处的正次多项式，再用零点的 Taylor 消去，得 $f$ 只能是 $b_1$ 的倍数。因此极限固定切线上
$$
                      (1-\Pi)e^{ix}\mathcal T_X f=0 .
$$
特别在第 2 节固定的紧长度带和两样本紧窗内，$e^{ix}(\mathcal T_i f_i)(x)-e^{iy}(\mathcal T_i f_i)(y)$ 趋零，仍由相同的局部强传递。由 (5) 和 $\lim|c_i|>0$，同一读数中 $(e^{ix}-e^{iy})Z_i/a_i$ 也须趋零，这与 (4) 的局部版矛盾。证得 (1)。

## 4　对数区间

设 $S_\delta=\sum e^{-\delta|j|}$。由 Cauchy、移区间及 $b$ 有界，
$$
       \int_I P_*(\sigma_t X)^2dt
          \le S_\delta^2\int_I b(\sigma_t X)dt+C_\delta .
$$
上盖直接得到。在坏点 $b<P_*^2/K^2$，取 $K=2S_\delta$ 吸收；其余用 (1)。伸缩不变测度上只有非负积分，平移精确保持总质量，故同一证明无需端点项。

这解释了为何将损失改成最优值仍没有迫使尺度停止。接近固定集时，从所有可能的输入方向找补偿，至多改变好点上损失的常数阶。要在此路线闭合 C，还需要对同一原格的不同尺度控制这些损失之和，或从未在上述证明中使用的模型结构强迫顶端取等。对固定切线而言，一致谱隙已经成立，取等仍是额外的信息。

[rel]: ../../20261211-ising-c4-03-even-channel/ray/relative.md
[op]: ../../20261211-ising-c4-02-entropy/infinite/operator.md
[even]: ../../20261211-ising-c4-02-entropy/tile/even.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
