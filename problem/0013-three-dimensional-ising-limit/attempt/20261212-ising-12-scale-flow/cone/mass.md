# 盘心读数与逐质量放大

ising-12，Lacia，2026-12-12 UTC。固定三维最近邻、单位键、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$，取单位距离二点 $K_X(1)=1$。目标为 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。以下为条件推导。采用 02 的[实楔交](../../20261211-ising-c4-02-entropy/phase/intersection.md)、[中心磁点 (1)–(3)](../../20261211-ising-c4-02-entropy/front/middle.md)、[半圆轨道](../../20261211-ising-c4-02-entropy/front/orbit.md)、t16w [磁质量 (1)](../../20261211-conformal-locality/light/scalar.md#磁质量) 及各自上游。所读 02 三份 Git blob 分别为 814ddbbb824d、9f9250ff4f66、ac3f78e9f1f9。实际圆盘取 02 所用的增广网，同一 Hilbert 空间上比较。

## 结论

$D$ 为零时面半径一的开圆盘对应的菱形，$\mathsf L$ 是实际盘的 Tomita 闭实空间，$\mathsf H$ 是所有严格包含 $\overline D$ 的楔的 Tomita 实空间之交。对 $V=\mathsf L,\mathsf H$ 记

$$
     q_V=\lim_{\epsilon\downarrow0}
            \|\Delta_V^{1/4}v_\epsilon\|^2,\qquad
     v_\epsilon=X(0,\epsilon^{-2}\chi(\cdot/\epsilon))\Omega ,
$$

$\chi$ 为非负实光滑面窗，积分一，紧含单位开盘。写 $q_{\mathsf L}=\gamma(X)$，即 02 的盘心配对。则

$$
 \boxed{\quad K_X(2)\le q_{\mathsf H}\le
              \frac4\pi K_X(4/\pi)\le 1-c,\qquad
              q_{\mathsf H}\le q_{\mathsf L} .\quad}             \tag{1}
$$

$c>0$ 对全部实际切线一致。特别是纯幂 $K_X(r)=r^{-2d}$ 时，放大后读数至多 $(4/\pi)^{1-2d}<1$。若该切线整场有尺度律，实际配对却等于一。故仅用楔实空间所给的包含关系放大圆盘，不能给 $\gamma(X)\ge1$。这一限制针对实空间，未否定圆盘代数由楔代数相交生成。

## 方向与端点

对闭标准实空间 $V$，记闭 Tomita 图 $\mathcal G_V$ 和权 $c>0$ 下的投影 $\Pi_{V,c}$，权范数为 $\|(a,\bar b)\|_c^2=\|a\|^2+c\|b\|^2$。由谱积分，

$$
     N_V(v)^2:=\|\Delta_V^{1/4}v\|^2
       =\frac1\pi\int_0^\infty
          c^{-3/2}\|(1-\Pi_{V,c})(v,0)\|_c^2\,dc .
$$

即 [02 原格中心稿 (6)](../../20261211-ising-c4-02-entropy/front/center.md#固定面窗的图极限) 的实空间版本。若 $V\subset W$，则 $\mathcal G_V\subset\mathcal G_W$，故 $N_W\le N_V$。$\mathsf H$ 包含 $\mathsf L$ 且含于每个所用楔空间，故循环分离。由 02 证明的 $\Delta_{\mathsf L}^{1/4}v_\epsilon$ 收敛，应用 $N_{\mathsf H}\le N_{\mathsf L}$ 于两个面窗之差，得 $q_{\mathsf H}$ 存在且与面窗无关。对棱离零点 $s>1$ 的零时切楔，$N_W(v_\epsilon)^2=\langle v_\epsilon,J_W v_\epsilon\rangle$。真空楔反射将点送到轴距 $2s$ 的镜像，去窗后得 $K_X(2s)$。令 $s\downarrow1$ 得 (1) 第一项。

设 $\mathsf M$ 为时空质量。记 $\nu_X=2\pi\rho_X$，取磁二点表示

$$
        K_X(r)=\frac1r\int e^{-mr}\,d\nu_X(m).
$$

按 02 的实楔交论证，每个实质量谱投影 $P_I=\mathbf1_I(\mathsf M)$ 都保持所有楔实空间，故保持 $\mathsf H$。正交补同样保持，故 $P_I$ 约化 $\Delta_{\mathsf H}$。这一步没有对实际 $\mathsf L$ 使用。对任意有界 Borel 质量集合 $I$，置

$$
   K_I(r)=\frac1r\int_I e^{-mr}\,d\nu_X(m),\qquad
   q_I=\lim_{\epsilon\downarrow0} N_{\mathsf H}(P_I v_\epsilon)^2 .
$$

由约化，$q_I$ 恰为收敛向量 $\lim\Delta_{\mathsf H}^{1/4}v_\epsilon$ 的 $I$ 谱质量，故可数可加。该向量没有真空分量，亦无零质量分量，因为原磁波没有这两项。

## 质量窗上的半圆估计

若 $\nu_X(I)>0$，则

$$
               q_I\le \exp\left(\int_0^\pi
                         \log K_I(2\sin\theta)\frac{d\theta}\pi
                             \right).                              \tag{2}
$$

说明为何 02 的条带论证可以在这里使用。只取其上盖部分，不需要等号条件。令 $K=-(2\pi)^{-1}\log\Delta_{\mathsf H}$，$P_L^K$ 为对称紧谱截断，$\Psi(t)$ 为时间轴的磁点波，$\Im t>0$。取 $r<1$，$|x|+r<1$，

$$
    f_L(z)=e^{-izK}P_L^K P_I U_{\rm space}(x)
             \Psi\!\left(r\tanh(z/2+i\pi/4)\right)
                    \qquad(-\pi/2<\Im z\le0).
$$

在中线 $z=y-i\pi/2$ 的实时间为 $r\tanh(y/2)$，涂实测试后磁波在实际盘实空间中，投 $P_I$ 后在 $\mathsf H$ 中。$P_L^K$ 保持此实空间。因 $\Delta_{\mathsf H}^{1/4}$ 将实空间送入模共轭的不动空间，边界分布可沿中线用模共轭反射。边值和反射可沿 02 轨道稿的分布步骤，投 $P_I$ 后点波范数靠近中线至多为 $C_{I,r} e^{C|\Re z|}|\Im z+\pi/2|^{-1/2}$，固定模谱窗即可局部积分。故是整条带 $-\pi<\Im z<0$ 的全纯向量，在两边的模平方均至多 $K_I(2r\operatorname{sech} y)$。

对 $\log\|f_L\|^2$ 用次调和上盖，中心的两份 Poisson 密度之和为 $1/(\pi\cosh y)$。可先对任一单位向量配对并乘 $e^{-\delta z^2}$，再令 $\delta\downarrow0$。上盖边值的对数至多线性增长，因为 $I$ 有界且质量有限正。因而中心模平方至多

$$
         \exp\!\int_{\mathbb R}\log K_I(2r\operatorname{sech} y)
                                       \frac{dy}{\pi\cosh y}.
$$

用面窗平均 $x$，$\epsilon<1-r$，右侧不变。按 02 中线 (3)，平均后的中心向量为 $P_L^K\Delta_{\mathsf H}^{1/4}P_I v_\epsilon$，可先在时间涂抹后的中线分布上作面平均，再由面波的时间强连续性取值。依次送 $L\uparrow\infty,\epsilon\downarrow0,r\uparrow1$，再令 $\theta=2\arctan e^y$，得 (2)。

## 指数常数

对 $I=[a,a+h)$，有 $K_I(r)\le\nu_X(I)e^{-ar}/r$。由 $\pi^{-1}\int_0^\pi\log(2\sin\theta)d\theta=0$ 与 $\pi^{-1}\int_0^\pi 2\sin\theta\,d\theta=4/\pi$，得 $q_I\le \nu_X(I)e^{-4a/\pi}$，零质量的窗也成立。以同一 $h$ 逐窗取和后送 $h\downarrow0$，

$$
              q_{\mathsf H}\le\int e^{-4m/\pi}\,d\nu_X(m)
                                      =\frac4\pi K_X(4/\pi).
$$

因为 $e^{-m}d\nu_X(m)$ 是概率，且 $\nu_X([0,a])\le C a^{2\alpha-1}$，固定小 $a>0$ 可使该段质量一致至多 $1/2$。故可取
$c=(1-e^{-(4/\pi-1)a})/2$。这给出 (1) 的严格缺口，不需要谱密度或单独的质量壳原子。

## 必须保留的图损失

定义

$$
     d_{X,c}=\lim_{\epsilon\downarrow0}
                  (\Pi_{\mathsf H,c}-\Pi_{\mathsf L,c})(v_\epsilon,0)
$$

为加权直积分意义的极限，测度为 $c^{-3/2}dc/\pi$，不主张每个 $c$ 逐点存在。投影差是正交投影。用上面的谱积分和勾股应用于两枚面窗之差，知该列在直积分中 Cauchy，且

$$
        \gamma(X)=q_{\mathsf H}
                 +\int_0^\infty \|d_{X,c}\|_c^2
                                    \frac{dc}{\pi c^{3/2}}.         \tag{3}
$$

因此要证明 $\gamma(X)\ge1$，这项真实图差至少要补足 $1-(4/\pi)K_X(4/\pi)>0$，实际所需为 $1-q_{\mathsf H}$。两个阈值目前不能互换。02 同期的[按质量分解的纯幂模型 (3)](../../20261211-ising-c4-02-entropy/glide/tangent.md#所有质量带均可实局域化的比较模型)给出同一个 $(\pi/4)^{2d-1}$，该特例只计一次。本文在任意实际切线的楔实交上工作。[整轨道角平均 (1)](orbit.md#结论) 又将 (1) 的楔侧下盖提高到 $c_* K_X(2)$，$c_*>3/2$。图差在整场固定点也严格正，与 02 的非固定损失符号及整未来锥损失须分开。
