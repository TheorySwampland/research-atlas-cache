# 复次数的角移与对数变量的单侧压缩

沿用[固定质量窗 (1)–(6)](window.md)的实际切线、增广网及相应候选前提。这里仅用该稿中单磁列上的 Jacobi 首项，不用[低质量系数](casimir.md)的短长度首项，也不用任何谱宽上盖。记 $t=\log Z$，$Z=\sqrt P$，$D_\pm=D_1\pm i D_2$，$D_\pm$ 与 $t$ 强对易，$D_+^*D_+=D_-^*D_-=|D|^2\le1$。普通角 $e^{im\phi}$，$l=|m|$。全部向量去真空。

## 单侧压缩的结论

<!-- dag
id: mirror-mellin-shift
claim: 从任一有界质量段上的单磁波和角 m 的最高 Hankel 行取对数坐标 y。该压缩的伴随从 y 到真实 t=log Z 只走 y≤t。用指数 e 的负 κ(t−y) 次幂再压缩后，κ 趋正无穷时，对全部固定输入，D_+ 作用于 m 行与 m+1 行之差趋零，推进和能量速度偏差也强趋零。普通质量谱即可，未预设时间轴有限宽或二点纯幂。
use: [mirror-mass-window, ../../20261211-ising-c4-02-entropy/front/hankel.md, ../../20261211-ising-c4-02-entropy/front/velocity.md#链式与强极限]
-->

在真实 Hilbert 空间上取单磁投影的第 $m$ 行 $p_{\operatorname{sgn}m}^l F_m(M,E)$。置
$$
 \begin{aligned}
       G_m(M,h)&=\mathcal A_{2l}\,[x^l F_m(M,M+x)](h),\\
       (T_m v)(M,y)&=(-1)^m\sqrt2 e^y G_m(M,e^{2y}) .
 \end{aligned}
$$
$\mathcal A_{2l}$ 用核 $J_{2l}(2\sqrt{h x})$。由[各角行稿](mode.md#从质量对角到全条射线)中取零质量**以前**的范数界，$T_m$ 是到 $L^2(d\rho_X\,dy)$ 的有界压缩，范数至多一，$m=0$ 时在单磁零角上等距。这里仅用 $x^l\le(x^2+2Mx)^{l/2}$。由 02 [Hankel 带 (3)][hankel]，对一切实 $r$，
$$
            \mathbf1_{t\le r}T_m^*=\mathbf1_{t\le r}T_m^*
                                                \mathbf1_{y\le r}.
$$
对 $\kappa>0$ 定义压缩
$$
       R_m(\kappa)= e^{-\kappa t}T_m^* e^{\kappa y}.
$$
先作用在 $y$ 有紧支撑的输入上。它延成范数至多一的算子。则对所有 $u\in L^2(d\rho_X\,dy)$ 及每个固定 $m$，
$$
 \boxed{\quad
        \|D_+ R_m(\kappa)u-R_{m+1}(\kappa)u\|
           +\|(1-|D|^2)^{1/2}R_m(\kappa)u\|
                     \longrightarrow0\quad(\kappa\to\infty).
       \quad}                                                       \tag{1}
$$
后一项改用 $1-4V_0$ 的平方根也成立。由 12 [定向比较 (1)][compare]即可。没有得到 $R_m(\kappa)u$ 自身的范数下盖，特别允许弱极限和强极限都是零。

## 延拓次数

取 $w\in L^2(d\rho_X)$ 支在 $0<M\le B$，置
$$
     H_{\nu,l}(x)=\sum_{q\ge0}
       \frac{(\nu+1)_q(2x)^q}
         {q!(\nu+l+1)_q(2\nu+2)_q},
                   \qquad a=\Re\nu>-1/2 .
$$
在 $x$ 的任一紧段上，$|H_{\nu,l}(x)|\le C$，
$|H_{\nu,l}(x)-1|\le C/(1+|\nu|)$，直接比较每个上升阶乘。定义以 $\nu$ 全纯变化、在每个 $Z$ 有上端的带上相容的 Riesz 向量 $C_{\nu,m}$，
$$
      \langle C_{\nu,m},v\rangle
        =(-1)^m\int d\rho_X(M)\,\overline{w(M)}
                  \int_0^\infty h^{\bar\nu} H_{\bar\nu,l}(Mh)
                                                 G_m(M,h)\,dh .
$$
内积第二项线性。若 $0<r\le R$，则
$$
        N_m(r):=\|\mathbf1_{Z\le r}C_{\nu,m}\|^2
             \le C_{R,B}\|w\|^2\,\frac{r^{4a+2}}{2a+1}.             \tag{2}
$$
用 $h\le r^2$ 与 Cauchy 即得。在紧子域上 $h$ 的对数次幂也可积，故各截断是通常向量值全纯函数。

在整数 $j\ge l$，$C_{j,m}$ 是[固定质量窗 (1)](window.md)的 Riesz 向量乘
$(-1)^j (j-l)!(j+l)!$。确实将
$x^l F_m(M,M+x)=\int J_{2l}(2\sqrt{hx})G_m(M,h)dh$
代入该稿的 Rodrigues 正平均，先根据幂级数取 $j-l$ 次导数，余下第 $q$ 项含 $(1-u)^q$。按 $(1-u^2)^j du$ 归一平均得 $2^q(j+1)_q/(2j+2)_q$，恰给 $H_{j,l}$。

令 $L=iK_1$。按[相邻行稿 (4)](shift.md#反厄米性给出的精确配对)，在有限带测试上有
$$
       \boxed{\quad
        L C_{\nu,m}
           =\tfrac12(\nu-m) C_{\nu,m+1}
                    +\tfrac12(\nu+m) C_{\nu,m-1}.
               \quad}                                               \tag{3}
$$
先对全部充分大的整数 $\nu=j$，由固定质量窗的变换及上段的阶乘比例即得。测试 $v$ 属于 $L$ 的定义域且在一枚固定共同有限带，$Lv$ 仍在原带，由小推进后将带上端降回来。把 (3) 两边与 $v$ 配对，左边把 $L$ 移到 $v$，用向量放在第二槽的形式读全纯性。取足够大的 $r$ 覆盖该带，差乘 $r^{-2\nu}(2+\nu)^{-1}$ 后在 $\Re\nu>0$ 有界，由 (2) 即得。正整数的零点迫使该差为零。具体地，若非零，选实 $c>0$ 使其在 $c$ 非零，用 $(\nu-c)/(\nu+c)$ 送到单位盘，逐个除去有限个零点的 Blaschke 因子后最大模给在 $c$ 的模至多上盖乘 $\prod_j |(j-c)/(j+c)|$，无穷积为零。再由全纯唯一性扩大至 $\Re\nu>-1/2$。因此对 $f\in C_c^\infty(\mathbb R)$，$f(t) C_{\nu,m}$ 属于 $L$ 的定义域，且
$$
       L(f C_{\nu,m})=f L C_{\nu,m}
                          +\tfrac12 f'(t)D_1 C_{\nu,m}.
$$
确实对任一生成元域测试先乘 $f$，得到可用于 (3) 的有限带测试，另用 02 [有界链式][velocity]和反厄米性。

## 无须除以累积谱量的估计

令 $b=\Im\nu,\ p=4a+2$，写 $dG$ 为 $C_{\nu,m+1}$ 对 $D_+ C_{\nu,m}$ 的交叉谱量，变量 $t$。照[相邻行稿 (5)](shift.md#反厄米性给出的精确配对)用 (3) 和反厄米性，得
$$
        dG=2\left[(\nu-m)N_{m+1}(e^t)
                       +(\bar\nu+m+1)N_m(e^t)\right]dt .             \tag{4}
$$
零端常数由 (2) 消去。特别 $\Im dG=2b(N_{m+1}-N_m)dt$。取非负实 $\phi\in C_c^\infty(\mathbb R)$，写
$$
         u_m=\sqrt{\phi(t)}\,e^{-(2\nu+1)t} C_{\nu,m}.
$$
用 (2)、(4) 和分部积分有
$$
 \begin{aligned}
   &\|D_+u_m-u_{m+1}\|^2+\langle u_m,(1-|D|^2)u_m\rangle\\
    &\quad=\int e^{-pt}\big[
         -\phi'(N_m+N_{m+1})
            +2(2m+1)\phi(N_{m+1}-N_m)\big]dt\\
    &\quad\le \frac{C_{\phi,B,m}}{2a+1}\|w\|^2 .
 \end{aligned}                                                       \tag{5}
$$
此处 $N$ 都在 $e^t$ 读，且 $p=4a+2$ 恰抵消两行的主项。估计对整个虚部一致。令 $u_m^0$ 由 $H_{\nu,l}$ 换成一得到，(2) 的同一证明和上面的核差给
$\|u_m-u_m^0\|\le C_{\phi,B}\|w\|/(1+|\nu|)$ 于 $a\ge0$。所以 (5) 的上盖对 $u_m^0$ 仍可用。

## 任意固定输入

压缩 $R_m(\kappa)$ 的有界性可用如下 Poisson 公式，
$$
    R_m(\kappa)=\int_{\mathbb R}\frac{\kappa}{\pi(\kappa^2+s^2)}
                            e^{-ist} T_m^* e^{isy}\,ds .
$$
先用同样步长将 $t,y$ 向下取整。按上述单侧支撑，只剩下 $t$ 格号至少为 $y$ 格号的矩阵块，各块上标量 Fourier 积分正是 $e^{-\kappa(t-y)}$ 的阶梯版本。在 $y$ 有紧支撑的输入上，左侧的指数乘法只在 $t$ 有下界处使用，故可强取极限。右端用支配收敛。其余输入按收缩延拓。

令 $\kappa=2a+1\ge1$。在 $y$ 坐标下，$u_m^0$ 正是
$\sqrt{2\phi(t)}\,e^{-(\kappa+2ib)t} T_m^* [e^{(\kappa+2ib)y} w]$。
方括号在 $y$ 的充分大上端截断即可，因为前面有紧支 $\phi(t)$，$y$ 的负端平方可积。取 $u(M,y)=w(M)g(y)$，$g$ 为光滑紧支函数。对 $g$ 展开普通 Fourier 积分，用频率 $2b$ 的式子，外端乘回相位 $e^{2ibt}$，它与 $D_\pm$ 对易。因此在任一固定紧 $t$ 窗内，(1) 的左端至多
$C_{I,B,m}\kappa^{-1/2}\|w\|\,\|\widehat g\|_1$。积分可先在方括号的同一有限上端内作，再由 (5) 支配。$t$ 低于 $g$ 支撑下端时输出为零，高出支撑上端一单位时尾范数至多 $e^{-\kappa}\|u\|$。故得 (1) 于简单张量，再用收缩和稠密性完成。

[hankel]: ../../20261211-ising-c4-02-entropy/front/hankel.md
[velocity]: ../../20261211-ising-c4-02-entropy/front/velocity.md
[compare]: ../../20261212-ising-12-scale-flow/combination.md
