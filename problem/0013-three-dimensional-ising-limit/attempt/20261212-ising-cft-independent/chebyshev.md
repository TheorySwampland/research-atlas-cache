# 由中央段和吸收正性得到角动量的指数矩

取[小转移割面 (5)](corner.md)和[全能量角吸收 (1)–(3)](absorption.md)。固定 $s_0>4m^2$ 在阈值小域内，使该点上下的重叠成立。则有固定 $N,c>0$，
$$
     \boxed{\qquad
         \int_{s_0}^\infty \frac{ds}{s^N}
            \sum_{n\in 2\mathbb Z}
                      e^{c |n|/\sqrt s} I_n(s)<\infty .
                  \qquad}
 \tag{1}
$$
以下先处理小实**负**转移，对正转移的延拓最后由正系数得到。方法属于用部分波正性扩大解析域的思路，可对照 André Martin，[Extension of the Axiomatic Analyticity Domain of Scattering Amplitudes by Unitarity II](https://cds.cern.ch/record/346322/files/CM-P00057272.pdf)。本页给二维空间的 Chebyshev 计算，特别核实移动的交叉中心和初始有限次减法。

## 谱积分与有限多项式

记 $s_c=2m^2-t/2$，$z=s-s_c$，$r=s'-s_c$。对充分小实 $t\le0$，取右切口虚部
$D(s',t)=\operatorname{Im} A(s'+i0,t)$。
它在 $s'\ge s_0$ 由[吸收 (3)](absorption.md)的正和上盖，因而绝对值除以 $s'^3$ 可积。在 $4m^2<s'<s_0$ 由[阈值小域 (1)](corner.md)有实、虚两侧解析差，按端点的对数幂可积。定义
$$
           Q(s,t)=\frac{2z^2}{\pi}
             \int_{4m^2}^\infty
                        \frac{D(s',t)}{r(r^2-z^2)}\,ds'.
 \tag{2}
$$
则 $A-Q$ 为 $z$ 的实偶多项式，次数上界可与 $t$ 无关。暂不要求它是常数。

给出证明。$Q$ 在两侧有与 $A$ 相同的跳跃，直接将核写成
$$
          \frac{2z^2}{r(r^2-z^2)}
                       =\frac1{r-z}+\frac1{r+z}-\frac2r .
$$
只在局部取奇部，远区保留原式。在右切口的上减下即 $2i D$，左侧由交叉对称相反。端点处，(1) 型对数上盖使 $A$ 的上下边界在小邻域按局部可积函数给出，含端点，不留单点分布。$Q$ 的局部 Cauchy 变换在整个实线按分布取跳，源测度在端点也没有原子。$A$ 在实间隙为实，$Q$ 同样。因此 $A-Q$ 的上下边界为相同温和分布。

这里有全轴的统一多项式界，其中 $A$ 用[割面稿末段](corner.md#与高能割面拼合)，$Q$ 用 (2)，在非实 $s$ 上以 $(1+|s|+|\operatorname{Im}s|^{-1})^M$ 为上盖，$M$ 可固定。对 $A-Q$ 沿水平线配 Schwartz 测试，按高度求任意阶导数可送到测试实导数，故如[限制稿](restriction.md#斜管给出的-fourier-方向)的 Taylor 积分估计有共同有限阶分布边缘。取实坐标 Fourier 变换，在每个紧频带内，Cauchy–Riemann 方程使高度 $y$ 的变换为边缘乘 $e^{-\xi y}$。上半域只有 $\xi\ge0$，否则用固定负频紧片测试乘 $e^{\xi y}$ 再令 $y\to\infty$，与多项式上盖矛盾。下半域反之。故共同边缘的 Fourier 支撑只有零点，点支撑分布的阶数由上述统一有限阶上盖控制。因此 $A-Q$ 在上下半域为同一个多项式。交叉与实性给实偶。此论证不把未知的高能上盖直接取成两次减法。

取整数 $k\ge1$ 使 $2k$ 严格高于上述次数，$N=2k+1$。在中央点展开 (2)，得
$$
             [z^{2k}] A(s_c+z,t)
                  =\frac2\pi\int_{4m^2}^\infty
                        (s'-s_c)^{-N} D(s',t)\,ds' .
 \tag{3}
$$
左边在 $t=0$ 附近全纯。右边低能 $s'<s_0$ 段也有此性质，因为上下边缘各由 (4) 型阈值级数给出，按 $t$ 全纯、按端点一致可积，虚部在复变时用两边差除 $2i$。于是高段在 $t\le0$ 所定义的函数有中央全纯延拓。

## 移动权的正矩递推

改记 $u=-t\ge0$，$a=s-2m^2$，$b_s=2/(s-4m^2)$。按 (3) 去掉低段及常数得到
$$
     H(u)=
       \int_{s_0}^\infty
            (a-u/2)^{-N}
              \sum_n I_n(s)T_{|n|}(1-b_s u)\,ds .
 \tag{4}
$$
$H$ 在 $u=0$ 有收敛幂级数。写
$$
      T_j(1-x)=\sum_{l=0}^j(-1)^l t_{jl}x^l,\qquad
                  t_{jl}=T_j^{(l)}(1)/l!\ge0
$$
并在 $l>j$ 取零。对 $0\le x\le2$，有
$$
   0\le(-1)^l\left(T_j(1-x)-
                    \sum_{i<l}(-1)^i t_{ji}x^i\right)
                             \le t_{jl} x^l
                       \qquad(l\ge1).
 \tag{5}
$$
确实对每阶 $i$，$|T_j^{(i)}(y)|\le T_j^{(i)}(1)$ 于 $-1\le y\le1$。为验证此式，写 $y=\cos\varphi$，一次导数为 $j\sin(j\varphi)/\sin\varphi$，是非负系数的余弦和，故反复求导仍如此。上盖用 $l$ 阶余项公式。下盖先用 $l-1$ 阶导数不超过端点值，积分回去。$l=1$ 时仅用 $T_j\le1$。注意原多项式可能取负值，只在扣去先前项后使用该符号。

令
$$
          M_l=\int_{s_0}^\infty a^{-N}
                        \sum_n I_n(s)t_{|n|,l} b_s^l\,ds .
$$
$M_0<\infty$。归纳证明 $M_l<\infty$，并有 $M_l\le C^{l+1}$。先将 (4) 中的 Chebyshev 因子换成低于 $l$ 的截断，得 $H_{<l}$。由归纳假设这是全纯函数，权
$(1-u/(2a))^{-N}=\sum_{j\ge0}k_j(s)u^j$
在固定圆内的系数上盖为 $C_0^j$，$k_0=1$。$H-H_{<l}$ 的次数至少为 $l$，因为先前各阶在前次归纳中已识别（$l=1$ 用常数值）。用 (5) 及 Fatou 于
$(-1)^l(H-H_{<l})/u^l$，
得 $M_l$ 有限。由 (5) 上盖再用支配收敛，得到这个极限恰为 $M_l$。这也完成下一步所需的系数识别。于是
$$
            M_l\le |[u^l]H|+
                              \sum_{i<l} C_0^{l-i} M_i .
$$
因 $H$ 全纯，取充分大的 $C$ 即得指数上盖。特别没有将对 $s_c(t)$ 的微分漏掉，也未假定高段逐项对 $t$ 可微。

令 $\delta>0$ 充分小，按非负级数求 $\sum_l\delta^l M_l$，得到
$$
   \int_{s_0}^\infty a^{-N}\sum_n I_n(s)
       \cosh\!\left(|n|\operatorname{arcosh}(1+b_s\delta)\right)ds
                                  <\infty .
$$
$\operatorname{arcosh}(1+b_s\delta)\ge c/\sqrt s$，所以得 (1)。
