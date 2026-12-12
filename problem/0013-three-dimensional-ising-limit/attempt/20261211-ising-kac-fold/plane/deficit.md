# 任意形状正窗的损失比较有严格余量

本页处理 09 端[近极值磁荷变分](../../20261211-ising-c4-09/polar/variation.md)中的微观剂量替换。采用该端[截断 (1)–(5)](../../20261211-ising-c4-09/deform/cutoff.md)、[指数变量 (1)–(4)](../../20261211-ising-c4-09/deform/ordered.md)、[势表示 (1)](../../20261211-ising-c4-09/deform/potential.md)和[首根比较 (1)–(2)](../../20261211-ising-c4-09/limit.md)及其候选前件。这里得到的是两条实际切线之间的**全形状精确最佳比**。不需要共同回返。没有得到磁荷梯度的单向序。

## 记号与结论

令 $X,Y$ 是题设临界原格的两枚实际磁切线，允许分别乘正常数，要求 $K_X/K_Y$ 在全正轴上有正常数上下界。常数可依赖这组界及 $p$。包括同一枚切线的任意固定倍率换元。用非负有界紧支体窗 $h$，$m(h)=\int h$。对 $Z=X,Y$，沿 09 端记号写
$$
 \begin{aligned}
  \frac{Q_Z(s h)}s&=\int \frac{1}{1+s^2\lambda}\,d\mu_{Z,h}(\lambda),
                 &\mu_{Z,h}([0,\infty))&=m(h),\\
  M_{p,Z}(h)&=\int\lambda^p\,d\mu_{Z,h},&
  R_{p,Z}(h)&=\int\left(\frac{\lambda}{1+\lambda}\right)^p
                                     d\mu_{Z,h}.
 \end{aligned}
$$
$Q$ 是零场归一远端磁荷，$\mu_{Z,h}$ 支在 $[0,F_Z(h)^2]$，$F$ 为首个正 Lee–Yang 根的倒数。$M_1$ 是磁荷在实轴的三次损失系数，$R_1=L=m-Q$ 是实际损失。固定任意 $p>0$。置
$$
          \alpha_p=\inf_{h\ne0}\frac{M_{p,Y}(h)}{M_{p,X}(h)} .
$$
按势表示 $0<c\le\alpha_p\le C$。有常数 $t_0>0,\ c_p>0$，使一切 $0<t\le t_0$ 和全部上述 $h$ 满足
$$
 \boxed{\qquad
   \frac{R_{p,Y}(t h)}{t^{1+2p}}\ \ge\
        \alpha_p R_{p,X}(h)+c_p R_{p+1,X}(h).
   \qquad}                                                        \tag{1}
$$
所以对每个这样的固定 $t$，
$$
      \inf_{h\ne0}\frac{R_{p,Y}(t h)}{t R_{p,X}(h)}
                               =t^{2p}\alpha_p .                   \tag{2}
$$
上确方向只须先固定 $h$，同时用 $\epsilon h$ 替换，送 $\epsilon\downarrow0$，再取 $M_p$ 比的下确界。也可在 (2) 只取光滑窗，因有界紧支窗能用共同紧支和共同上界的光滑窗几乎处处逼近，各阶 $M_p$ 的传递按 09 端[谱矩表示](../../20261211-ising-c4-09/deform/ordered.md)及首根上盖即可。具体为 $Q(s h)$ 的收敛给 $\mu$ 的弱收敛，支撑又有共同有限上盖。这里 $\epsilon$ 是试验窗幅，和已经固定的 $t$ 不同。

特别地，(2) 在任何固定非零窗上都严格。若一列窗逼近最佳比，则
$$
     \frac{R_{p+1,X}}{R_{p,X}}\longrightarrow0,\qquad
     \frac{R_{p,X}}{m}\longrightarrow0 .                           \tag{3}
$$
第二式由 Jensen，
$R_{p+1,X}\ge R_{p,X}(R_{p,X}/m)^{1/p}$。还可由第一式知以 $(\lambda/(1+\lambda))^p$ 再加权的 $X$ 谱概率全部移向零点。因此仅靠在低贡献区加入任意大的质量来稀释第二个比值，不能逼近最优。该结论允许总质量、形状和首根任意变化。

## 高损失部分的新增代价

令 $b_Z=DQ_Z$。用[截断稿](../../20261211-ising-c4-09/deform/cutoff.md)定义
$$
       \int u\,\ell_{Z,h}
                         =\int_0^1(m(u)-b_Z(v h)[u])\,dv .
$$
对固定小 $\delta>0$，在 $Y$ 上按 $t h$ 的 $\ell$ 分成
$$
       w=h\mathbf1_{\{\ell_{Y,t h}>\delta\}},\quad g=h-w .
$$
则
$$
 \begin{aligned}
     F_Y(tg)^2&\le C\delta,\\
     R_{p,Y}(t h)-R_{p,Y}(t g)&\ge c_{p,\delta}\,t\,m(w).           \tag{4}
 \end{aligned}
