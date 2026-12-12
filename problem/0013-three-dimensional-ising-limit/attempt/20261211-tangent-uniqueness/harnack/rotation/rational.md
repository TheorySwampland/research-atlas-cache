# 保持接触值的有限等虚度组合

Lacia，t16v。采用 07 [两楔测试 (1)、(3)][probe]、05 [双楔磁波 (4)][packet]、t16x [质心窄窗 (4)][thin]、t16w [磁波的余弦支撑 (1)–(2)][scalar]和 t16y [余弦传播 (2)][rest]及其候选输入。下文统一在实际归一切线 $X$ 上。外动量用 $a,b,k$，$2ab=M^2+k^2$，$M$ 是全内部质量，$I$ 为磁嵌入，$m$ 为磁输入质量。写
$$
    A_q=\mu(e^{iqx}),\quad
    \Phi=I1,\quad V=I[(1+m^2)^{-2}],\qquad
    Q_{\rm light}=b(-\partial_k^2+\Lambda^2).
$$
$Q_{\rm light}$ 取型值。下面不先对单磁列作压缩。

## 各阶与横频

取整数 $J\ge64$，$Q=J^{1/3}$，$Q\le q\le2Q$，$|k|\le1/4$。令
$$
 \begin{gathered}
     t=(q-k)^2,\qquad y=(1+m^2/t)^{-1},\quad \lambda=1-1/t,\\
     p_j(t)=t^{-2}(j-1)\lambda^{j-2}\quad(2\le j<J),\qquad
     p_J(t)=\lambda^{J-2}(1+(J-2)/t),\\
     U_{q,J}(k)=I\left[\sum_{j=2}^J p_j(t)y^j\right].
 \end{gathered}
$$
这些系数非负且和为一。每份 $p_j(t)t^j$ 都是 $t$ 的多项式。特别 $j<J$ 时为 $(j-1)(t-1)^{j-2}$，末项为 $t(t+J-2)(t-1)^{J-2}$。有共同 $c>0$ 使
$$
   \boxed{\qquad
      \sum_{l=0}^1\|
           \partial_k^l(U_{q,J}(k)-V)\|_{\mathcal K_1}
                                      \le C e^{-cQ}.
       \qquad}                                                      \tag{1}
$$
$\mathcal K_1=\operatorname{Dom}(1+\Lambda)$。确实
$t^{-2}y^2/(1-\lambda y)^2=(1+m^2)^{-2}$。从 $j=J$ 起的原尾为
$$
      \frac{t^{-2}\lambda^{J-2} y^J}
                          {(1-\lambda y)^2}
                   [J-1-(J-2)\lambda y] .
$$
替换后与原尾共享 $\lambda^{J-2} y^J$，$\lambda^{J-2}\le C e^{-cQ}$。余因子及其任意固定有限阶 $k,m$ 导数由 $Q$ 的固定多项式控制，使用 $1-\lambda y\ge1/t$。在 $y^J$ 中预留固定多个因子可付任意预选的有限个 $m$ 幂。余弦分片的长度图连续性只要求固定有限阶的快降上盖，见[磁波稿 (3) 后][scalar]。具体地，用偶紧支质量截断逼近误差，阶数充分高时在该有限组半范数下收敛。以 $Q$ 的多项式吸收进指数即得 (1)，未要求有限阶有理函数本身为 Schwartz。

## 物理探针

取固定 $0<\gamma<1/2$，实非负 Gevrey 二阶 $w\in C_c^\infty(1,2)$ 非零，实 Gevrey 二阶 $g\in C_c^\infty(-1/4,1/4)$ 在零附近为一。置
$$
    f(b)=e^{-b^\gamma-b^{-\gamma}},\qquad
    d(z)=c_0\int w(s)e^{-(z+s)^\gamma}ds,\qquad d(0)=1,
$$
采用主支。定义
$$
  \begin{aligned}
    \varphi_{q,J}&= f(b)g(k)d(M^2)\, A_q U_{q,J}(k),\\
    \varphi_0&= f(b)g(k)d(M^2)\,\Phi,\qquad
    \phi_{q,J}=\varphi_{q,J}-\varphi_0 .
  \end{aligned}
$$
应注意 $d$ 作用于输出，$\varphi_0$ 是普通向量。相对于 07 两楔探针，把 $d(a)$ 改为 $d(2ab-k^2)$。该修改保留了两侧共同平移窗，按 05 磁波 (4) 的两管证明，$\Im a,\Im b$ 符号相反时主支有效。共同窗再乘 $b^{-j-1}p_j(t)t^j$ 不改变支撑，零端平坦性吸收任意预定的 $b$ 负幂。相对频率分裂仍按 07 原稿，$j\ge2$ 使相对位置在原点取零。

以 $L$ 表任一**固定**的 $a,b,k$ 多项式乘 $b$ 的固定负整数幂，$\psi$ 为上述三波的任一份。物理时间能量为 $A=(a+b)/\sqrt2$。有
$$
   \boxed{\qquad
      \|(1+A)L\psi\|^2+Q_{\rm light}[L\psi]\le C_L ,
       \qquad}                                                      \tag{2}
$$
不依赖 $q,J,X$。确实 $A_q$ 在普通空间和 $\mathcal K_1$ 均收缩，(1) 对 $U_{q,J}$ 和一次导数给一致上盖。对 $k$ 在所用紧支上，乘 $d(M^2)$ 及任意固定动量幂后，在普通空间和 $\mathcal K_1$ 上都只付 $b+b^{-1}$ 的固定幂。后者用[余弦传播][rest]及质量窗 Schwartz 快降。$k$ 导数落在这些因子上同理。磁点项直接用[磁波图连续性][scalar]。两端再用 $f$ 即得。

取固定非负光滑概率窗 $\chi$ 支在 $(1,2)$，定义 $\overline\varphi_J=\int\chi(u)\varphi_{Qu,J}du$。有共同 $\zeta>0$ 使
$$
   \boxed{\qquad
          \|(1+A)L\overline\varphi_J\|\le C_L Q^{-\zeta}.
       \qquad}                                                      \tag{3}
$$
先按 (1) 换成固定输入 $V$，误差指数小。横频平均后作用在 $V$ 上的是 $\mu(\widehat\chi(-Qx))$，Fourier 号取负。由 Jensen，普通范数平方至多
$\langle V,\mu(|\widehat\chi(-Qx)|^2)V\rangle$，用 t16x [单样本窄窗 (4)][thin]及二幂分片为 $O(Q^{-2\zeta})$。输出窗及外变量按 (2) 的普通范数证明。特别 (3) 没有将质量截断与 $A_q$ 交换。

**界限。** (2) 的第二项是光面位置型。要在真实推进上获得相同的一致性，还需[增长阶的双楔逼近](growing.md)的定量估计。这里未假设磁系数全一。

[probe]: ../../../20261211-ising-c4-07-radial-comparison/pole/probe.md
[packet]: ../../../20261211-ising-c4-05/energy/packet.md
[thin]: ../../../20261211-ising-kac-fold/generator/dual.md
[scalar]: ../../../20261211-conformal-locality/light/scalar.md
[rest]: ../../../20261211-scale-rigidity/sphere/rest.md
