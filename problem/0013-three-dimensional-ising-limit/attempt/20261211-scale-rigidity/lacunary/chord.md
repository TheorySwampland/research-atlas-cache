# 两个标记位置的弦长消去

取[带权标记传递 (1)–(6)](hodge.md)的记号及输入。另用 t13v [位置运动 (1)–(2)][motion]、[05 旋度 (1)][curl]、[四维尾 (5)](tail.md)。$H$ 为物理时间生成元，$K$ 为无权标记生成元，$\Pi$ 为不带权的闭梯度投影。令 $u=u_F$ 为任意固定有界正高度紧支读数的预测，$b=Du$，$c_u=c_F$ 为[两标记核 (1)][kernel]中的对称三点系数。

## 球面三个坐标

任取 $r>0$ 及平面内的中心 $x$，写
$$
  q(y)=\frac{r^2+|y-x|^2}{2r},\qquad
     n(y)=\frac{(y_1-x_1,\ y_2-x_2,\ r-q(y))}{q(y)}
                  \ \in S^2 .
$$
令 $T$ 是[带权谱隙稿](hodge.md)中在 $\mathcal V_{\max}$ 上的标量算子 $T_q^{\max}$。位置权 $p$ 在预测上作用记为 $L_p$，特别 $B_{i,x}=L_{y_i-x_i}$。置
$$
     \mathcal L_{r,x}(u)
       =\sum_{i=1}^3\inf_{a\in\mathcal R}
                \|\sqrt q\,(n_i b-a)\|_{\mathcal E}^2 .
$$
则
$$
 \boxed{\begin{aligned}
     \mathcal L_{r,x}(u)
        &=2r\,\langle u,H u\rangle
              -r^2\|T^{-1/2} H u\|^2
              -\sum_{i=1}^2 \|T^{-1/2} B_{i,x}u\|^2,\\
     0\le\mathcal L_{r,x}(u)
        &\le E\iint |y-z|^2 |c_u(y,z)|^2\,M(dy)M(dz).
 \end{aligned}}                                                   \tag{1}
$$
逆仅在去真空空间取。右端上盖不随中心和高度改变。这里的 $T$ 用极大型域，未证明两种带权型域自动相同。

### 梯度投影

$\sqrt q D\mathcal V_{\max}$ 等于所有 $\sqrt q a\in\mathcal E$ 且 $a\in\mathcal R$ 的集合。为看非平凡方向，按[平方余项 (1)](trap.md)所用的平移实现，将 $a$ 识别为 $C w$，$C=DH^{-1/2}$，$w\perp\Omega$。带权位置二次矩有限，故该稿的二维分部积分给
$$
        \int |p|^{-1}\|\widehat a(p)\|^2\,d\bar p<\infty .
$$
这里 Fourier 变换用各位置搬回零点的坐标，位置乘子在两种表示间的范数由先在预测上截断、再作无权梯度逼近得到，亦见[位置梯度稿 (3)](rotate.md)。由 $H\ge|p|$，$H^{-1/2}w$ 存在且在 $\mathcal V_{\max}$，梯度就是 $a$。

在 $\mathcal V_{\max}$ 上，$u_F$ 属于 $T$ 的算子域且 $T u_F=L_q u_F$。事实上先在 $q$ 的有界截断上配对任意型域测试，再令截断半径趋于无穷；左边用带权 Cauchy，右边用[二次权远尾 (3)](../traceprobe/bracket.md)的二次强极限。$\sqrt q\,n_i b$ 向带权梯度的投影范数平方因此是 $\|T^{-1/2}L_{q n_i}u\|^2$。三份未投影向量的平方和为 $\langle u,T u\rangle$。第三份 $L_{q n_3}=rH-T$ 代入即给 (1) 首行。

### 弦长

在 [05 旋度 (2)][curl] 中取光滑位置乘子 $n_i$，
$$
         d(n_i b)_{yz}=(n_i(y)-n_i(z)) c_u(y,z).
$$
虽不紧支，乘积在无权闭型域中。可先取大截断，记录导数只乘确定性有界函数，额外跳项用[全平面尾 (1)][tail]及 $b$ 有界，权差由 $C_{r,x}\min(1,|y-z|)$ 控制。故型收敛，按[带权标记稿](hodge.md)的有界向量段也在其每个有界权域中。带权范数由 $b$ 的二次位置能量控制。关键是逐对恒等式
$$
            q(y)q(z)\sum_{i=1}^3|n_i(y)-n_i(z)|^2=|y-z|^2 .
