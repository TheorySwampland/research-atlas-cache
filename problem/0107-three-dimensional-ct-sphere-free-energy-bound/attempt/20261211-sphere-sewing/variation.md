# 动能指数的线性响应与四点对数矩

**状态**　这是对 [长程插值](ising.md) 的另一项条件推导。先不求混合奇谱，通过同一个 $\phi$ 四点函数表示 $1/(b R)$ 及它随 $x$ 的导数。下文区分纯积分恒等式与物理上的切向变分。后者需要重整化输入，不能只靠自由能的一阶变分公式推出。

## 表述

在 $1/2<x<3/4$，写 $y=3-x,\ s=y-x,\ S=4\pi$。沿用 [ising.md](ising.md) (1)–(2) 的 $K_0<0,\ b=-\pi^4 K_0/6$、固定动能场 $\varphi$ 和两点振幅 $R>0$。令 $\phi=\varphi/\sqrt R$，$n$ 是单位三维向量，定义
$$
G(z)=\langle\phi(0)\phi(n)\phi(z)\phi(\infty)\rangle,\quad
P(z)=G(z)-1,\quad r=|z|,\quad l=|z-n|.
$$
四点函数随 $x$ 变，式中常省略这一参数。要求欧氏共形协变、相同标量交叉、正的径向谱以及 [一阶矩](first-moment.md) 所用的收敛条件。取离散局部有限的标准三维酉谱。非恒等标量满足 $e\ge2x$，零角动量没有能量三的权重。维数一的标量已排除，矢量通道也没有低于或等于二的权重。

以 $\operatorname{FP}$ 表示先按 $|z|<T$ 积分再取 $T\to\infty$ 的常数项，所有非零幂乘对数的项都减去。写
$$
h(x)=H_x'(y),\qquad
L(x)=\frac1{2S}\int_{\mathbb R^3}P(z)\log^2(r/l)\,d^3z ,
$$
$H_x(w)$ 是 [ising.md](ising.md) (4) 的频率函数，撇号只对 $w$ 求导。$L$ 绝对收敛。如果再有铁磁极限的两项比较 $0\le P(z)\le r^{-2x}+l^{-2x}$，则 $0\le L\le L_{\mathrm{GFF}}$，右边取广义自由场的 $P$。收敛性只用到 $P=O(r^{-2x})$ 于无穷远、$\log(r/l)=O(1/r)$ 及两处有限碰撞的幂次界。

**结论**　在下一节的变分输入下，
$$
\boxed{\displaystyle
 H_x(y)=0,\quad h(x)=\frac{\pi^2}{96\,b(x)R(x)},\quad
 -\frac{dh}{dx}=\frac1S\operatorname{FP}\int_{\mathbb R^3}
 P(z)\log r\log l\,d^3z=H_x''(y)-L(x).
}
\tag{1}
$$
首两式与 [ising.md](ising.md) (8) 一致。第三式左边同时对四点数据和频率 $y=3-x$ 求全导数，右边的 $H_x''$ 固定四点数据。若只给出首两式，这个区别使第三式仍含有非平凡信息。下文没有对 $\phi\times\phi$ 谱逐项求 $x$ 导数。

## 变分输入

定义动能指数平移 $\eta$ 的插入
$$
\begin{aligned}
\mathcal P_x(\eta)&=\int d^3u\,d^3v\,
 |u-v|^{-2y+2\eta}
 [\langle\phi(0)\phi(n)\phi(u)\phi(v)\rangle-|u-v|^{-2x}],\\
B_x(\eta)&=-\frac12 K_0(x+\eta) R(x)^2\mathcal P_x(\eta).
\end{aligned}
\tag{2}
$$
积分按下节的解析有限部分定义。它对应于向动能加入 $\frac12\varphi K_{x+\eta}\varphi$ 的线性响应。减项来自配分函数分母。

所用物理输入为 $\mathcal P_x$ 在 $\eta=0$ 正则，且在分支的内点有
$$
\boxed{\displaystyle
R'(x)-2R(x)\log d
=\left.\frac{d}{d\eta}\big[d^{2\eta}B_x(\eta)\big]\right|_{\eta=0}
\quad(d>0).
}
\tag{3}
$$
$d$ 是两个外点的距离。等式可只要求几乎处处成立，积分微分不等式时另要求所用函数局部绝对连续。左侧为 $\partial_x\langle\varphi(0)\varphi(d n)\rangle$ 乘 $d^{2x}$。右侧先作线性响应，再对动能核的指数求导，$d^{2\eta}$ 来自齐次度。不能先把 $\eta$ 置零。

