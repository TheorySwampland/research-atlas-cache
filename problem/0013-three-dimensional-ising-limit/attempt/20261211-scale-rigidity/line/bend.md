# 等弧长弯曲的完全单调比较

采用 t16w [共面逐边 (1)–(4)][edge]、[逐边严格性 (1)][strict]、[单流删除 (1) 及实轴完全单调性][del]，及 t16v [奇异源极限 (1)–(3)][defect]、[实背景远端分块 (3)][mix]。另见本端[配对稿 (3)–(5)](matching.md)。这是在任一实际磁切线 $X$ 内的候选推导。零点与强场推论见[后稿](heat.md)。

## 比较的两个端点

在给定平面内以单位速度嵌入有限区间 $[0,L]$，曲线族 $\gamma_\theta$ 对 $\theta\in[0,1]$ 光滑，空间变量取光滑正则嵌入。假设有一致的弦长下界 $d_\theta(u,v)=|\gamma_\theta(u)-\gamma_\theta(v)|\ge c|u-v|$，且对每对参数 $d_\theta$ 随 $\theta$ 非增。给定非负有界弧长密度 $h$，用 $\mu_j=(\gamma_j)_\#(h(u)\,du)$ 表两个端点。定义
$$
 \begin{aligned}
       \Delta &=\tfrac12\iint h(u)h(v)
                  [K_X(d_1(u,v))-K_X(d_0(u,v))]\,du\,dv,\\
       W_j(\lambda)&=-\log\widehat Z_X(\sqrt\lambda;\mu_j),\\
       C(\lambda)&=\lambda\Delta-W_1(\lambda)+W_0(\lambda).
 \end{aligned}                                                     \tag{1}
$$
这里 $\lambda$ 是强度的**平方**，$W_j$ 的记号也随之改变。$\Delta$ 为两份二阶项的有限差，$\widehat Z$ 扣实际方差；$C$ 是两条曲线的对数配分之差，采用下面同步收窄的面条带定义。结论为
$$
 \boxed{\quad
        C(\lambda)/\lambda\ \text{在 }\lambda>0\text{ 完全单调},\qquad
        \lim_{\lambda\downarrow0}C(\lambda)/\lambda=\Delta,\quad
        \lim_{\lambda\to\infty}C(\lambda)/\lambda=0 .
       \quad}                                                       \tag{2}
$$
故 $0\le W_1-W_0\le\lambda\Delta$。若 $\Delta>0$，在 $\lambda>0$ 两边均严格，完全单调函数的一切阶导数也有严格交替符号。此处没有断言 $C$ 自身单调。

对各 $k\ge2$，若 $\Delta>0$，则
$$
             \int U_{2k,X}\,d\mu_1^{\otimes 2k}
                   >\int U_{2k,X}\,d\mu_0^{\otimes 2k}.            \tag{3}
$$
这是[逐边式][edge]与[严格性][strict]直接沿每个互异构形积分，有限性用[配对稿](matching.md)。若 $\Delta>0$，有正质量的标签对在整个运动中严格缩短，将其放在任意两个槽即可。

## 有限面窗

本节 (4) 及核的完全单调性可直接引用 t16w [面压强 (1)–(2)](../../20261211-conformal-locality/choice/magnetic/pressure.md)。此处保留对符号和归一的说明，后续新步骤是等弧长条带与发散方差的处理。

设 $\nu$ 是非负紧支有界面密度，沿同平面速度场 $v$ 推动，$v$ 光滑且在支撑附近 Lipschitz。记 $d^2=|x-y|^2$，$\dot d^2=2(x-y)\cdot(v(x)-v(y))$。按[逐边式][edge]对全磁矩逐项求导，有
$$
          \frac{d}{d\theta}\log E e^{\sqrt\lambda X(\nu)}
             =-\frac\lambda4\iint \dot d^2\,
                        R_{\lambda,\nu}(x,y)\,d\nu(x)d\nu(y).       \tag{4}
$$
记 $K_0(x,y)=-K_X'(d)/d$，则
$$
     0\le R_{\lambda,\nu}(x,y)\le K_0(x,y),\qquad
            R_{0,\nu}=K_0,\qquad R_{\bullet,\nu}
                                      \text{ 完全单调}.
$$
核的读法为
$$
 R_{\lambda,\nu}(x,y)
   =\frac{\sum_{n\ge0}\frac{\lambda^n}{(2n)!}
               D_{12} S_{2n+2}(x,y,\nu,\ldots,\nu)}
              {E e^{\sqrt\lambda X(\nu)}} .
$$
(4) 的系数来自 $\binom{2n+2}2$ 个无序对。交换求导和积分时，$|\dot d^2|\le C d^2$，$d^2 K_0\lesssim K_X(d)$，后者由谱表示的单调导数上盖及滑动幂。其余面变量用[逐边 (4)][edge]给剩下的低阶矩，再用 Wick 配对，固定有界强度上得到可和上盖。这里随形变的测度按标签推前，没有额外面积微分。

最后的完全单调性在有限图上对两枚镜奇磁腿的实场期望由[单流删除][del]给出。先在距面正高度取两枚半差，除以高度乘积，传格极限再送高度至零。传递时[逐边 (3)][edge]对半差也成立，逐项由两腿无场期望乘剩余面矩控制，非负面密度可用格窗逼近。由此各固定 $\lambda$ 得上式 $R$，完全单调性先传有限差分。连续核的这一读法只要求 $x\ne y$。

