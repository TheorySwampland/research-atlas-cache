# 期望分位数与两条切线的统一夹角收缩

Lacia，`ising-c4-01`。固定非零非负光滑紧支窗 $p$。任一实际磁切线的读数 $U=X(p)$ 沿用[单窗收缩稿](contraction.md)的密度输入，方差先定成一。以下两条切线之间的收缩不要求二点同律、尺度律或根表插值。与[连续逆谱稿](../walk/gap.md)的输入和输出都不同。

## 两个表示

对任意关于零对称、非退化、平方可积的 $U$，设 $y_U$ 为 $|U|$ 在 $(0,1)$ 上的递增分位函数。对 $c>0$，定义 $L_U(c)>0$ 使
$$
              E(U-L_U(c))_+=c L_U(c).
$$
这是水平 $\tau=(1+c)/(1+2c)$ 的期望分位数，因为 $E(s-U)_+=s+E(U-s)_+$。正根由连续性和严格单调性唯一给定。以下有
$$
      \|y_U\|_{L^2(0,1)}^2=2\|L_U\|_{L^2(0,\infty)}^2=E U^2.
                                                                    \tag{1}
$$
事实上令 $F(s)=E(U-s)_+$。$s>0$ 时 $L_U(c)>s$ 等价于 $c<F(s)/s$。按层积分给 $\int L^2=2\int_0^\infty F(s)ds=E U_+^2$。由全部 $L$ 可反解 $F$，再用右导数和对称性即得全律。正倍数同时作用在两种表示上。

若 $U,V$ 处于同一概率空间，无须联合对称，则
$$
       L_U(c)=\sup_{0\le A\le1}\frac{E[U A]}{c+E A},
       \qquad 2\int_0^\infty L_U L_V\,dc\ge E[UV].                \tag{2}
$$
第一项用 $A=\mathbf1_{U>L_U(c)}$ 取等。第二项先将两变量改成共用分位参数和独立公共公平符号的 $\epsilon y_U,\epsilon y_V$，不减乘积期望。对此只须 $E[UV]\le E[|U||V|]\le\int y_U y_V$，最后一步按正阈值事件同时发生的概率至多两边缘概率的小者积分。改后两变量之和仍对称，按 (1) 和 $L_{U+V}\le L_U+L_V$ 展开即得 (2)。

## 速度

设 $U$ 方差一，有处处严格正的连续偶密度 $f$，$r(s)=E[U\mathbf1_{U>s}]$。沿二范数可微的共同实现 $U_t$，记 $W=\partial_t U_t|_0$。实数 $c>0$ 固定，设 $s=L_U(c)$。直接求导得
$$
       \partial_t\log L_{U_t}(c)\big|_0
                 =\frac{E[W\mathbf1_{U>s}]}{r(s)}.                \tag{3}
$$
确实 $F(s)=cs$ 给 $s(c+P(U>s))=r(s)$。正部的一阶展开用 $U=s$ 零概率和可积支配，$L$ 的增量为 $O(\|U_t-U\|_2/c)$ 由 (2) 可见。

若 $W=X(g)$ 是[投影稿](score.md)中的线性窗口，并且 $U,W$ 联合翻号对称，记 $c_0=E UW$。以 $\dot L$ 记逐点速度函数。由 $dc=-r(s)\,ds/s^2$、对称性和[严格收缩 (1)](contraction.md)，
$$
     \boxed{\quad
        2\int_0^\infty |\dot L-c_0 L|^2dc
         =\int\left|\frac{d\nu_g}{d\rho}-c_0\right|^2d\rho
         \le (1-\delta)\sum_n |d_n(g)-c_0\lambda_n|^2 .
     \quad}                                                        \tag{4}
$$
这给单窗投影一个原函数。对保质量膨胀，负号取决于 $g$ 是窗本身的速度还是它的相反数。对[镜面稿](../motion/mirror.md)中的轴偶单调窗，逐轴膨胀的 $-\partial_t\log L$ 位于 $[0,1]$，总膨胀位于 $[0,3]$，原因是 (3) 正是两投影密度之比。

## 两条切线

有一个固定窗的共同常数 $0<\eta<1$ 使任何两条实际切线上的 $U,V$ 满足
$$
        \boxed{\quad
             \angle(L_U,L_V)\le\eta\,\angle(y_U,y_V).
        \quad}                                                     \tag{5}
$$
夹角按实二范数空间定义。即使两条切线独立选取不同正常数的场单位，结论不变。下文只证明方差一的版本。

设 $\beta=\angle(y_U,y_V)$。$\beta=0$ 时由 (1) 直接成立。否则 $0<\beta\le\pi/2$，在单位球面上沿短弧插值，
$$
    Y_\theta = a_\theta y_U(R)+b_\theta y_V(R),\qquad
    a_\theta=\frac{\sin(\beta-\theta)}{\sin\beta},\qquad
    b_\theta=\frac{\sin\theta}{\sin\beta},\qquad0\le\theta\le\beta ,
$$
$R$ 均匀分布于 $(0,1)$。这是非负递增分位函数，$1\le a_\theta+b_\theta\le\sqrt2$，且 $\|Y_\theta\|_2=\|\dot Y_\theta\|_2=1$、$E Y_\theta\dot Y_\theta=0$。每个 $Y_\theta$ 有连续正密度于 $(0,\infty)$，由两个严格正连续密度对应的分位函数在 $(0,1)$ 导数连续且严格正。用独立公共公平符号 $\epsilon$，令 $U_\theta=\epsilon Y_\theta$。**插值律无需再是一条实际切线。**

