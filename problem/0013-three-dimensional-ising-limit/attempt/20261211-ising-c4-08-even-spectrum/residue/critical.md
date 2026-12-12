# 单磁热波临界指数的两截面之差

本端 ising-c2-08，Lacia。取[入口](../ATTEMPT.md)的三维最近邻模型及单位距归一的任一实际磁切线 $X$。采用 02 [真实截锥的热核收缩 (2) 及内部因子](../../20261211-ising-c4-02-entropy/heat.md#内部传播)、t16w [磁质量和长度支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)。最后的选择依 t16w [单切线等价](../../20261211-conformal-locality/light/single.md)和[全律选择](../../20261211-conformal-locality/light/selection.md)，均保留各自候选上游。本文只取真实抛物线的内部长度 $\Lambda$，不需要奇扇区有界剖面的二阶矩识别、二重对易子等号或角正则性。

## 结论

写 $H=\mathsf M^2$，$h=\Lambda^2$，$f_t(m)=e^{-tm^2}$，$v_t=J_X f_t$，$J_X$ 为单磁内部等距。取
$$
       \chi_c(t)=e^{h/(4t)}v_{t-c},\qquad
       R(t,c)=\|\chi_c(t)\|^2,\qquad 0<c<t .
$$
这里 $t$ 是内部热参数。$c\downarrow0$ 时趋近 Fourier 高斯所允许的指数端点，$R$ 本身可以发散。对 $0<t<s$ 令
$$
  \begin{aligned}
     A(t,s)&=\liminf_{c\downarrow0}\big(R(t,c)-R(s,c)\big),\\
     V(t,s)&=(s-t)H v_s+\frac{h v_s}{4s}
                            -e^{-(s-t)H}\frac{h v_t}{4t}.
  \end{aligned}
$$
则
$$
   \boxed{\quad
     R(t,c)\ge R(s,c),\qquad
     A(t,s)\ge 4\|e^{h/(4s)} V(t,s)\|^2 .
   \quad}                                                            \tag{1}
$$
右端不在域时取 $+\infty$。更精确的等式见 (5)。若在该条切线上存在**一对** $0<t<s$ 使 $A(t,s)=0$，则
$$
    \boxed{\quad
       \langle\Lambda J_X f,\Lambda J_X g\rangle
            =\int_0^\infty \overline{f'(m)}g'(m)\,d\rho_X(m)
            \qquad(f,g\text{ 偶 Schwartz}).
    \quad}                                                            \tag{2}
$$
于是这条切线上的线段缺陷全消，且 03 [单磁压力 (1)](../../20261211-ising-c4-03-even-channel/support/gaussian.md)中所有 $L_X(a)$ 为零。若每枚实际切线上各存在一对这样的截面，即得**完整 Comparator C**。反过来说，若 C 失败，必有一枚切线对每一对 $t<s$ 均有 $A(t,s)>0$。未证明这一正差不可能。单条一般二点上的 (2) 本身不代替端点回归。

## 热波的域

取 $\Re z>0$。当 $\Re(1/z)>1/t$ 时，$e^{h/(4t)} v_z$ 存在且在该开集内全纯。确实在余弦频率 $\ell$ 上将 $e^{-z m^2}$ 的反变换按单位长度用光滑分片分解，正负片对称。第 $n$ 片支在 $|\ell|\le n+2$，余弦变换作为 $m$ 的函数受
$$
       C_N(1+n)^N(1+m)^{-N}
                 \exp\big(-(\max(n-2,0))^2\Re(1/z)/4\big)
$$
上盖，常数在 $z$ 的右半平面紧集上一致。用质量累计量 $\rho_X([0,m])\le C(m^{2\delta_-}+m^{2\delta_+})$ 取二次范数，再按支撑乘 $\exp((n+2)^2/(4t))$，可在严格不等式的紧集上求和。插入任意固定数量的 $h$ 幂及 $z$ 导数亦可。特别 $c\downarrow0$ 时 $v_{t-c}\to v_t$ 在 $H$ 图和 $h$ 图中均成立，后者用任一严格较大的 $t'$ 取权即可。此处及下文 $0<\delta_-\le\delta_+<1/4$。

置 $z=t-c$。当 $c$ 为复数且 $\Re c>0$ 时，上述条件等价于 $t>|c|^2/\Re c$。实 $t=2c>0$ 时，先作 $m\mapsto\sqrt c\,m$ 再分片，频率上限改为 $(n+2)\sqrt c$，即得
$$
                  R(2c,c)\le C(c^{-\delta_-}+c^{-\delta_+}).
                                                                    \tag{3}
$$

## 一族解析收缩

同题核对。03 [临界热核 (1)–(3)](../../20261211-ising-c4-03-even-channel/balance/analytic.md)同期独立得到下面的有限截面解析收缩，且给一般向量的无穷端。本文在有限截面上另取圆盘首系数。

固定 $r=s-t>0$。对 $\Re\lambda>0$ 定义
$$
      Z_{s,t}(\lambda)
          =e^{\lambda h/(4s)} e^{-r H/\lambda} e^{-\lambda h/(4t)} .
                                                                    \tag{4}
$$
这是解析收缩。在 $\lambda>0$ 上取 02 内部热核收缩的时间 $r/\lambda$ 和指数 $\lambda/(4s)$ 就得结论。在虚轴除原点以外三因子全是酉。先把配对两端放在 $h$ 的任意固定有界谱带，左侧指数移到测试上。配对在两闭象限中除原点外连续，原点附近有界，对单位输入和测试其模至多 $e^{C|\lambda|}$，$C$ 可依赖谱带。各象限的 Phragmén–Lindelöf 界把正实轴和虚轴的常数一延到内部。具体在上象限乘 $e^{-\epsilon(e^{-i\pi/4}\lambda)^{3/2}}$，大弧趋零，小弧原上盖趋一，去 $\epsilon$ 即可，下象限相同。

去掉两端谱带，得全空间收缩。左端无界因子按谱截断极限识别，因每一有界左谱带上的表达对任意输入成立，且穷尽时有统一范数上盖。弱解析及局部一致有界给向量解析。趋近虚轴的非零点时先得弱收敛，由极限是酉及收缩性即强收敛。

只要两热波存在，就有 $Z_{s,t}(1)\chi_c(t)=\chi_c(s)$。此式对有限个不同复 $c$ 的任意线性组合同时适用。于是 (1) 第一式对整份 Gram 矩阵成立，结合 (3) 得 $R(t,c)\le C(c^{-\delta_-}+c^{-\delta_+})$ 于 $t\ge2c>0$。

## 精确平方和

以 $\lambda(z)=(1+z)/(1-z)$ 将单位圆盘送到右半平面，置
$$
      F_n=[z^n]\, Z_{s,t}(\lambda(z))\chi_c(t).
$$
径向趋近单位圆时，除 $z=\pm1$ 以外，向量的范数趋于 $\|\chi_c(t)\|$。故 Parseval 与有界收敛给
$$
     \boxed{\begin{aligned}
       R(t,c)-R(s,c)&=\sum_{n\ge1}\|F_n\|^2,\\
       F_1&=2e^{h/(4s)}
          \left(rH v_{s-c}+\frac{h v_{s-c}}{4s}
                         -e^{-rH}\frac{h v_{t-c}}{4t}\right).
     \end{aligned}}                                                   \tag{5}
$$
首项公式先在左侧任一有界 $h$ 谱带求导。右端的负指数在 $\lambda=1$ 附近作用在 $\chi_c(t)$ 上为有界解析，导数的值是 $-h v_{t-c}/(4t)$。中间导数为 $rH e^{-rH}$，换元再乘二，最后由 $F_1$ 已存在去掉左截断。送 $c\downarrow0$ 时括号内在普通范数收敛，指数范数按谱带取上确界即给 (1)，不需要极限波在指数域。

按 t16w [单切线差型](../../20261211-conformal-locality/light/single.md)记
$$
     D(a,b)=4ab\langle v_a,H v_b\rangle-\langle v_a,h v_b\rangle .
$$
取 $a>0$，有
$$
     4\langle v_a,V(t,s)\rangle
            =\frac{D(a+r,t)}{t}-\frac{D(a,s)}s .
$$
由 (1) 即得定量式
$$
      \left|\frac{D(a+r,t)}{t}-\frac{D(a,s)}s\right|^2
           \le 4\|e^{-h/(4s)}v_a\|^2 A(t,s).                        \tag{6}
$$
式中没有乘上趋于无穷的 $R(t,c)$。这在临界指数处是使用圆盘一阶系数的好处。

## 零差的约束

若 $A(t_0,s_0)=0$，由单调性，对任意 $t_0<t<s<s_0$ 也有 $A(t,s)=0$。因此 (6) 左端恒为零。$D$ 在两个正实变量实解析，故
$$
             \frac{D(a+s-t,t)}{t}=\frac{D(a,s)}s
                       \qquad(0<t<s,\ a>0).
$$
固定 $a+s=T$ 可知 $D(T-s,s)/s$ 只依赖 $T$。因 $D$ 在正实参数上实对称，交换 $a,s$ 即得该常数为零。于是 $D$ 恒为零。按单切线等价稿，求导后得偶 Hermite 张成上的等号，再由 Schwartz 连续性得 (2)。在全部切线上得此结论时，所引全律选择的三步同时适用。

**临界指数的核对**　若参考质量为 $m^{2\delta-1}dm$，$0<\delta<1$，取通常的保常数边界径向 Bessel 变换和参考长度，则 $v_z$ 在长度坐标是常数乘 $z^{-\delta}e^{-\ell^2/(4z)}$。直接积分给
$$
        R(t,c)=\|v_c\|^2(1-c/t)^{-\delta}.
$$
故 $R(t,c)$ 按 $c^{-\delta}$ 发散，但 (5) 的整份差为 $O_{t,s}(c^{1-\delta})$。该计算只作参考，未将真实长度按 Bessel 变换对角化。
