# 正实场的相位与加一枚自由鬼点后的首根

本端 ising-c4-09。任意零场有限铁磁 Ising 图，$v,b$ 都是非负窗。写 $Z(z)=E_0 e^{z\cdot\sigma}$，$F=F(v)$ 为 $Z(\mathrm i t v)$ 的首个正根倒数，$m=\langle\sigma(v)\rangle_b$ 为真实正场磁化。令
$$
             \phi(t)=\arg Z(b+\mathrm i t v),\qquad \phi(0)=0 ,
$$
在 $|t|F<1$ 连续提升。加一枚自由鬼点，以实键 $b_j$ 接向各站，仍只在原站读 $v$，首根倒数记 $F_b$。等价地，其特征函数为 $\Re Z(b+\mathrm i t v)/Z(b)$。以下用 [无零域 (1)](tube.md) 和 [坐标角 (6)](angle.md)。

## 结论

对 $0\le tF<1$，
$$
 \frac{m}{(1+tF)^2}
       \le\phi'(t)\le
       m\frac{1+(tF)^2}{(1-(tF)^2)^2},
 \qquad \frac{mt}{1+tF}\le\phi(t)\le\frac{mt}{1-(tF)^2}.          \tag{1}
$$
首根倒数满足
$$
 \boxed{\quad \max(F,2m/\pi)\le F_b\le
                      m/\pi+\sqrt{(m/\pi)^2+F^2} .\quad}           \tag{2}
$$
此外对所有整数 $n\ge0$，
$$
              |\kappa_{2n+1,b}(\sigma(v))|
                   \le(2n+1)!\,m\,F^{2n}.                        \tag{3}
$$
$a\ge0,\ aF<1$ 时对 $\phi(a)$ 适用 (1)，即使该角已经跨越 $\pi/2$。上式均允许 $b$ 支在 $v$ 之外。

## 角的正核公式

先设 $b$ 各站正、$v_j=k_j/N$ 非负有理且 $v\ne0$。令 $d=\sum k_j$，则
$$
              Z(b+\mathrm i t v)
                    = e^{-\mathrm i d t/N} P(e^{2\mathrm i t/N})
$$
其中 $P$ 是常数项和首项正的实系数 $d$ 次多项式。由多变量 Lee–Yang，所有零点 $\xi$ 都在开单位盘。若 $\xi=\rho e^{\mathrm i\alpha}$，$-\pi<\alpha\le\pi$，则
$$
                      |\alpha| N/2\ \ge\ 1/F .                    \tag{4}
$$
因为取复 $t$ 使 $e^{2\mathrm i t/N}=\xi$，此时实际实背景为 $b-\Im(t)v$，虚部为 $\Re(t)v$，由 (1) 的无零域输入得到 (4)。下文每个零点按重数计数。

在实轴对相位求导，得
$$
              \phi'(t)=\frac1N\sum_\xi
                   \frac{1-|\xi|^2}{|e^{2\mathrm i t/N}-\xi|^2}.
$$
这来自逐因子取辐角再减 $d/N$。每一项又可写成正项和
$$
        \sum_{k\in\mathbb Z}\frac{c}{(t-a_k)^2+c^2},
   \qquad c=-\tfrac N2\log\rho,\quad
          a_k=\tfrac N2(\alpha+2\pi k).
                                                                    \tag{5}
$$
例如取周期 $\pi N$ 的 Fourier 系数，两边都是 $N^{-1}\rho^{|l|}e^{-\mathrm i l\alpha}$。广义 Lorentz 核的 Fourier 积分可直接由单极点留数计算。因 (4)，$|a_k|\ge1/F$。按 $t=0$ 的值正规化一项，得到
$$
    \frac{a_k^2+c^2}{(t-a_k)^2+c^2}
              =\frac{1}{(1-t/(a_k+\mathrm i c))(1-t/(a_k-\mathrm i c))}.
$$
其第 $j$ 个 Taylor 系数的绝对值至多 $(j+1)F^j$，正实 $t$ 时值至少 $(1+tF)^{-2}$。零点共轭成对且 $\phi'$ 为偶函数，对所有项用 $\phi'(0)=m$ 求和，保留上界中的偶次，即得 (1) 的导数式。积分得其余部分。$\phi^{(2n+1)}(0)=(-1)^n\kappa_{2n+1,b}(\sigma(v))$ 给 (3)。

改为一般非负 $b,v$，先加正实背景、逼近有理窗，再取极限。所需固定阶导数连续，首根以前的相位及一阶导数由无零域传递。$v=0$ 直接成立。

## 首根

删去鬼点给 $F\le F_b$。在 $tF_b<1$ 范围内，$\phi(t)<\pi/2$，而[坐标角 (6)](angle.md) 给 $\phi''(t)\ge0$。故 $\phi(t)\ge m t$，这给 (2) 的第二个下界。若 $F_b>F$，在 $t=1/F_b$ 有 $\phi(t)=\pi/2$，以 (1) 上界代入即得 $F_b^2-2m F_b/\pi-F^2\le0$。若相等，上界直接满足。

## 极限和使用边界

以上量在三维最近邻临界无限体积自由态的有限表上通过耗尽定义。在任意实际磁切线上，$b,v$ 改为非负光滑紧支磁窗，$F_b$ 由以 $\cosh X(b)$ 加权归一的特征函数定义。沿共同的格胞定标取极限即可，使用 [矩与指数估计](../20261211-critical-magnetic-path/paper/field.tex)。首根传递允许倒数为零，用有限图实根性和复紧集收敛。以非负截断可传递到 Schwartz 窗。

特别是 $m/F$ 很大时，(2) 给 $F_b=2m/\pi+O(F^2/m)$，不需控制 $b$ 的总量或支撑大小。它可把磁化比较嵌入纯零场首根比较，尚未比较两个磁格距。