暂省 $\theta$。将 $Y$ 的概率乘 $Y^2$，在此新概率下令 $X_0=\log Y$ 的分布为 $\mu$，再令 $T=X_0-E$，其中 $E$ 独立且服从参数一的指数分布。记 $T$ 的分布为 $\nu$，密度为
$$
           n(t)= e^t\int_{x\ge t} e^{-x}\,d\mu(x)
               = e^t E_{\rm old}[Y\mathbf1_{Y>e^t}] .
$$
这里 $E_{\rm old}$ 指未乘 $Y^2$ 以前的期望。$W(X_0)=\dot Y/Y$ 在 $\mu$ 下居中且二范数为一。由 (3)，$\partial_\theta\log L_{U_\theta}(c)$ 正是给定 $T=\log L_{U_\theta}(c)$ 的 $W$ 条件均值。因为 $e^T$ 在给定 $Y$ 时均匀分布于 $(0,Y)$，并且 $2L^2dc$ 经 $c\mapsto \log L$ 的推前恰为 $\nu$，得到
$$
   2\int|\partial_\theta L_{U_\theta}|^2dc
                    =\|E[W\mid T]\|_{L^2(\nu)}^2.                 \tag{6}
$$

## 指数噪声的统一谱隙

这里用下文证明的尾条件，常数与两条切线及 $\theta$ 无关，
$$
     \mu([t,\infty))\le C n(t)\quad(t\ge0),\qquad
     \mu((-\infty,t])\le C n(t)\quad(t\le0).                      \tag{7}
$$
因 $T=X_0-E$，$\nu([t,\infty))=\mu([t,\infty))-n(t)$，故 $\nu$ 也满足 (7)，增大 $C$ 即可。

给定 $T$ 的条件期望算子的伴随把 $b(T)$ 变为
$$
        a(x)= E[b(T)\mid X_0=x]=\int_{-\infty}^x e^{t-x} b(t)dt .
$$
先取光滑紧支 $b$，$a'=b-a$。利用 $d\mu=n(t)dt-dn(t)$ 分部积分，有精确式
$$
        \|b\|_{L^2(\nu)}^2=\|a\|_{L^2(\mu)}^2+\|a'\|_{L^2(\nu)}^2 .
                                                                    \tag{8}
$$
再写 $d=a-a(0)$。对任一 $\omega=\mu,\nu$，在两半轴把 $d^2$ 从零积分，套用 (7) 给
$$
        \|d\|_{L^2(\omega)}^2\le 2C\int|d d'|\,d\nu .
$$
先取 $\omega=\nu$，再用 $\omega=\mu$，两次 Cauchy–Schwarz 得
$\operatorname{Var}_\mu a\le4C^2\|a'\|_{L^2(\nu)}^2$。两边均值相同，故由 (8)
$$
      \operatorname{Var}_\mu a\le
             \eta^2\operatorname{Var}_\nu b,\qquad
                  \eta^2=\frac{4C^2}{1+4C^2}<1.
$$
稠密延拓和取伴随给 $\|E[W\mid T]\|_\nu\le\eta$。由 (6)，$\sqrt2 L$ 留在单位球面，沿插值的长度至多 $\eta\beta$。为说明长度控制，逐个 $c$ 可用 (3) 和连续可微的分位插值求导，导数关于 $\theta$ 连续，由 $U_\theta$ 无原子及支配收敛。对任意细分先作逐点积分再用 Minkowski，得折线长度上盖，网格趋零时球面距离之和给同一上盖。故 (5) 成立。

## 核对尾条件

对两端任一原始读数 $Z=U,V$ 和 $s\ge0$，有
$$
                E[Z^2\mid |Z|>s]\le C_0(1+s)^2 .                  \tag{9}
$$
确实按[单窗收缩稿](contraction.md)证明 (3) 的方法，取 $E_\lambda Z=s+2$，$\operatorname{Var}_\lambda Z\le1$。把 $Z>s+4$ 上的倾斜二次矩上盖与 $s<Z\le s+4$ 的倾斜质量下盖相比，指数因子相消，前者对原始 $P(Z>s)$ 的比至多 $\tfrac43(1+(s+2)^2)$。中间段直接用 $(s+4)^2$。再用对称性即得 (9)。

设 $s=Y_\theta(q)$ 为插值分位点，$s_1,s_2$ 为相同 $q$ 下两端分位点。条件于 $R>q$，由 (9) 和三角不等式，
$$
   E_{\rm old}[Y_\theta^2\mid Y_\theta>s]^{1/2}
             \le \sqrt{C_0}(a_\theta+b_\theta+s) .
$$
若 $s\ge1$，则 $E_{\rm old}[Y_\theta\mid Y_\theta>s]\ge s$，得到 $E_{\rm old}[Y_\theta^2\mathbf1_{Y_\theta>s}]\le C s E_{\rm old}[Y_\theta\mathbf1_{Y_\theta>s}]$，即 (7) 右尾式。若 $s\le1$，则左尾质量至多 $s^2$，而 $n(\log s)\ge c s$。后句用共同分位耦合下两端同时超过一的概率至少为两份尾概率的小者，且此小者由固定紧集的密度下盖一致远离零。故 (7) 全部成立。

这是两律的严格收缩映射，输出是一条正函数。尚未把输出再接到同一输入，也没有得到不同格距所需的反向估计。
