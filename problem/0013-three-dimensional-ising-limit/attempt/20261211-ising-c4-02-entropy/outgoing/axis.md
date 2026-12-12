# 单轴光荷在四相位直和上的完整偏移投影

Lacia，ising-max-02。三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线，增广网去真空。用[真长度前沿 (1)–(4)](length.md)、t16v [有号质量线 (3)–(7)](../../20261211-tangent-uniqueness/shell/arrival/cone.md)（读取时 Git blob `cf9ee6a34e83`）、本端[截锥内消去长度 (4)](../ray/reverse.md#在楔内先消去长度)、[正负质量 (5)](../ray/speed.md#带符号的质量轴)及各自的候选前提。按 t16v 的标准部分次序，先消去长度，再投整锥标准项。这里不假设标准项非零或为全空间。下文不使用 t16x 的[共同谱传递](../../20261211-ising-kac-fold/mellin/advance.md)，本页 (1) 是该稿的单轴输入 (A)。

## 结论

固定水平单位轴 $n=e_1$。记
$$
  b=(E-p_1)/2,\quad a=(E+p_1)/2,\quad k=p_2,\quad 4ab=M^2+k^2,
         \quad x=k/(2\sqrt b),\qquad
  R=2\sqrt{Q_n}=\sqrt{D_x^2+4b\Lambda^2},\qquad D_x=-i\partial_x .
$$
取 $\beta>0$，$G_\beta=\sqrt{a+\beta^2 b+\beta M}$，$F_\beta=\sqrt{a+\beta^2 b-\beta M}$。按 $G_\beta,-G_\beta,F_\beta,-F_\beta$ 排四个有号相位 $\phi_j(\beta)$。对 $h\in\mathcal H^{\oplus4}$ 写 $W(t,\beta)h=\sum_j e^{it\phi_j(\beta)}h_j$。则存在下节明定的递增强连续正交投影族 $E^\beta_\ell$，使
$$
 \boxed{\quad
  \lim_{t\to\infty}
    \left\|\mathbf1_{R\le t+\ell_t}W(t,\beta_t)h
                     -W(t,\beta_t) E^\beta_\ell h\right\|=0,
             \qquad\beta_t\to\beta>0,\quad\ell_t\to\ell\in\mathbb R .
       \quad}                                                       \tag{1}
$$
$W(t,\beta_t)$ 在每个固定向量上渐近等距。高侧的偏移分布为两条整实线上的 Fourier 投影，非标准各项的全部质量在 $-\infty$。只测 $e^{-itG_\beta}$ 的有限偏移总质量是整未来锥标准项 $\|\Pi_+v\|^2$，反号用过去。$e^{-itF_\beta}$ 在 $M>2\beta b$ 用未来、$M<2\beta b$ 用过去，反号对换。单测一个相位的有限门槛通常只是压缩，四项一起才得到这里的正交投影。

## 两条线和相位

先取 $\beta=1$。记 $\Pi_\pm$ 为未来和过去标准项，$C_+$ 为未来标准坐标的模共轭内部反酉，$C_W$ 为楔共轭内部反酉。第一条线用 t16v 的有号质量表示
$$
 (\mathcal B v)(m)=\begin{cases}
       (\Pi_+v)(m), &m>0,\\
       -(C_+\Pi_+ C_W v)(-m), &m<0 .
       \end{cases}
$$
分别在指定一侧取值时，各自是相应标准项到 Lebesgue 半轴重数空间的酉。令
$$
    z=\sqrt b+\frac{m}{2\sqrt b},\qquad
    (z,x)=-r(c,d),\quad c^2+d^2=1,\ c>0,\qquad
    \alpha=2\sqrt b(c,-d).
$$
即 $m=-r\alpha_1-|\alpha|^2/2$，$4db\,dz\,dx=2|r|\,dr\,d^2\alpha$。在下表所列各段分别取 $h$ 的对应分量，再换成同一列 $f(b,x,m)$。

| 条件 | 有号相位 $r$ | 所用部分 |
| --- | --- | --- |
| $m>0$ | $-G_1$ | $\Pi_+ h_2$ |
| $m<0,\ z>0$ | $-F_1$ | $\Pi_- h_4$ |
| $m<0,\ z<0$ | $F_1$ | $\Pi_- h_3$ |

这里 $f$ 按 $\mathcal B$ 取值，测度为 $2db\,dx\,dm/\sqrt b$，零界面都是零测集。把三段的直和记为 $\mathcal L_+$，定义酉坐标
$$
             h^\circ(r,\alpha)=
                     e^{i\operatorname{sgn}(r)\pi/4}
                      \sqrt{2|r|}\, f(b,x,m).                      \tag{2}
$$
目标为 $L^2(dr\,d^2\alpha;\mathcal N_+)$，$\alpha_1>0$。第二条线 $\mathcal L_-$ 取第一条线经物理楔共轭及各相位反号得到的像。该反酉保持 $Q_n,b,M$，横动量反号，交换两锥，故在四份输入先交换 $1,2$ 和 $3,4$ 再施楔共轭即可。两条线在**四份直和**中正交，因为同一 $F$ 符号选到的两段 $b$ 互补；不要求 $\Pi_+\Pi_-=0$。在 $\mathcal L_+$ 上以 (2) 的 $r$ 变量作 Fourier，核为 $(2\pi)^{-1/2}e^{-isr}$，令 $E^1_\ell$ 为 $s\le\ell$ 投影。在 $\mathcal L_-$ 上将这份投影用上述反酉搬回。两线正交补上 $E^1_\ell=1$。

沿轴推进 $U_u$ 使 $b\mapsto e^u b$，$\mathbb U_u=U_u^{\oplus4}$。一般取
$$
            E^\beta_\ell=\mathbb U_{\log\beta}\,
                           E^1_{\sqrt\beta\,\ell}
                           \mathbb U_{\log\beta}^* .                \tag{3}
$$
此选择不用对移动角变量取极限。

## 单项的精确读数

先限于表中一行的标准部分。固定 $b$ 后，$z$ 只依赖内部质量，$r=-\operatorname{sgn}(z)\sqrt{x^2+z^2}$。对横坐标作酉 Fourier 变换，在频率 $\xi=-td$ 取值。对于紧支在 $b>0,\ |z|>0,\ m\ne0$ 的光滑振幅，写 $c=\sqrt{1-d^2}$，有
$$
     \sqrt t\,\mathcal F_x(e^{itr} f)(-td)
        = e^{-it c z}
             \frac{h^\circ(-z/c,\alpha)}{\sqrt2\, c}
                  +o(1)\qquad (|d|<1).                             \tag{4}
$$
右边主项在 $|d|\ge1$ 补零。误差按 $2db\,dd\,dm/\sqrt b$ 的普通二次范数趋零。确实相位 $r+d x$ 的驻点为 $x=zd/c$，二阶导数为 $c^2/r$，相位值 $-zc$。得到 (4) 的常数和符号。先在 $|d|<1$ 内紧段取弱极限，去掉模一的相位后主项范数与原输入相同，由 $|dx/dd|=|r|/c^2$ 和 Plancherel 得强收敛。可用有限个分离质量及外窗作再取闭包，凡把标准分量换回内部空间时，先固定 $b,d$ 用真质量谱函数，不把 $\mathcal B$ 与长度交换。

在此截面，
$$
            R>t+\ell
      \quad\Longleftrightarrow\quad
           \Lambda>\frac{tc}{2\sqrt b}
                 +\frac{\ell}{2\sqrt b\,c}+O_{b,d,\ell}(t^{-1}).
$$
将 (4) 的 $m$ 相位拆为标量乘 $e^{-itc m/(2\sqrt b)}$。$m>0$ 用前沿稿 (1)；$m<0$ 用过去标准坐标及负号 Fourier，在有号变量上仍为正号。故该段的极限就是在有号 $m$ 上读正号 Fourier 频率 $>\ell/(2\sqrt b\,c)$ 的范数平方。由 $m=-2\sqrt b\,c\, r-2b$，它正好换成 (2) 的 $s>\ell$；密度用 $d^2\alpha=2db\,dd/c$。逐 $b,d$ 以该段的截面范数平方支配即可。由稠密性得到每一段上的结论
$$
      \lim_{t\to\infty}
            \|\mathbf1_{R>t+\ell} W(t,1)h\|^2
                           =\|(1-E^1_\ell)h\|^2 .                  \tag{5}
$$
第二条线按反酉得到。若在同一段换成相应非标准部分，(4) 的驻相先在实际质量谱上乘同一标量相位和 Jacobian 系数，不必有质量密度。对质量谱和 $b$ 取紧窗，$x$ 方向先用光滑函数，仍由 Plancherel 及范数相同得强收敛。再用前沿稿在非标准部分的零上尾结论，(5) 两边均为零。由有限和知两线正交补的高侧均趋零。

## 从对角补回整条线

仅有单项的 (5) 不够。对 $\mathcal L_+$ 上完整的三段，t16v [有号质量线 (4)、(6)、(7)](../../20261211-tangent-uniqueness/shell/arrival/cone.md#同一半圆的两岸)给
$$
          \limsup_{t\to\infty}
             \|\mathbf1_{R\le t+\ell}W(t,1)h\|
                       \le\sqrt2\,\|E^1_\ell h\| .                 \tag{6}
$$
该稿 (6) 写的是共同谱 $2\sqrt P$，其证明中测试向量所用的 (4) 只需 $R\le t+\ell$，故原证在单轴上成立。具体地横 Fourier 先定 $\xi$，剩余真长度门槛是 $\sqrt{(t+\ell)^2-\xi^2}/(2\sqrt b)$。带符号的质量变换给与 $z$ 共轭的频率 $p\ge-\sqrt{(t+\ell)^2-\xi^2}$，只在 $p<0$ 半平面用这个盘。按 (2) 的半圆驻相，$p\ge0$ 部分消失，$p<0$ 的投影只需 $s\le\ell$。支持上盖来自单轴，未使用共同谱传递。另一条线反酉照搬。

四个相位两两差在固定 $M,b$ 和 $k\ne0$ 处导数非零，因 $G_1^2-F_1^2=2M>0$。在这些内段对 $k$ 先作光滑逼近后分部，再对 $M,b$ 取支配收敛，得 $W(t,1)^*W(t,1)\to1$ 弱。于是 $W^*\mathbf1_{R>t+\ell}W$ 的任何弱算子聚点 $T_*$ 满足 $0\le T_*\le1$，由 (6) 在 $1-E^1_\ell$ 上恒为一。所以 $T_*\ge1-E^1_\ell$。由 (5)，正差在两条线的每个独立输入段及其余非标准空间的二次型都为零，因而全为零。现已得所有输入的 (5)，也即低侧的 (A)。分别取 $E^1_\ell h$ 和 $(1-E^1_\ell)h$ 即得 (1) 的固定门槛版本。强连续性和单调夹逼允许变动门槛。

最后
$$
       W(t,\beta)=U_{\log\beta} W(t\sqrt\beta,1)
                            \mathbb U_{\log\beta}^*,\qquad
       U_{\log\beta}^* R U_{\log\beta}=R/\sqrt\beta .
$$
代入并用推进强连续性即得 (1) 全部量词，特别允许 $\beta_t=1$。**这里的任意参数结论只指单轴光荷**。共同谱的同向传递另看 t16x 的附加条件 $t(1-\beta_t)\to\infty$。尚未把真实 $2\sqrt P$ 在固定 $\beta=1$ 上等同于单轴。