$$
第一式是 09 截断稿 (1) 的首式。为保留 (1) 的精确系数，第二式需要的是**增量**。由 09 指数变量稿 (1)、(3)，$D R_{p,Y}(k)[u]$ 对 $u\ge0$ 非负，随背景 $k$ 非减，且不超过 $m(u)$。故
$$
 \begin{aligned}
 R_{p,Y}(t h)-R_{p,Y}(t g)
       &=\int_0^1 D R_{p,Y}(t g+vtw)[tw]\,dv\\
       &\ge\int_0^1 D R_{p,Y}(v t h)[tw]\,dv .
 \end{aligned}
$$
若 $p=1$，后一式就是 $t\int w\ell_{Y,t h}$。任意 $p>0$，取整数 $N\ge\max(1,p)$。在同一篇的梯度谱 $\rho_{vth,tw}$ 上，$D R_p$ 的核是形状参数 $p$、单位速率的 Gamma 分布函数 $G_p(x)$。它不小于
$$
                       G_N(x)\ge (1-e^{-x})^N/N! .
$$
前项用正 Gamma 增量的卷积，后项求导比较即可。以 $dv\,d\rho_{vth,tw}$ 的总质量 $t m(w)$ 为单位，$1-e^{-x}$ 的均值大于 $\delta$。Jensen 给 (4)，可取 $c_{p,\delta}=\delta^N/N!$。$w=0$ 时直接成立。

## 保留部分的下一阶矩

写 $T_{p,Z}=M_{p,Z}-R_{p,Z}$。有
$$
 \frac{c_p'}{1+F_Z(k)^2}\,M_{p+1,Z}(k)
           \le T_{p,Z}(k)\le C_p' M_{p+1,Z}(k),\qquad
                  T_{p,Z}(k)\ge c_p' R_{p+1,Z}(k).                \tag{5}
$$
由 $1-(1+x)^{-p}\asymp_p x/(1+x)$ 逐谱点可见。按 09 首根比较及势表示，
$$
      t^2 F_X(g)^2\le C\delta,\qquad
                 M_{p+1,Y}(g)\le C_p M_{p+1,X}(g) .
$$
故
$$
 \begin{aligned}
   \frac{R_{p,Y}(t g)}{t^{1+2p}}
      &\ge M_{p,Y}(g)-C_p' t^2 M_{p+1,Y}(g)\\
      &\ge\alpha_p M_{p,X}(g)
                         -C_p''(t^2+\delta)T_{p,X}(g)\\
      &\ge\alpha_p R_{p,X}(g)+\tfrac12\alpha_p T_{p,X}(g).
 \end{aligned}                                                       \tag{6}
$$
先选 $\delta$，再选 $t_0$ 保证末式。高损失部分由 (4) 再贡献 $c_{p,\delta}t^{-2p}m(w)$。因 $D R_{q,X}(k)[u]\le m(u)$，$q=p,p+1$ 的两项增量均至多 $m(w)$。再缩小 $t_0$，使用 (5)–(6)，便得 (1)。更精确地，右侧还可另加 $\tfrac12 c_{p,\delta}t^{-2p}m(w)$。

## 三次项和分盒

$p=1$ 时，$m(h)>0$，令 $x=Q_X(h)/m(h),\ y=Q_Y(t h)/(t m(h))$。则
$$
 \boxed{\quad
         1-y\ge t^2\big[\alpha_1(1-x)+c_1(1-x)^2\big].
 \quad}                                                            \tag{7}
$$
因此若把 09 端变分中局部一束源替为若干有确定比例的更小源，得到多种磁荷传递系数的凸组合，同一条严格抛物线界仍成立。近饱和 $x\to0$ 不能实现起点切线的最优斜率。相反，$x$ 很接近一的小脉冲仍须另行处理。

再记一条简单的反向界，便于标清系数的用处。09 端[磁化包络 (1)](../../20261211-ising-c4-09/envelope.md)除以远端二点并令站送远，得到小到固定的剂量比 $a$ 下 $Q_Y(a h)\ge a Q_X(h)$。在包络内一次项为 $\int\nu$，三次项为直径核能量的常数倍，故二点可比即可。即使将父窗 $h$ 拆为任意 $N$ 份非负子窗 $h_i$ 的和，也有
$$
                   Q_Y(t h)/t\ge \sum_{i=1}^N Q_X(h_i)
                            \quad (Nt\le a).                        \tag{8}
$$
这一步直接对 $Q_Y$ 用[正锥联合凹性](../../20261211-ising-c4-09/deform/dual.md)，取 $N$ 份 $Nt h_i$ 的平均。不是 (1) 的证明。对同一有界盒内的二分格，令 $S_{Z,j}$ 为第 $j$ 层各子源磁荷之和。取 $N=8$，(8) 给
$$
      S_{Y,j}(t h)/t-S_{X,j}(h)
                    \ge S_{X,j+1}(h)-S_{X,j}(h)\ge0.
$$
这给跨层差对本层合并损失的下盖。(7) 与 (8) 分别约束两边，仍未比较在另一个盒内增加一枚微弱正探针所产生的导数。