## 同步收窄

在曲线上取平面内单位法向 $n_\theta(u)$，给 $w\in[-\epsilon,\epsilon]$ 统一概率密度 $dw/(2\epsilon)$，推前
$$
            (u,w)\mapsto\gamma_\theta(u)+w n_\theta(u).
$$
曲线族固定，充分窄时这是有共同双 Lipschitz 常数的条带坐标，按 $h(u)\,du$ 给质量。端点可先将曲线在邻域小量延拓。所得为 (4) 可用的面密度。记 $l=|u-v|$，$d_\epsilon$ 为两条带点间距离，则
$$
    |\dot d_\epsilon^2-\dot d_\theta^2|\le C\epsilon d_\epsilon^2,
                   \qquad |\dot d_\theta^2|\le C l^4 .             \tag{5}
$$
为核对第一式，在 $u$ 处的活动正交标架内写两点差为弦加 $(w'-w)n_\theta(u)+w'(n_\theta(v)-n_\theta(u))$。弦在此标架中为 $(v-u,0)+O(l^2)$，参数导数为 $O(l^2)$；法向差及其导数均为 $O(l)$。展开平方导数，用 $|w|,|w'|\le\epsilon$ 即得。第二式用单位速度下的切向量 $T$，
$$
  |\gamma_\theta(u)-\gamma_\theta(v)|^2
      =l^2-\tfrac12\int_{[u,v]^2}|T(a)-T(b)|^2\,da\,db
$$
并对 $\theta$ 求导。区间按无向理解。

代入 (4)，用 $\dot d_\theta^2$ 代替条带导数造成的误差在除以 $\lambda$ 后至多
$$
   C\epsilon \iint K_X(d_\epsilon)\,d\nu_\epsilon d\nu_\epsilon
                         \le C'(\epsilon+\epsilon^{2-2\beta}) .
$$
在 $l>\epsilon$ 直接积分，在 $l\le\epsilon$ 用条带坐标的二维局部可积性。换后 $-\dot d_\theta^2$ 非负，故沿 $\theta$ 积分给完全单调函数。对 $\lambda=0$ 的核作同样处理，$\left|\dot d_\theta^2\right|K_0(d_\epsilon)\le C l^{2-2\beta}$ 在近对角处可积，于是两端方差之半差趋于 $\Delta$。高阶部分用[奇异源极限][defect]及[实轴界 (2)](energy.md)，面条带的总变差有统一一维小球上盖。故整个比值极限为 $C(\lambda)/\lambda$。取有限差分得完全单调性，$\lambda=0$ 处的值由扣二阶后的原点展开得到。

## 强场尾

把区间切成有限多段，每段长度不超过 $\delta$，在两个端点按相同标签分割。对数配分减去逐段对数配分的和记作相互作用。对固定 $\lambda>0$，每条曲线的相互作用在条带收窄后有极限。理由是扣方差整函数均有极限，不同段的交叉二阶项也可积，公共端点附近仅需 $\int_0^\epsilon rK_X(r)\,dr<\infty$。

对任一固定分割，相互作用除以 $\lambda$ 后在 $\lambda\to\infty$ 时趋零。先将每段两端长度 $\eta$ 的小段暂去掉。余段间距离固定为正，按[任意实背景的分块比较][mix]，相互作用至多为只依赖分割和 $\eta$ 的常数，原格可先对面条带施场，磨光足够窄时常数一致。恢复小段的费用除以 $\lambda$ 由所有波及小段的**跨段**零场协方差积分上盖。这来自 FKG、GHS，逐段恢复时将该段其余场作为背景，只与别段比较。先令条带收窄，后令 $\lambda\to\infty$ 再令 $\eta\to0$，交叉项绝对可积即给结论。

各小段的 $C(\lambda)/\lambda$ 又介于零和相应的 $\Delta$，由 (5) 所有段的 $\Delta$ 之和至多 $C\delta^{3-2\beta}$。送 $\delta\to0$ 得 (2) 末式。完全单调的有限 Laplace 表示此时没有零原子，若 $\Delta>0$ 便有上述严格性。全段论证也适用两两分离的有限曲线族，只需各段间距离同样非增且在过程内互离。

## 圆弧

取 $\gamma_\theta(u)=(\sin(\theta u)/\theta,(1-\cos(\theta u))/\theta)$，起点 $\theta=0$ 按直线理解。弦长 $2\sin(\theta l/2)/\theta$ 在 $0\le\theta\le 2\pi/L$ 非增。任意严格小于 $2\pi/L$ 的终点可用上文。闭成整圆时重合只在端点间，跨端的上盖改为 $C(L-l)^{-2\beta}$，对两枚参数可积。弧长密度有共同一维小球上盖，故整收敛传递 (1) 及完全单调性。强场尾直接在圆上按原分割证明，两段可以共用一个端点，仍只付跨端可积项。故 (2)–(3) 包含整圆。

[edge]: ../../20261211-conformal-locality/choice/magnetic/planar.md
[strict]: ../../20261211-conformal-locality/choice/magnetic/positive.md
[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[defect]: ../../20261211-tangent-uniqueness/fk/defect.md
[mix]: ../../20261211-tangent-uniqueness/box/posterior.md
