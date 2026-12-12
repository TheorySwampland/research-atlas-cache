# 双锥排序与圆盘互信息的正矩

**状态**　#107 的信息论推导，尚待复核。由两个锥上的真空 Markov 性、强次可加性和共形几何得到一个凸性定理。它给出 $F_{\rm MI}$ 的正矩公式。这里 $F_{\rm MI}$ 是对称互信息处方的盘常数。转回题面还需处理全局扇区，得到标量锐常数还需应力估计。

[Grimaldi 2611.41674v1 §3](https://arxiv.org/html/2611.41674v1#S3) 用大 $N$ 二面体全息熵不等式推出 $F\ge\pi^3 C_T/3$。自由标量已排除这个较强结论的普适性。下面只对两个锥上各自旋转的切口排序，用一般 SSA 代替全息熵假设。它与 [Casini–Testé–Torroba 2103.15847v2 §2](https://arxiv.org/html/2103.15847v2#S2) 的单端旋转有区别。两个锥的相关变形保证变形前后都只涉及一个同心变量。

## 定理

在 $2+1$ 维 Minkowski 空间中取真空互信息。假定以下输入。

* 两个严格类空分离的有界球形因果域之间的互信息有限、共形不变，满足包含单调性。外部区域按共形紧化处理。把内半径 $\rho$ 的盘和外半径 $R$ 的盘补作配对，定义

    $$
    J(z)=I(D_\rho:D_R^c),\qquad
    z=\frac{2\sqrt{\rho R}}{R-\rho}
    =\frac1{\sinh(\tfrac12\log(R/\rho))}.
    $$

    也可写成 $\tau=\log((R+\rho)/(R-\rho))$，$z=\sqrt{e^{2\tau}-1}$。这里 $\tau$ 是交比的对数变量，不能与 $\log(R/\rho)$ 混用。
* 一个锥上的正且有限的分段光滑切口按射线逐点交、并。真空在这些交并操作中满足 Markov 等式，见 [1802.04278v3](https://arxiv.org/abs/1802.04278v3) 和 [2103.15847v2 (2.1)–(2.4)](https://arxiv.org/html/2103.15847v2#S2.SS1)。另一锥上对补区域也使用该等式。对两个严格分离的锥片作并时使用通常的 SSA。只需这些操作给出的有限互信息不等式，若用共同调节器实现，则要求取极限时仍成立。具体代数约定需满足这些输入。
* 取球形区域的远距聚类 $J(0^+)=0$。取对称窄缝展开 $J(z)=\pi\kappa z-2F_{\rm MI}+o(1)$，$z\to\infty$。这与 [2307.05164v2](https://arxiv.org/abs/2307.05164v2) 中间半径周长除以缝宽的处方相符，因为 $\pi(R+\rho)/(R-\rho)-\pi z\to0$。这两个端点输入只用于矩公式。

在前两项下 $J$ 在 $z>0$ 凸。若再满足端点条件，令 $\mu=J''$ 为开半轴上的分布导数，则

$$
\boxed{
\mu\ge0,\qquad
\pi\kappa=J'_+(0)+\int_0^\infty d\mu(t),\qquad
2F_{\rm MI}=\int_0^\infty t\,d\mu(t).
}
\tag{1}
$$

因此 $F_{\rm MI}\ge0$。若 $J(z)=o(z)$ 于零且在某处非零，则严格大于零。全过程不对形变 Hessian 的对角接触项作假设。

## 共同的切口格

记度规为 $-dt^2+d\mathbf x^2$，$n,m$ 为平面单位矢量。设 $0<r<1$，固定两个顶点 $c=(-r,\mathbf0)$、$b=(1,\mathbf0)$。内区域 $A$ 由 $c$ 的未来锥上从顶点到切口的部分给出，外区域 $E$ 是 $b$ 的过去锥上由顶点到切口的区域的因果补。分别记切口半径为 $g(n)$ 和 $h(m)$。$g$ 增、$h$ 减都使所用的区域增大。

要求 $\max g<(1+r)/2<\min h$。内片点 $(-r+u,un)$，$0\le u\le g(n)$，与外片点 $(1-w,wm)$，$w\ge h(m)$，其间隔平方至少为

$$
(w-u)^2-(1+r-w-u)^2=(2w-1-r)(1+r-2u)>0.
$$

两片可同时作为共同无时序面的一部分，外片在共形紧化中延伸至补区域的锥顶。所有有限次交并仍满足这一分离条件。也可把两个片沿 $(1+r)/2$ 的中间圆接起来，在固定边界的极限中取 SSA。

对每对区域 $X_i=A_i\cup E_i$，交并分别按两个分量进行，不会出现 $A_i\cap E_j$ 项。对 $X_1,X_2$ 的 SSA 与 $A_i$ 和 $E_i$ 各自的锥 Markov 等式相减，得

$$
I(A_1:E_1)+I(A_2:E_2)
\le I(A_1\cap A_2:E_1\cap E_2)+I(A_1\cup A_2:E_1\cup E_2).
\tag{2}
$$

若只取单端互信息超模性，也可再用两端同时增大的混合差 $I(A' :E')-I(A':E)-I(A:E')+I(A:E)\ge0$。在可因子化的共同调节器上它就是 $I(A'\setminus A:E'\setminus E\mid A E)$。该混合差无同一边界形变的接触项。

用固定比较排序网络反复以交、并代替两个输入，每步 (2) 使和不减。每条射线上网络对普通实数排序，所以结果按升序逐点取 $g$、按降序逐点取 $h$。各个中间形状允许出现锥上的连续折点，切口始终有界且远离顶点。

## 共形配对

取 $\xi>0$，$v=\tanh(\xi/2)<(1-r)/(1+r)$。令方向 $e$ 均匀旋转，取

$$
d=r(\cosh\xi,\sinh\xi\,e),\qquad a=-(\cosh\xi,\sinh\xi\,e).
$$

内域是顶点 $c,d$ 的钻石，外域是顶点 $a,b$ 的钻石的补。与固定锥相交给出

$$
g_e(n)=\frac r{1-v\,n\cdot e},\qquad
h_e(n)=\frac1{1+v\,n\cdot e}.
$$

这由 $(d-(-r+u,un))^2=0$ 和 $(a-(1-w,wn))^2=0$ 直接求出。对 $v$ 的限制正保证前面的严格分离。$g_e$ 和 $-h_e$ 是同一个 $n\cdot e$ 的递增函数。

在包含四顶点的 $1+1$ 平面中写 $t_\pm=t\pm\mathbf x\cdot e$，记

$$
U_\pm=\frac{(d_\pm-a_\pm)(b_\pm-c_\pm)}
{(c_\pm-a_\pm)(b_\pm-d_\pm)},\qquad
\tau=\tfrac14\log(U_+U_-),\quad s=\tfrac14\log(U_+/U_-).
$$

两个光坐标中次序均为 $a<c<d<b$。当 $s=0$ 时，可以用该平面内的两个保向 Möbius 变换把两列顶点映到同一列静态顶点。这些变换由三维共形群中保该平面的子群实现。取静态列 $(-R,-\rho,\rho,R)$ 可知 $U_\pm=e^{2\tau}=1+z^2$。故只要 $s=0$，互信息即为 $J(\sqrt{U_+-1})$。

在上述配对中 $d_\pm=r e^{\pm\xi},a_\pm=-e^{\pm\xi}$，于是

$$
U_+=U_-=\frac{(1+r)^2}{1+r^2-2r\cosh\xi},\qquad
z_*=\frac{2\sqrt r}{\sqrt{(1-r)^2-(1+r)^2v^2}}.
$$

排序前的每一项都等于 $J(z_*)$。

将所有方向等间距取 $N$ 个。逐点排序后，$n\cdot e$ 的分位数随 $N\to\infty$ 一致趋于圆周余弦分位数，与 $n$ 无关。这是因为对任意圆弧，均匀格点的计数比例与弧长比例之差至多 $2/N$，而余弦分位函数连续。故在极限中每个排序切口都是常半径切口，配对由 $u=v\cos\theta$ 给出，$\theta$ 取均匀角。常半径 $g=r/(1-u)$、$h=1/(1+u)$ 对应的可动顶点时间为 $d=-r+2g$ 和 $a=1-2h$，空间坐标均为零。代入交比得

$$
z_\theta=\frac{2\sqrt r}{1-r-(1+r)v\cos\theta}.
$$

这一步无须假设任意皱折极限的熵连续。用分位数的统一误差上下夹住两个半径，按包含单调性由常半径互信息夹住。$J$ 单调，至多有可数个跳点，$z_\theta$ 分布无原子。所有参数在固定紧子区间内，故排序和除以 $N$ 后收敛至相应角平均。

## 凸性与正矩

写 $\lambda=v(1+r)/(1-r)$。于是

$$
\boxed{
J(z_*)\le \frac1{2\pi}\int_0^{2\pi} J(z_* H_\lambda(\theta))\,d\theta,\qquad
H_\lambda(\theta)=\frac{\sqrt{1-\lambda^2}}{1-\lambda\cos\theta},\quad
\mathbb E H_\lambda=1 .
}
\tag{3}
$$

参数 $z_*>0$、$0<\lambda<1$ 可以独立指定，因为 $2\sqrt r/(1-r)=z_*\sqrt{1-\lambda^2}$ 有唯一解 $0<r<1$。均值由半角代换得到。

可沿尺度作正平滑 $J_\epsilon(z)=\int\eta_\epsilon(t)J(ze^t)dt$，保留 (3)。对平滑函数用 $\lambda\downarrow0$，因为 $\mathbb E(H_\lambda-1)^2=\lambda^2/2+O(\lambda^4)$ 且均值偏差严格为零，得 $z^2 J_\epsilon''(z)\ge0$。让平滑宽度归零可知 $J$ 有凸代表。单调性将任何一点夹在左右连续值之间，故 $J$ 自身就是这个代表。

由窄缝展开，凸函数的右导数单调趋于 $\pi\kappa$。远距聚类与单调性给 $0\le J'_+(0)\le\pi\kappa$。因此

$$
2F_{\rm MI}=\lim_{z\to\infty}[\pi\kappa z-J(z)]
=\int_0^\infty[\pi\kappa-J'_+(t)]dt
=\int_0^\infty u\,d\mu(u)
$$

由非负积分换序成立。无需对窄缝余项求导。

## 与题面的距离

若圆盘互信息处方已经与球面常数匹配，(1) 把锐常数问题改成对正测度一阶矩的下界 $\int t\,d\mu\ge2 k_s C_T$。对一般全局完成，两者差额应按 $2F=2(F-F_{\rm MI})+\int t\,d\mu$ 保留。有限群投影、拓扑扇区可能影响这一步。球面应力二点系数没有因 (1) 本身而得到估计。

## 有限相对 boost

这个排序还能给出非同心球的局部约束。以下用 $s$ 以外的符号 $d_H$ 表示相对双曲距离。设

$$
U_\pm-1=z^2e^{\pm d_H},\qquad D=\partial_{\log z}.
$$

约定交换光坐标使 $d_H\ge0$。故 $d_H$ 与前面定义的 $s=\frac14\log(U_+/U_-)$ 不同。记互信息为 $J(z,d_H)$，$J(z,0)=J(z)$。下文假定该两变量函数在有限分离内二次连续可微，在对称轴作光滑偶延拓。此处只要求球族可微。下面用有限差分和正平滑处理切口 Hessian，毋须预设其非局部核。

把固定锥顶点化为 $c=(-1,\mathbf0), b=(1,\mathbf0)$。为简化计算，以下辅助向量的内积改用时间正号 $P\cdot Q=P^0Q^0-\mathbf P\cdot\mathbf Q$。令 $L_n=(1,n)$，用

$$
g(n)=(1+P\cdot L_n)^{-1},\qquad
h(n)=(1-Q\cdot L_n)^{-1}
$$

表示两条球形切口。取 $P,Q,e_0-Q$ 严格未来类时，$e_0=(1,\mathbf0)$。确实，内域的可动顶点为 $d=c+2(e_0+P)/(e_0+P)^2$，外域的可动顶点为 $a=b-2\overline{(e_0-Q)}/(e_0-Q)^2$，横线只反转空间分量。记 $\rho_1=\sqrt{P^2},\rho_2=\sqrt{Q^2}$。两不变量为

$$
z=(\rho_1\rho_2)^{-1/2},\qquad
\cosh d_H=\frac{P\cdot Q}{\rho_1\rho_2}.
\tag{4}
$$

为核对 (4)，令 $A=e_0+P,\ B=e_0-Q$。代入四顶点的间隔平方可得
$$
\frac{(d-a)^2(b-c)^2}{(c-a)^2(b-d)^2}
=1+\frac{2P\cdot Q+1}{P^2 Q^2},\qquad
\frac{(d-c)^2(b-a)^2}{(c-a)^2(b-d)^2}
=\frac1{P^2Q^2}.
$$

左端分别为 $U_+U_-$ 和 $(U_+-1)(U_--1)$。每个 $z>0,d_H\ge0$ 都有落在所述开域的代表，可取 $P$ 静止、$Q$ 的模长充分小。

### 两个算子

令 $a_H=\cosh d_H,\ b_H=\sinh d_H$。则在 $d_H>0$ 有

$$
\begin{aligned}
\mathcal A J
&=\left[\frac{D^2-2D}{4}-\partial_{d_H}^2-\coth d_H\,\partial_{d_H}\right]J\ge0,\\
\mathcal B J
&=\left[\frac{a_H}{4}D^2+b_H D\partial_{d_H}+a_H\partial_{d_H}^2+\frac1{b_H}\partial_{d_H}\right]J\ge0.
\end{aligned}
\tag{5}
$$

第一式是单端旋转。对 $\mathbf P\mapsto\mathbf P+\epsilon n$ 的旋转族逐点排序，排序后的常数增量是 $P^0\mapsto P^0+\epsilon\cos\theta$，因为每个方向上变化的都是 $P\cdot L$。用前述夹逼和二阶展开即得 $\Box_P J\ge0$。对 $Q$ 亦然，乘相应的 $\rho_i^2$ 得 $\mathcal A$。

第二式是混合不等式 $\partial_P\cdot\partial_Q J\ge0$ 乘 $\rho_1\rho_2$。给出一个不假设任意形变两次可微的证明。将 $P\cdot L_n,Q\cdot L_m$ 分别换成正光滑函数 $p(n),q(m)$，取 $q<1$。增大任一函数都使相应区域缩小，故沿任意两非负方向在两端各作一次增量，混合差非负。取角度 $\theta_i=2\pi i/N$，$N>K+1$，并取

$$
\phi_i(\theta)=\frac1{N(K+1)}
\left|\sum_{j=0}^{K}e^{ij(\theta-\theta_i)}\right|^2.
$$

离散 Fourier 正交性给 $\sum_i\phi_i=1$ 和 $\sum_i\phi_i(\theta)n_i=(K/(K+1))n(\theta)$。因此

$$
1-\frac{K}{K+1}n\cdot m=\sum_i \phi_i(n)(1-n_i\cdot m)
$$

是一组非负分离积。在包含这些三角多项式的有限维系数空间内，用非负紧支测试函数平滑互信息，保留每个混合差的不等号。局部有界由常数切口夹逼，联合可测性也可用常数方向的上下阶梯逼近得到，单调跳点在每条常数方向直线上至多可数。平滑后可将混合偏导与右侧各分离积配对相加，得到
$$
\partial_{P^0}\partial_{Q^0}J_{\rm sm}-
\frac{K}{K+1}\sum_{i=1}^2\partial_{P^i}\partial_{Q^i}J_{\rm sm}\ge0.
$$

限制到球族，缩小平滑宽度。平滑值由球形切口的正负常数微移夹逼，局部一致趋于 $J$。在 $P,Q$ 上先按分布取极限，再用球族的可微性，最后 $K\to\infty$，即得所需混合不等式。

为检查链式法则，记 $U=P/\rho_1,V=Q/\rho_2$。有 $\rho_1\partial_P a_H=V-a_H U,\ \rho_2\partial_Q a_H=U-a_H V$，两者内积为 $a_H b_H^2$，且 $\rho_1\rho_2\,\partial_P\cdot\partial_Q a_H=1+a_H^2$。因此混合算子为 $a_H D^2/4+b_H^2D\partial_{a_H}+a_H b_H^2\partial_{a_H}^2+(1+a_H^2)\partial_{a_H}$。换回 $d_H$ 给出 (5)。

### 截距的单调方向

将 $a_H\mathcal A+\mathcal B$ 合并消去角向二阶导数，得到

$$
\boxed{
(D+2\tanh d_H\,\partial_{d_H})(D-1)J\ge0.
}
\tag{6}
$$

故截距 $(D-1)J$ 沿 $\sinh(d_H)/z^2$ 为常数的曲线随 $z$ 单调增加。在 $d_H=0$ 时这退化为 $z^2 J''(z)\ge0$。只要有前述聚类，沿每条特征线的截距均非负。确实，固定 $P$ 静止的代表，按包含夹逼有

$$
J(ze^{-d_H/2},0)\le J(z,d_H)\le J(ze^{d_H/2},0).
$$

在固定 $d_H$ 处，增大 $z$ 可以只减小 $P$ 的模长，所以 $DJ\ge0$。沿特征线向零端时 $d_H\to0$，由 $(D-1)J\ge-J\to0$ 得结论。

此外，只旋转 $Q$ 得

$$
J(z,d_H)\le \frac1{2\pi}\int_0^{2\pi}
J\left(\frac{z}{\sqrt{a_H-b_H\cos\theta}},0\right)d\theta
\le \pi\kappa z\,\Phi(d_H),
$$

其中 $\Phi(d_H)$ 是 $(a_H-b_H\cos\theta)^{-1/2}$ 的角平均。故 $J(z,d_H)/z$ 在固定 $d_H$ 上单调不减且有上界。这些有限分离不等式都不假定全息极限。

## 双锥条件本身的限制

即使保留正切口上的联合超模性、稳定子群作用、(3) 与 (5)–(6)，也不能仅凭这些条件得到 $F_{\rm MI}/\kappa$ 的严格正统一下界。下面是一族用于检验推理的函数。它们并没有定义全套局域算符、任意区域的熵或一套缝合的 CFT。

取 $c=(-1,\mathbf0), b=(1,\mathbf0)$，$p(n)=1/g(n)-1>0$，$q(m)=1-1/h(m)>0$。令 $d\sigma=d\theta/(2\pi)$，$L_n=(1,n)$，$w=L_n\cdot L_m=1-n\cdot m$。对 $A,\lambda>0$ 定义

$$
\mathcal I_\lambda[p,q]
=A\int_{S^1}\int_{S^1}
\frac{\log(1+\lambda w/[p(n)q(m)])}{w}\,d\sigma(n)d\sigma(m).
\tag{7}
$$

$w=0$ 处按连续极限解释。只需考虑有正下界的光滑函数及其有限交并。也可把定义域拓宽为所有这类 $p,q>0$，以免坐标图的 $q<1$ 限制影响群作用。

* 被积函数非负，对 $p,q$ 分别递减，固定一端时关于另一端的逐点交并满足加法等式。其两端混合偏导（省略 $A$）为 $\lambda/(pq+\lambda w)^2>0$，所以对两个区域同时交并的 (2) 成立。这里说的是本函数的单端超模取等，不能据此推出一般理论的双区域真空是 Markov 态。
* 对未来向 Lorentz 变换令 $L_{n'}=\Lambda L_n/d(n)$，$d(n)=(\Lambda L_n)^0$。则 $d\sigma(n')=d\sigma(n)/d(n)$，$w'=w/[d(n)d(m)]$。若 $p'(n')=p(n)/d(n)$，$q'(m')=q(m)/d(m)$，(7) 不变。这包括球族的 $P,Q\mapsto\Lambda P,\Lambda Q$。另有 $p\mapsto c_0p,\ q\mapsto q/c_0$ 的不变性，$c_0>0$。故球族只依赖 (4) 的两个不变量，满足以上排序和微分不等式。
* 同心球取 $p,q$ 为常数，$p q=z^{-2}$。角积分先求导给出

    $$
    J_\lambda'(z)=
    2A\lambda z\int_0^{2\pi}\frac{d\theta/(2\pi)}{1+\lambda z^2(1-\cos\theta)}
    =\frac{2A\lambda z}{\sqrt{1+2\lambda z^2}},
    \qquad
    J_\lambda(z)=A(\sqrt{1+2\lambda z^2}-1).
    $$

因此 $J_\lambda(0)=J_\lambda'(0)=0$，$\pi\kappa=A\sqrt{2\lambda}$，$2F_{\rm MI}=A$。直接代回 (1)，正测度为 $2A\lambda(1+2\lambda z^2)^{-3/2}dz$。固定 $\kappa>0$ 取 $A=\pi\kappa/\sqrt{2\lambda}$，则 $F_{\rm MI}/\kappa=\pi/(2\sqrt{2\lambda})\to0$。

这些函数没有通过一般场论的算符展开、跨几何熵约束或总应力检验。特别地，大 $\lambda$ 时小 $z$ 的二次系数 $A\lambda$ 会增大。这个例子只限于说明已列出的双锥排序条件所控制的量，不能用于否证 #107。
