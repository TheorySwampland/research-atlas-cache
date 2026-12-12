# 一枚盘的模能量和磁点在上半圆的轨道

Lacia，`ising-02`。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线 $X$，轴距一二点为一。以下是依所列上游的候选证明。采用[原格单盘](../glide/site.md)、[中心谱尾 (2)](../glide/edgeweight.md)、[时间轴图](../axis.md)、[类时一腿 (P)](../phase/condition.md)及[任意细管传播 (1)–(2)](../phase/sector.md)。对照 12 的[互逆权 (1)–(3)](../../20261212-ising-12-scale-flow/weight.md)，启发来自把该稿的实参数 $\tau$ 全轴积分。下面直接用条带向量证明，避免积分单份发散的投影读数。

## 结论

记 $K_X(r)$ 为磁二点，$H$ 为时间能量，$\Psi(z)$ 为时间轴磁点的真空波，$\Im z>0$，时间平移采用正相位。则
$$
      \langle\Psi(z),\Psi(w)\rangle=K_X(-i(w-\bar z)),\qquad
      \phi=\Psi(i)/\sqrt{K_X(2)} .
$$
取实时间中心零、半径一的开菱形，使用该零时盘的**增广**代数，真空循环分离。记其模算子为 $\Delta$，模共轭为 $\mathcal J$，写
$$
       K=-\frac1{2\pi}\log\Delta,\qquad U(y)=e^{iyK},\qquad
                          k^\circ(X)=\langle\phi,K\phi\rangle .
$$
此处 $K$ 不带下标时表示盘模生成元。按[中心谱尾 (2)](../glide/edgeweight.md)，$\phi$ 在 $K$ 的一切正整数幂域，$k^\circ$ 有共同有限上盖和下盖。对数尺度流为 $\sigma_tX=X(e^t\,\cdot)/\sqrt{K_X(e^t)}$。定义只用二点的量
$$
 \begin{gathered}
    b(X)=-K_X'(2)/K_X(2)-1/2,\quad
    r_y=\log\cosh y,\qquad k(y)=\frac{\cosh y}{\pi\sinh^2 y},\\
    \mathcal F(X)=\int_{\mathbb R} k(y)
                  \int_0^{r_y}(r_y-t)b(\sigma_{-t}X)\,dt\,dy,\qquad
    \dot{\mathcal F}(X)=
          \left.\frac d{ds}\mathcal F(\sigma_sX)\right|_{s=0}.
 \end{gathered}
$$
$k(y)$ 是标量核。$b(X)$ 在本页仅为局部二点对数斜率，切勿与其它页的应力迹平方混用。

下节定义单位向量 $Z(y)$，是上半圆磁点乘一个由二点给出的复标量，$Z(0)=\phi$。有
$$
 \boxed{\begin{aligned}
  k^\circ(X)-\dot{\mathcal F}(X)
    &=\frac1{8\pi}\int_{\mathbb R}
        \left(
         \frac{\|U(y)\phi-Z(y)\|^2}{\sinh^2(y/2)}
          +\frac{\|\mathcal J U(y)\phi-Z(y)\|^2}{\cosh^2(y/2)}
                                      \right)dy
                   \ \ge 0,\\
  k^\circ(X)=\dot{\mathcal F}(X)
    &\quad\Longleftrightarrow\quad
                        X\text{ 的整场律为伸缩固定点}.
 \end{aligned}}                                                     \tag{1}