$$
因此三份加权旋度的平方和恰是 (1) 的右端，也是有限量，见[位置运动 (1)][motion]的尾部积分。适用[带权标记 (2)](hodge.md)，证第二行。

## 单个磁点的旋度能量

取 $u=u_t^0=E[X(0,t)\mid\xi]$，$g_X(t)^2=K_X(t)$ 为磁二点。记 $Z_i u=(1-\Pi)y_i D u$。则
$$
 \boxed{\quad
       2\sum_{i=1}^2\|K^{1/2} Z_i u_t^0\|^2
           =E\iint |y-z|^2|c_{u_t^0}(y,z)|^2\,M(dy)M(dz)
                     \asymp g_X(t)^2 .
       \quad}                                                       \tag{2}
$$
固定高度点用[有界壳代表][point]。等号由[位置运动 (1)][motion]或[05 旋度 (1)][curl]，上盖在单位尺度由同一尾部积分。下盖先取 $t=1,x=0$。因 $q\ge r/2$，
$$
       \mathcal L_{r,0}(u)\ge
             \frac2r\sum_{i=1}^2
             \left\|(1-\Pi)\frac{y_i}{1+|y|^2/r^2}D u\right\|^2 .
                                                                    \tag{3}
$$
括号内在 $r\to\infty$ 时趋于 $Z_i u$，且按距一二点单位对实际切线一致。事实上 $E[|D_yu|^2M(dy)]$ 在远处有 $C |y|^{-6}$ 的密度上盖，见[位置运动稿](../../20261211-ising-kac-fold/mirror/motion.md#位置乘子在型域内)。故带一次坐标后的二次尾一致趋零。由[四维尾 (5)](tail.md)，在单位尺度两份 $\|Z_i u\|^2$ 的和有统一正下盖。取一枚足够大的固定 $r$，(3) 和 (1) 给 (2) 下盖。最后用长度 $t$ 换元，$Z$ 的范数平方乘 $t g_X(t)^2$，$K$ 的能量再除以 $t$，由[标记尺度换元][scale]即得全部高度。

## 低能一侧

取 $0<\delta<1$，有
$$
 \boxed{\begin{aligned}
      \sum_i\|\mathbf1_{[0,\delta/t]}(K)Z_i u_t^0\|^2
             &\le C t\,g_X(t)^2\delta^{(1+2\alpha)/2},\\
      \sum_i\|K^{-1/2}Z_i u_t^0\|^2
             &\asymp t^2g_X(t)^2 .
 \end{aligned}}                                                     \tag{4}
$$
这是对正高度**点**的估计，另见 t13v [面窗极限的负阶版本](../../20261211-ising-kac-fold/mirror/green.md)。仍只证 $t=1$。$\Pi$ 与 $K$ 的谱投影可交换。在 $|y|>L$ 上，$y_i b$ 的二次范数平方至多 $C/L^2$。在 $|y|\le L$ 上有 $|y_i b|\le L b$，因为磁点的相对梯度非负。用无权标记热传递的保正性及[交织][transfer]，内片低能投影的平方至多
$$
          e L^2\langle b,e^{-K/\delta} b\rangle
             = e L^2\langle u,H P_{1/\delta}u\rangle
             =- e L^2 K_X'(2+1/\delta)
             \le C L^2\delta^{1+2\alpha}.
$$
取 $L=\delta^{-(1+2\alpha)/4}$ 即得首行。指数严格超过一，按低频二幂积分给第二行上盖，高于一的频带只需原范数。反向由 (2) 上盖及[四维尾 (5)](tail.md)下盖用谱 Cauchy 即得。

因此位置余量的两个方向合计在 $[c/t,C/t]$ 的某个统一频带内有 $c' t g_X(t)^2$ 的谱质量下盖，低端用 (4)，高端用 (2)。这些正量在有尺度律的切线上仍会出现。当前没有得到把 (1) 的右边压至足以推出[单磁点饱和](pole.md)的估计。

[motion]: ../../20261211-ising-kac-fold/mirror/motion.md
[curl]: ../../20261211-ising-c4-05/regression/curl.md
[kernel]: ../../20261211-ising-c4-05/energy/kernel.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/shell/tail.md
[point]: ../../20261211-conformal-locality/local/point.md
[scale]: ../../20261211-ising-kac-fold/mirror/band.md
[transfer]: ../../20261211-ising-c4-07-radial-comparison/shell/transfer.md
