# 精确位置梯度会给出一个过于规则的局部标量场

固定一条实际磁切线。取[二次权谱隙](trap.md)的 $\mathcal H=L^2(\pi)$、$H$ 和按位置平移回零点的真面梯度
$$
     D:\operatorname{Dom}H^{1/2}\longrightarrow
                       \mathcal E=L^2(\mathbb R^2,d^2y;\mathcal K),
      \qquad \mathcal R=\overline{\operatorname{Ran}D}.
$$
以下沿用该稿、[静态源的链式证明](source.md)、t13v [联合梯度 (1)–(5)][closure]、t13t [仿射通量 (8)][flux]、t13s [条件片表][piece]及下引诸稿的候选前提。主要使用 $\alpha>1/2$ 这份严格磁幂。

## 结论

在真实平面能量的同一份 $\mathcal E$ 内，
$$
 \boxed{\quad
  \psi\in\mathcal K,\qquad f(y)\psi\in\mathcal R
                 \quad\forall f\in C_c^\infty(\mathbb R^2)
           \quad\Longrightarrow\quad\psi=0 .
     \quad}                                                       \tag{1}
$$
这里 $\psi$ 固定在单点能量空间。将各点搬回去时，允许它依赖**整张平面的记录**。没有要求它是确定性常数梯度。结论也可写成
$$
    \overline{\operatorname{span}}\{a(y)\ell(y):
                a\in L^\infty(\mathbb R^2),\ \ell\perp\mathcal R\}
                         =\mathcal E .                              \tag{2}
$$

若 (1) 失败，可构造出一种磁面上的新读数。下文先用欧氏旋转迫使它局域，再用二次上盖排除。

## 原函数及二次上盖

梯度实，若有非零复 $\psi$，则其实部或虚部可用。设有实单位 $\psi$ 满足前提。将等距算子 $C=D H^{-1/2}$ 从无源谱离零的截断延至 $\Omega^\perp$，像恰为 $\mathcal R$，且交织水平平移。故 $v_f=C^*(f\psi)$ 在水平动量的谱为 $|\widehat f(p)|^2d\bar p$，$d\bar p=d^2p/(2\pi)^2$。由 $H\ge|p|$ 有真实面函数
$$
 \boxed{\begin{aligned}
        \phi(f)&=H^{-1/2} v_f\in\operatorname{Dom}H^{1/2},
             & E\phi(f)&=0,\qquad D\phi(f)(y)=f(y)\psi ,\\
        \|\phi(f)\|_2^2&\le
                       \int |\widehat f(p)|^2 |p|^{-1}\,d\bar p .
 \end{aligned}}                                                    \tag{3}
$$
右边在零频可积。$\phi$ 是平移协变、关于测试连续的实线性映射。这一步尚未给出它的支撑。它在整个物理型域中的梯度也可用[相对梯度][rank]的表示。两种表示在预测核的 Gram 型相同，且对乘以任意有界位置权后的内积也相同，故在图极限中 $D\phi(y_i f)=y_i D\phi(f)$ 仍成立。对无界的 $y_i$ 先在紧片内取等式即可，两个梯度均支在 $\operatorname{supp}f$。

## 把旋转移到原函数

取 $B_i=L_{y_i}$，$i=1,2$。对正高度紧支有界读数的面预测 $u,v$ 有
$$
 \boxed{\quad
 E[\phi(f)(v B_i u-u B_i v)]
        =E[\phi(y_i f)(v H u-u H v)] .
       \quad}                                                      \tag{4}
$$
先对实变量证明，复数时双线性延拓。对预测 $w$，按 [05 链式法则 (1)][chain]，$E[w(v B_i u-u B_i v)]$ 在相对梯度记法中为
$$
               E\int y_i (v D_yu-u D_yv)\, D_yw\,M(dy).
$$
仿射权先截断，再用 $u,v$ 的二次位置型和 $w$ 的无权梯度二次范数去截断。对常权同理。正高度预测的实线性张成是 $\operatorname{Dom}H^{1/2}$ 的型核，由[05 梯度表示][fourier]中用 $P_s$ 的逼近即可。因此左右都连续延至每个型域 $w$；左边只用 $u,v$ 有界以及 $B_i u,B_i v$ 或 $H u,H v$ 二次可积。分别代入 (3) 的两枚原函数即得 (4)。没有将 $\phi(f)$ 的乘法作用在任意无界向量上。