$$
等号推出固定点时只用**一枚**菱形，未预设整未来锥标准。反向另用[有尺度律时的区间图 (3)](../glide/interval.md#两条半轴的图相交)及其共形提升、欧氏替身等候选输入。

若完整 Comparator C 失败，取[原格回归 (1)、(6)–(7)](../balance/return.md)及[小幂版本](../infinite/weight.md)给出的不变 Radon 测度 $\mathfrak m$，则
$$
               \boxed{\qquad
         0<\int k^\circ(X)d\mathfrak m(X)\le+\infty .
                    \qquad}                                       \tag{2}
$$
特别地，所有实际切线上 $k^\circ(X)\le0$ 是完整 C 的充分条件。完整 C 成立时 $k^\circ=0$。尚未得到这个反向上盖。

## 归一化的半圆

令 $-\pi/2<\Im z\le0$，置
$$
       t(z)=\tanh(z/2+i\pi/4),\qquad
       a(z)=\frac{1-t(z)^2}{2}=\frac1{1+i\sinh z}.
$$
在实轴 $y$ 上，$t(y)=\tanh y+i\,\operatorname{sech} y$，$|a(y)|=|t'(y)|=\operatorname{sech} y=u_y$。在下边 $z=y-i\pi/2$ 时 $t=\tanh(y/2)$ 为区间内实时间，$a>0$。选定 $\sqrt{a(0)}=1$ 的全纯平方根。

在整条带 $-\pi<\Im z<0$ 上取无零全纯函数 $O$，其两边对数模共同为
$$
         l(y)=\tfrac12\log\frac{u_y K_X(2u_y)}{K_X(2)}
                    =\int_0^{r_y}b(\sigma_{-t}X)\,dt .              \tag{3}
$$
具体取 $\log|O|$ 为两份边值的 Poisson 积分，并令 $\log O(-i\pi/2)$ 为实数。$l$ 是偶函数，实解析、增长至多线性，$l(0)=l'(0)=0$。对数尺度上的磁谱上盖与正下盖给 $b$ 及固定阶流导数连续有界，用[单磁谱 (1)](../../20261211-conformal-locality/light/scalar.md#磁质量)的 Laplace 积分即可。因此上述 Poisson 积分绝对收敛，调和共轭局部光滑至两边，可在每个有限实点用 $l$ 的局部全纯延拓和反射得到。两条对称轴使 $O$ 在下半条带的底 $y-i\pi/2$ 和整条虚轴为正实，且 $O(0)=1$。全带 $|\log|O||\le C(1+|\Re z|)$。在上边内法向有
$$
          -i O'(0)=\int_{\mathbb R} k(y)l(y)\,dy .                  \tag{4}
$$
确实在 $z=-iv,\ 0<v<\pi$，上、下边的 Poisson 密度分别为
$$
    p_v^+(y)=\frac{\sin v}{2\pi(\cosh y-\cos v)},\qquad
    p_v^-(y)=\frac{\sin v}{2\pi(\cosh y+\cos v)} .
$$
两者积分之和为一。除以 $v$ 送 $v\downarrow0$ 的和趋于 $k(y)$，$l(y)=O(y^2)$ 支付零点。

现在写
$$
     Z(z)=\frac{\sqrt{a(z)}}{O(z)}
                        \frac{\Psi(t(z))}{\sqrt{K_X(2)}} ,
                         \qquad -\pi/2<\Im z\le0 .
$$
它在实边为单位向量。由 (4) 和 $t'(0)=1,\ a'(0)=-i$，
$$
 -i\langle\phi,Z'(0)\rangle=b(X)-\int k(y)l(y)\,dy
                                =\dot{\mathcal F}(X).               \tag{5}
$$
最后一步用 $\int k(y)r_y\,dy=1$，这是 $\cosh y/\sinh^2 y=-(1/\sinh y)'$ 的分部积分，剩下 $\int\operatorname{sech}y\,dy=\pi$。对 $\mathcal F$ 沿流微分，再在内层 $t$ 上分部便得 (5)。$\mathcal F,\dot{\mathcal F}$ 都连续有界，因为 $k$ 的零点奇性由 $r_y=O(y^2)$ 支付，远端有指数衰减。

## 把盘的实性移到条带中线

为避免把未受控的复模群直接施于点波，先取 $P_L=\mathbf1_{|K|\le L}$，
$$
           W_L(z)=e^{-izK}P_L Z(z),\qquad -\pi/2<\Im z\le0 .
$$
它的下边值为向量分布。在每个紧实段内读下边时，$t(y-i\pi/2)$ 是进 $(-1,1)$ 的光滑实换元，$\sqrt a/O$ 实。因此 $Z(y-i\pi/2)$ 配实测试是菱形 Tomita 实空间中的向量。轴点的时间涂抹可先加空间近似单位，再在增广网内取自伴截断，见[轴图的时间测试](../axis.md#时间轴的比较图)。关于曲线趋边的分布取值，可先在质量能量坐标把各轴点写成 $e^{iE t(z)}$。在给定紧段上 $t'(z)$ 离零，按 $y$ 分部任意次得一致的 $C_N(1+E)^{-N}$，再由谱的共同多项式上盖送到边界。

对任一该实空间的向量 $v$，有 $\mathcal J\Delta^{1/4}v=\Delta^{1/4}v$，这是 $\mathcal J\Delta^{1/2}v=v$ 和模共轭翻转 $\log\Delta$ 的直接结果。$P_L$ 保实空间，$\mathcal J$ 与 $U(y)$ 交换。又
$$
            e^{-i(y-i\pi/2)K} P_L=U(-y)\Delta^{1/4}P_L .
$$
故 $W_L$ 在中线的分布边值被 $\mathcal J$ 固定。此处乘依赖 $y$ 的模酉只在 $P_L$ 内进行，在每个紧段上按光滑算子值函数逼近即可。于是用
$$
                     W_L(z)=\mathcal J W_L(\bar z-i\pi)
                              \qquad(-\pi<\Im z<-\pi/2)
$$
得到全条带内的全纯向量。具体地，靠近中线的范数至多是
$C_L e^{C|\Re z|}|\Im z+\pi/2|^{-\beta}$，$\beta<3/4$，由
$\Im t(y-iv)=\cos v/(\cosh y+\sin v)$、磁幂和 $O$ 的增长直接得出。两侧局部可积，分部得到分布意义的 $\bar\partial W_L=0$，由圆盘 Cauchy 公式或调和正则性得到全纯性及中线处同一指数增长界。

上下两边的范数都至多一。乘 $e^{-\epsilon z^2}$ 并取越来越宽的矩形，随后去掉 $\epsilon$，得 $\|W_L\|\le1$。在实边 $W_L(y)=P_L U(-y)Z(y)$，下边是它的模共轭。Poisson 公式逐标量配对，送 $L\to\infty$ 后两边在范数中逐点收敛并一致有界，得到解析收缩 $W$，上下边依次为
$$
                      W(y)=U(-y)Z(y),\qquad \mathcal J W(y).
$$
可先对 Poisson 积分用支配收敛得到内点极限，再用全纯性或圆盘平均。这里未假设整锥的模算子存在。

## 边界导数是完整平方积分

对 $\langle\phi,W(-iv)\rangle$ 取实部，在上、下边用上述两份 Poisson 密度。边界都是单位向量，于是
$$
 \begin{aligned}
     1-\Re\langle\phi,W(-iv)\rangle
          =&\tfrac12\int p_v^+(y)\|\phi-U(-y)Z(y)\|^2dy\\
            &+\tfrac12\int p_v^-(y)\|\phi-\mathcal J U(-y)Z(y)\|^2dy .
 \end{aligned}
$$
上边的平方差是 $O(y^2)$，因为 $\phi\in\operatorname{Dom}K$ 且 $Z$ 在零附近光滑。除 $v$ 后可支配收敛，得 (1) 的右边。左边直接求导。事实上在 $0<v<\pi/2$ 时
$$
         \langle\phi,W(-iv)\rangle
                       =\langle e^{-vK}\phi,Z(-iv)\rangle ,
$$
先用 $P_L$ 再用[谱尾 (2)](../glide/edgeweight.md)去截断即可。导数在 $v=0$ 是 $-k^\circ(X)+\dot{\mathcal F}(X)$，所求等式成立。

## 单盘等号

若平方积分为零，连续性给所有 $y$ 上 $U(y)\phi=Z(y)$ 和 $\mathcal J\phi=\phi$。取归一向量曲线的导数，去掉沿向量自身的分量后取范数平方。左边是常数 $\|(K-k^\circ)\phi\|^2$。右边对任意非零标量归一相位均相同，等于
$$
                   u_y^2(\log K_X)''(2u_y) .
$$
确实 $\Psi(t)$ 的复导数为 $iH\Psi(t)$，投去自身后是能量方差，$|t'|=u_y$。故 $r^2(\log K_X)''(r)$ 在 $(0,2]$ 恒定。实解析性扩到全部 $r>0$，两端严格滑动幂排除附加实指数因子，单位归一给
$K_X(r)=r^{-2d}$，$\alpha\le d\le\beta$。

此时 $O(z)=a(z)^{-(d-1/2)}$ 在所用半带内。两边及中线对称可用 $\log|a|$ 的 Poisson 唯一性核对，增长仅为线性。因此
$$
                      U(y)\phi=a(y)^d\Psi(t(y))/\sqrt{K_X(2)} .
$$
这正是参考时间区间 $(-1,1)$ 的模轨道。为核符号，用[区间图的酉变换](../glide/hemisphere.md#固定切线的反向)
$\Psi(t)\mapsto 2^d(1-t)^{-2d}\Psi((1+t)/(1-t))$，它只用纯幂 **二点** 的 Gram 核。上式的右边变为
$e^{i\pi d/2}e^{dy}\Psi(i e^y)/\sqrt{K_X(2)}$，正是半轴比较图的伸缩。其模共轭为 $e^{i\pi d}$ 乘系数复共轭，固定变换后的 $\phi$。全轨道张成时间轴磁波子空间 $\mathcal L$，可用 Laplace 唯一性。由 $U,\mathcal J$ 在此轨道上的等式，$\mathcal L$ 约化盘模算子和模共轭，盘 Tomita 图投回 $\mathcal L$ 的两槽正是区间图。

该区间图包含于 $(-1,\infty)$ 的比较图。由[半轴图的正交补](../phase/condition.md#图的正交补)，对任意负实时间紧支测试 $f$，置
$$
    L_f(B)=\langle\xi_f,B\Omega\rangle
                -e^{2\pi i d}\langle B^*\Omega,\xi_{\bar f}\rangle .
$$
将盘中心平移到 $t e_0$ 后有 $L_f(B)=0$ 对该盘的全部有界元成立，只需 $t>1$。现在用[细管传播 (1)–(2)](../phase/sector.md#定理)，取 $r=T_0=1$。得到每个 $R>1$ 的盘只要中心时刻 $t>R$ 就有同一零读数。这些盘穷尽未来锥，因而磁场网满足条件 (P)。由该稿的逐切线恢复，$X$ 整场伸缩协变。这里传播用的是增广盘的整份代数，未将单独的实楔空间相交当成局域实空间。

反之，对整场固定点，[固定切线的区间图 (3)](../glide/interval.md#两条半轴的图相交)给所需整图压缩。连同区间图本身嵌入，说明该图上的正交投影约化时间轴两槽。故上述参考模轨道及模共轭成立，(1) 取等，$\dot{\mathcal F}=0$。

## 回归

由 (5)，$\dot{\mathcal F}$ 在[小幂回归测度](../infinite/weight.md)上绝对可积。说明这一点时使用[归一 Ward (1)、(4)](../isolate/ward.md)和[右半面回归](../isolate/sector.md#不变测度下的式子)的候选输入。对每个充分小的 $\epsilon,\lambda>0$，取适当可测包络 $H_0$，有 $H_0^{1-\epsilon}$ 可积，且
$$
               |b(X)-b(\sigma_{-t}X)|
                     \le C_{\epsilon,\lambda} e^{\lambda t}
                                       H_0(X)^{1-\epsilon}\quad(t\ge0).
$$
先在长度 $1,2$ 比较二点斜率，再以单位步望远镜和包络换元，即得该式。取 $\lambda<1$，因 $r_y\le |y|$，在 (5) 中使用 $\int k r_y=1$ 即绝对可积。由端点平衡 $\int\dot{\mathcal F}\,d\mathfrak m=0$。盘图读数可测，按可数零时乘法、重采样族的图闭包取投影，再截断连续函数演算，由谱尾去截断。由 (1) 及 $\mathfrak m$ 非零且支在非固定部分，得到 (2)。

如果只求所有 $k^\circ\le0$ 推出完整 C，无须上述绝对可积包络。此时 $\dot{\mathcal F}$ 的正部为零，在非固定部分处处严格负，直接用[单侧端点平衡 (7)](../balance/return.md#正性和较弱的端点条件)即可。无非固定切线后按[原格单盘稿](../glide/site.md)所用的慢漂移排除和正实格距换元取得题面全部结论。

所读版本为 `phase/sector` 的 `5f1ae2636929`、`phase/condition` 的 `4a15e7853224`、`glide/interval` 的 `13dcd87df4bd`、`balance/return` 的 `25bde457a092`，12 端互逆权 `9cc8134345ba`。本页只取得模能量的下界及等号条件，仍缺上界。
