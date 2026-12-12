# 远圆周的角谱恰好测到短长度质量

固定非空紧伸缩不变集上的一份 02 [磁权 (1)][weight]，$\pi$ 的指数为 $d=1/2+\delta$，$0<\delta<1/4$。采用[盘外磁点 (1)–(5)](outer.md)、02 [参考长度 (2)–(6)][scalar]及所引输入。以 $J$ 表磁权共同等距，$u_s=J[e^{-m^2/(4s)}]$，小写 $m$ 在此为磁质量。记
$$
        \nu(d\ell)
          =\|u_1\|^{-2}\,d\langle u_1,\mathbf1_{\Lambda\le\ell}u_1\rangle,
       \qquad
        R_\pi(w)=\left(\frac{w+1}{2}\right)^\delta
                     \int e^{-(w-1)\ell^2}d\nu(\ell),\qquad w>1 .
$$
不用 $\pi$ 对伸缩不变。只在其支撑上读出结果。

## 精确式

取半径一的实际盘，外点在距圆心 $\sqrt w$ 处。以 $\gamma_{j,X}^-(w)$ 表这枚点的负四分之一次模波在角频 $j\ge0$ 上的范数平方。与[外点稿 (5)](outer.md)一样，只计一个频率方向。则对每个固定 $w>1$，
$$
 \boxed{\begin{aligned}
   \int N_X^-(t,w)d\pi(X)&=\frac{R_\pi(w)}{[2t(w^2-1)]^d}
                                          &&(t>0),\\
   \lim_{n\to\infty}\frac{\Gamma(1+d)}{n^d}
           \sum_{0\le j\le n} w^j\int\gamma_{j,X}^-(w)d\pi(X)
        &=\frac{R_\pi(w)}{(w^2-1)^d},\\
       1&\le R_\pi(w)\le ((w+1)/2)^\delta .
 \end{aligned}}                                                     \tag{1}
$$
任一 $w>1$ 取左端等号，即 $\pi$ 支撑上全部切线按 $d$ 伸缩固定。右端上盖可改为严格小于，依[无零长度](../midpoint/exclude.md)甚至是 $o(w^\delta)$。这一步无速率。

证明。由磁权、伸缩及对数长度的换元，
$$
  \int \|e^{-u\kappa/2}u_{X,u/(w-1)}\|^2d\pi(X)
       =\left(\frac u{w-1}\right)^\delta
                  \|u_1\|^2\int e^{-(w-1)\ell^2}d\nu(\ell).
$$
磁质量测度为 $m^{2\delta-1}dm/(2\pi\Gamma(2\delta))$，所以
$\|u_1\|^2=2^{\delta-1}\Gamma(\delta)/(2\pi\Gamma(2\delta))$。代入外点稿 (2) 后用 $\int u^{d-1}e^{-2tu}du=\Gamma(d)/(2t)^d$ 和倍增式得第一行。所有谱配对可以先用正实时空磁窗和实参数投影读取，取点时的可测性由外点稿 (3) 与单切线图的可数局域逼近得到。

在外点稿 (5) 的证明中取 $R=\sqrt n$。按磁权，将物理半径 $R$ 换为一时每项范数平方的积分恰多出 $R^{-2d}$。极限可在积分后取，因为 (3) 的收缩给出 $K_X(2\sqrt{t(w-1)}+o(1))$ 的点态上盖，对 $w>1,t>0$ 固定时一致有界。故
$$
       n^{-d}\sum_{j\ge0}w^j\int\gamma_{j,X}^-(w)d\pi(X)\,\delta_{j/n}
        \longrightarrow
           \frac{R_\pi(w)}{(w^2-1)^d}\frac{u^{d-1}}{\Gamma(d)}du
$$
弱测于有界区间。取 $[0,1]$ 即第二行。此处半径换元后的量可以都用外正则盘；开盘按外点稿末段得到相同极限。

由参考长度单向支撑，每个 $\ell$ 处真长的上尾概率至多为参考上尾。参考侧 $u_1$ 的长度平方有形状 $\delta$、率二的 Gamma 律。故 $R_\pi\ge1$。权严格递减，一次等号即全部上尾相等。用 02 [单列等号 (1)–(2)][threshold]得长度双向交织及固定性。上界由 $\nu$ 为概率及无零长度给出。

## 与全一系数的分界

以下三条等价。
* $R_\pi(w)$ 在 $w\to\infty$ 有界。
* $\nu([0,r])=O(r^{2\delta})$ 于 $r\downarrow0$。
* 对某一个 $t>0$，$\int N_X^-(t,w)d\pi(X)=O(w^{-2d})$。

首条推第二条取 $w=1+r^{-2}$。反向将 $0<\ell<1$ 按 $\ell\sqrt{w-1}$ 二幂分档，尾用指数。第三条由 (1)。任何一条成立，按[红外磁测试 (4)](../light/residue.md)有一枚固定阶系数 $c_j$ 在支撑上不恒为一。

采用 07 [全正虚度比 (1)–(2)][sector]及 t16x [质心窄窗 (1)–(3)][central]，还能将第一条放宽成
$$
                    \liminf_{w\to\infty}R_\pi(w)<\infty .           \tag{2}
$$
事实上若全部 $c_j=1$，在质心窄窗稿中取位置权次数零，测试 $u_1$。它在质量任意固定正阶图上一致有界且与磁点接触有一致正下界。取 $r=(w-1)^{-1/2}$，该稿 (3) 给
$r^{-2\delta}\nu([0,r])\to\infty$，因而 $R_\pi(w)\to\infty$，与 (2) 矛盾。这里没有把某一条长度平方指数图擅自换为线性指数图。

## 与实点短距比较的区别

当 $w$ 充分大时，02 [远点 (1)][remote]及[连续盘 (1)–(2)][dual]给出未加权的全体角频平方和至多为 $C K_X(\sqrt w)^2$。用的是内盘半径一、外点半径 $\sqrt w$。对变半径的开盘可先用略大盘作上盖，极限常数不变。该结论只控制
$\sum_{j\ge0}\gamma^-_{j,X}(w)$，而 (1) 要求的是按 $w^j$ 放大后再求首 $n$ 项的增长率。即使实点已有正确幂，形式上仍可给很大的 $j$ 添上 $w^{-j}j^{d-1}$ 乘任意固定系数的尾，几乎不动未加权的和。因此需补角向传递的精确倍率或等价的复位移上盖。非零系数缺口与非零内段压力能否共存，仍取决于 06 [异点判据 (1)–(3)][annulus]一类额外条件。

[weight]: ../../20261211-ising-c4-02-entropy/weight.md
[scalar]: ../../20261211-ising-c4-02-entropy/scalar.md
[threshold]: ../../20261211-ising-c4-02-entropy/loss/threshold.md
[sector]: ../../20261211-ising-c4-07-radial-comparison/pole/sector.md
[central]: ../../20261211-ising-kac-fold/generator/central.md
[remote]: ../../20261211-ising-c4-02-entropy/front/remote.md
[dual]: ../../20261211-ising-c4-02-entropy/front/dual.md
[annulus]: ../../20261211-c4-06-exterior-response/invariant/annulus.md