(3) 的一个充分条件是实际切向变分由该动能插入及局域插入之和给出，且采用本文有限部分时局域项不贡献 $d^0$ 与 $d^0\log d$ 两项。例如只余有限个维数 $e\ne3$ 的局域标量，外腿无独立有限重定义，每个积分按齐次处方只产生 $d^{3-e}$（可伴对数），则比较线性无关的距离幂次即可。若有额外的维数三插入、外腿接触重定义，或正则化更换引入同次数项，就须单独计算。不存在某个恰好边缘的传递标量，并不足以自动验证这些要求。[Fraser-Taliente 2604.15420v1](https://arxiv.org/abs/2604.15420v1) 的自由能一阶变分涉及局域算符的一点函数，而这里涉及它们与两个外腿的相关函数。没有把 (3) 当成该文的结论。

## 模去转动与伸缩

先对 $\mathcal P_x(\eta)$ 的被积式作变量代换，再据所得式指定解析处方。反演
$$
\iota(z)=n+\frac{z-n}{|z-n|^2}
$$
固定 $0$，交换 $n$ 和 $\infty$。若理论只在保向变换下给出共形协变，可复合固定 $n$ 的横向反射。四个标量的相关函数只用两交比。写 $U=\iota(u), V=\iota(v)$。由雅可比和四条腿的权重，额外因子为 $|U-n|^{-2\eta}|V-n|^{-2\eta}$，其余四点函数外腿移到 $0,\infty$。

取 $U=\rho O n,\ V=\rho O t$，$O$ 取归一 Haar 旋转，同时对 $t$ 积分。引入绕 $n$ 的冗余转动并取平均不会增加常数。径向及角向因子为
$$
S\frac{d\rho}{\rho}\,dO\,\rho^{2\eta}
 |\rho O n-n|^{-2\eta}|\rho O t-n|^{-2\eta}.
$$
令 $w=\rho^{-1}O^{-1}n$，这给出
$$
M_\eta(t)=\int_{\mathbb R^3}
\frac{|w|^{2\eta-3}}{|w-n|^{2\eta}|w-t|^{2\eta}}\,d^3w.
\tag{4}
$$
剩余的 $t$ 积分含 $|t-n|^{-2y+2\eta}[G(t)-|t-n|^{-2x}]$。再作 $t=\iota(z)$，得到
$$
\mathcal P_x(\eta)=\operatorname{FP}\int_{\mathbb R^3}
P(z)\,l^{-2\eta} M_\eta(\iota(z))\,d^3z .
\tag{5}
$$

规定在 (5) 上作解析延拓。可以先用 $\max(1,r)^{-\sigma}$ 乘被积式，在 $\Re\sigma$ 大、$0<\Re\eta$ 小的区域从绝对收敛积分出发，再在 $\sigma=0$ 取值。也可在 (2) 里插入同一交比调节器后做上述变量代换，因为 $r=|t|/|t-n|$，其中 $|t|=|V|/|U|,\ |t-n|=|U-V|/|U|$。这里没有要求原始未减的 (2) 存在同时控制所有碰撞的单一 $\eta$ 收敛带。

## 权重的一阶展开

对固定 $t\ne0$、$q=|t|$，定义
$$
\Phi(q)=\int_{\mathbb R^3}\frac{d^3w}{|w|^3}
\left(\log|w-t|-\mathbf 1_{|w|<1}\log q
-\mathbf 1_{|w|\ge1}\log|w|\right).
$$
$\Phi$ 只依赖 $q$。在 (4) 中将 $|w|<1$ 的首项 $|w|^{2\eta-3}q^{-2\eta}$ 和 $|w|>1$ 的首项 $|w|^{-2\eta-3}$ 减出，余项在 $\eta=0$ 正则且为零。于是
$$
M_\eta(t)=\frac{S}{2\eta}(1+q^{-2\eta})
 -2\eta\,[\Phi(1)+\Phi(q)]+O(\eta^2).
$$
对 $\log|w-t|$ 先减 $\log\max(|w|,q)$，以 $w=q w'$ 换元，积分为 $\Phi(1)$。剩余的径向积分在 $1,q$ 之间，等于 $S\log^2 q/2$。这正好消掉首项展开里的二次对数，故
$$
M_\eta(t)=\frac S\eta-S\log q-4\eta\Phi(1)+O(\eta^2).
$$
因 $|\iota(z)|=r/l$，乘 $l^{-2\eta}$ 后得到
$$
\boxed{\displaystyle
l^{-2\eta}M_\eta(\iota(z))
=\frac S\eta-S(\log r+\log l)
+\eta\big[2S\log r\log l-4\Phi(1)\big]+O(\eta^2).
}
\tag{6}
$$
特别是一次系数里只剩混合对数及常数。

### 延拓与积分的次序

这里说明在 (5) 中可以使用 (6)。所需邻域可依赖 $x$。对 $0<|\eta|\le c$、$c$ 充分小，以下各界也可只在小圆周 $|\eta|=c$ 上使用，以 Cauchy 积分取 Laurent 系数。

* $t$ 靠近 $n$ 时，(4) 的两端减项后对 $t$ 有二阶一致控制。碰撞部分的绝对值至多需要积 $|w-n|^{-2c}|w-t|^{-2-2c}$，当 $4c<1$ 时由 Hölder 不等式一致有界。远离碰撞处直接对减项后的积分求导即可。
* $q\to0$ 时，将径向积分分在 $|w|<q/2$、$q/2\le|w|\le2q$、$2q<|w|<1/2$ 及其余部分。第一段用首项减法，余式多一个 $O(|w|/q)$，第二段按 $w/q$ 缩放，第三段有至多对数增长，余段有界。这样所得界至多是 $C_c(q^{-4c}+|\log q|+1)$。$q\to\infty$ 的情形也可用 $w\mapsto w/|w|^2$，得 $M_\eta(t)=q^{-2\eta}M_\eta(t/q^2)$。因此 $z=0,n$ 附近只多任意小幂及对数，仍然局部可积。
* $r\to\infty$ 时，$\iota(z)=n+O(1/r)$。由第一项，权重可写成 $r^{-2\eta}$ 乘常数、一次球谐除以 $r$ 和 $O(r^{-2})$ 的和。常数项与 $P$ 的零角动量谱配对。有限多个低能项给出分母 $E+2\eta+\sigma-3$，其余可绝对积分。$E=3$ 没有权重，故这些分母在原点附近均无极点。一次球谐项只配对矢量谱，最低能量严格大于二。最后的余项可积，因为 $2x>1$。这也说明所用 $\sigma$ 有限部分和径向截断常数项一致。

上述幂次展开只在 $r$ 一致大于一的区域使用。在 $r=1$ 附近的标量二点相遇可积，不需把高能尾项在碰撞点逐项展开。

## 读出两个导数

在有限部分意义下有
$$
\frac1S\operatorname{FP}\int P(z)\log^j r\,d^3z=H_x^{(j)}(y),\qquad j=0,1,2.
\tag{7}
$$
这是因为 $r<1$ 的零角项为 $p_E r^{E-2x}$，而 $r>1$ 为 $p_E r^{-E}$。常数 $1$ 在这种处方下对三个积分都给零。$r$ 和 $l$ 在 (7) 可交换。用 $G(z)=G(n-z)$ 后两个截断球只在远端壳层相差，其厚度为 $n\cdot\widehat z+O(1/T)$。标量的首项角平均为零，剩下的标量误差为 $O(T^{1-2x}\log^j T)$，矢量能量严格大于二，其它自旋按酉界更高，壳层差趋零。

用 (6)–(7)，$\mathcal P_x$ 在 $\eta=0$ 无极点要求 $H_x(y)=0$，并使 $\Phi(1)$ 项消失。写 $M=S^{-1}\operatorname{FP}\int P\log r\log l$，则
$$
\mathcal P_x(\eta)=-2S^2 h(x)+2\eta S^2 M+O(\eta^2).
$$
在 (3) 比较 $\log d$ 和常数项，
$$
-R=K_0 R^2 S^2 h,\qquad
R'=S^2 R^2(K'_0 h-K_0 M).
$$
对第一式的 $h=-1/(S^2 K_0 R)$ 求导，第二式给出 $-dh/dx=M$。最后用 $2\log r\log l=\log^2 r+\log^2 l-\log^2(r/l)$，即得 (1)。