以 $X$ 的整场概率空间作共同实现。空间坐标仍记作 $y$，法向坐标为 $t$。对实光滑紧支体窗 $g$ 取 $Z=\exp(i X(g))$。以 $\delta_w$ 表将读数的支撑按欧氏刚体速度 $w$ 移动的导数，所以 $\delta_w Z=i Z X(-w\cdot\nabla g)$，$\delta_j$ 表常向量平移。取 $w_i(y,t)=(-t e_i,y_i)$。则
$$
          E[\phi(f)\,\delta_{w_i} Z]
                         =E[\phi(y_i f)\,\delta_3 Z].               \tag{5}
$$

先设 $g$ 避开高度零，$Z$ 为上方读数 $F$ 与下方读数 $\theta G$ 的乘积。给定真面后两侧独立；按[刚体通量][flux]，$\delta_{w_i}$ 作用在上方读数后取预测，给 $-B_i u_F$，作用在下方给 $+B_i u_G$，$\delta_3$ 同样给 $-H,+H$。这里上方读数是光滑紧支体窗指数，刚体作用在二次空间可微，亦可将刚体公式先用于有界柱函数的群卷积再取极限。于是 (4) 给出 (5)。

不能只对避开一层的 $g$ 宣称 (5)。取偶光滑 $\chi$，在零邻域为零，$|s|\ge1$ 时为一，以 $g_\epsilon=\chi(t/\epsilon)g$ 代入。指数及其不含截断导数的项强收敛，由面迹均方连续、Wick 和有限体窗支撑即可。截断导数项为
$$
       X\big(\epsilon^{-1}\chi'(t/\epsilon)\,b(y)g(y,t)\big),
                    \qquad b(y)=1\ {\rm 或}\ y_i .
$$
换成 $t=\epsilon s$，在有限 $s$ 范围内，被积的面磁窗二次强趋于同一个 $\xi(b g(\cdot,0))$，而 $\int\chi'=0$。所以这整项趋零。指数的模为一，各项可与 $\phi(f),\phi(y_i f)$ 作二次配对。两侧切口在此相消，得到任意 $g$ 的 (5)。

## 立体标量协变

令 $\phi_t(f)$ 为沿法向平移 $t$ 后的面读数。对光滑紧支体窗 $h$ 定义
$$
                    \Phi(h)=\int_{\mathbb R}\phi_t(h_t)\,dt,
                         \qquad h_t(y)=h(y,t).
$$
这是整场二次空间的连续线性映射。事实上 (3) 在固定紧支上由有限个光滑半范数控制，整场平移强连续可先在指数柱函数上证明再用稠密性。

在高度 $t$，绕该层的相应转动速度是 $w_i+t e_i$。因此平移 (5)，再用面内平移协变，有
$$
 E[\phi_t(h_t)\delta_{w_i} Z]
    =E[\phi_t(y_i h_t)\delta_3 Z]
                         -t E[\phi_t(\partial_i h_t) Z] .
$$
这里 $E[\phi_t(b)\delta_i Z]=E[\phi_t(\partial_i b) Z]$。第一项对 $t$ 积分时，把平移导数移到窗上，得
$$
       E[\Phi(h)\delta_{w_i}Z]
           =E[\Phi(y_i\partial_t h-t\partial_i h)Z]
           =-E[\Phi(\delta_{w_i}h)Z].
$$
应用于同时转动后的 $h,g$，按一参数群积分；指数柱函数在整场二次空间中全。故 $\Phi$ 对这两组转动均为标量，
$$
            \Phi(h\circ R^{-1})=\mathcal U(R)\Phi(h),                \tag{6}
$$
其中 $\mathcal U(R)$ 为原三维磁场的作用。式中不带未知的自旋矩阵或磁单位因子。此处只用了欧氏旋转。

## 从两种垂直带删除平面外部

若 $\operatorname{supp} f\subset(-r,r)^2$，则 $\phi(f)$ 同时可测于整张面以及两份竖直开带
$$
                         \{|y_1|<r\},\qquad \{|y_2|<r\}
$$
的体场。确实 $\Phi(f(y)\eta_\epsilon(t))$ 在 $\eta_\epsilon$ 为法向近似单位时强趋于 $\phi(f)$。对任一指定竖带，用 (6) 把积分所用的法向转到该带法向，积分中的每个面只需该带内的体场，因为原磁迹在带内可由薄层磨光恢复。二次极限保留可测性。

由 t13s [条件片表中的两个条件比较][piece]，这推出
$$
                    \phi(f)\ \text{可测于}\,
                 \sigma\big(\xi|_{(-2r,2r)^2}\big).                 \tag{7}
$$
具体地，令 $H_0$ 为几何平面，先取 $E=H_0$。若已经可测于 $E$ 的面记录，取其内一块有限直角矩形 $K$，与上述两条带中的一条有正距。给定 $E\setminus K$ 后，$K$ 的面记录和该带体记录的条件联合律等价于条件边际的乘积，因前者直径有限。带内可只读去掉水平面后的体窗；略去薄邻带在均方中无损。两份可测性迫使 $\phi(f)$ 条件于 $E\setminus K$ 后为常数，因在乘积概率空间中两份独立记录的共同函数为常数。面上各矩形边界的去留不影响可测性，由二点核面可积。

取 $L>2r$，在 $(-L,L)^2$ 中依次去掉 $2r\le |y_1|<L$ 的两块，再去掉 $|y_1|<2r,\ 2r\le |y_2|<L$ 的两块。于是只剩中央方片和框外。给定中央方片后，任一固定紧支有界体指数与框外面记录的条件密度比为 $1+o(1)$，由同一[片表比较][piece]，先去掉水平面薄邻带即可。因此将指数投到中央片并框外的结果在二次空间趋于只投中央片的结果。与 $\phi(f)$ 配对并用指数稠密性得 (7)。这一步没有把无穷带的两份概率律直接当作等价。

## 严格幂排除

取实光滑紧支非负概率窗 $\varphi$，$\varphi_{h,y}$ 为中心 $y$、长度 $h$ 的面内缩放。由 (3) 及 (7)，$\phi(\varphi_{h,y})$ 是中心化的 $O(h)$ 片内读数且
$$
                  \|\phi(\varphi_{h,y})\|_2\le C h^{-1/2}.
$$
对任何距 $y$ 至少 $s\gg h$ 的局部二次读数 $W$，按[相对混合][mix]及[滑动幂][power]，
$$
       |E[W\phi(\varphi_{h,y})]|
                   \le C \|W\|_2 (h/s)^\alpha h^{-1/2}.
$$
此处用未给记录时两组的密度比，允许 $W$ 为面片读数。若 $W$ 到 $\operatorname{supp} f$ 有正距，对 $y$ 以 $f$ 加权积分并送 $h\downarrow0$，$\alpha>1/2$ 给
$$
                       E[W\phi(f)]=0 .
$$
由 (3) 的连续性，磨光的 $\phi$ 的积分确实趋于 $\phi(f)$。

最后将固定 $f$ 用长度 $\ell$ 的有界重数光滑片分割成 $f_j$，非零项 $O_f(\ell^{-2})$ 枚。每片 $\|\phi(f_j)\|_2^2\le C_f\ell^3$，将 (3) 缩放后对单位紧支窗的 Fourier 低频用一次范数，高频用二次范数即可。由 (7) 及其平移版，中心距大于 $C\ell$ 的任意两片协方差恰为零。因此 $\|\phi(f)\|_2^2\le C_f\ell$。令 $\ell\downarrow0$，违背 $D\phi=f\psi$，证明 (1)。

## 乘子闭包

(2) 左端的正交补 $\mathcal N$ 是 $\mathcal R$ 的闭子空间，同时对所有有界位置乘子和水平平移不变。若其中有非零 $a$，先在 $y$ 上作平移卷积，仍在 $\mathcal N$ 中并可取得非零连续向量值函数 $a_0$。选 $a_0(y_0)=\psi\ne0$。给一枚紧支窗 $f$，在其支撑上取小方格分割，在中心为 $y_j$ 的格中用 $f(y)a_0(y-y_j+y_0)$。每份乘上格指示函数后属于 $\mathcal N$，有限和在网格缩小时强趋于 $f\psi$。这与 (1) 矛盾，故 (2) 成立。

[closure]: ../../20261211-ising-kac-fold/generator/closure.md
[flux]: ../../20261211-conformal-locality/choice/comparison/flux.md
[piece]: ../../20261211-tangent-uniqueness/fk/subplane.md
[rank]: ../../20261211-ising-c4-05/energy/rank.md
[fourier]: ../../20261211-ising-c4-05/evolution/defect.md
[chain]: ../../20261211-ising-c4-05/energy/chain.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