### 广义自由场检验

$P=r^{-2x}+l^{-2x}$ 时，由 (7)，$h=S^{-1}\operatorname{FP}\int l^{-2x}\log r$，因为 $\int r^{-2x}\log r$ 的常数项为零。微分并用交换对称性给出 $-dh/dx=M$。首两式由 $H_x(w)=1/[S k(w)]$ 直接核对。这一检验用于确定符号与归一化，并没有证明相互作用分支的 (3)。

## 微分不等式

对 $p_E$ 有贡献的零角态写
$$
A_E=\frac1{E-3}+\frac1{E+s},\qquad
q_E=\frac1{E-3}-\frac1{E+s}.
$$
于是
$$
H_x(y)=\sum p_E A_E,\qquad
h=\sum p_E A_E q_E,\qquad
H_x''(y)=\frac h y+2\sum p_E A_E q_E^2 .
$$
最后一步用 $q_E=2y/[(E-3)(E+s)]$。$E=0$ 及 $E>3$ 给 $A_E>0$，非恒等的 $E<3$ 给 $A_E<0$。任取实 $k$，从 (1) 得
$$
\boxed{\displaystyle
-h'(x)=\left(\frac1y+4k\right)h-L
+2\sum_E p_E A_E(q_E-k)^2 .
}
\tag{8}
$$
该式允许逐项丢弃高能正项，而不需要给出它们离三的最小距离。

例如只保留恒等和一个相关标量 $\epsilon$ 的整族，假定无其它 $E<3$，将保留项的 $\sum p_E A_E,\ \sum p_E A_E q_E,\ \sum p_E A_E q_E^2$ 分别记为 $-m,b_1,b_2$。也可以只保留该标量的前几层和恒等。于是 $m\ge0$。用 $k=(h-b_1)/m$，$m>0$ 时
$$
-h'\ge h/y - L +2 b_2+2(h-b_1)^2/m.
\tag{9}
$$
若 $m=0$ 则其余所有高能权重为零，$h=b_1$。本式对任何一组含所有负项的保留集合都成立。由于 $L$ 有独立的高斯上界，这提供了只用 $\phi\times\phi$ 径向谱研究球面积分的方法。要给实际 Ising 作证，尚需核定切向变分，控制相关偶标量参数，并使微分比较积分达到定量阈值。
