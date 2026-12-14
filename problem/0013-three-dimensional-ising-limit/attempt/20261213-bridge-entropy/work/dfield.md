# 每条实际切线都有规范固定的位移场

## 1　沿磁列收敛

采用[正壁秩一](drank.md)、[格上形状导数](dshape.md)、[正磁面饱和 (1)](magneticwall.md)、[平面磁积分的恢复][trace]及其候选输入。以 $g_R$ 作磁单位，$X$ 为任一实现列的体磁切线，$X^+$ 为相应的正硬壁上半空间场。下文是分离插入意义的候选结论。对 $x\in\mathbb R^2$ 和 $z\in\mathbb H$ 取
$$
    D_R(x)=\kappa R^3(\rho_{\lfloor Rx\rfloor}-E\rho_0),\qquad
    \phi_R(z)=\sigma_{\lfloor Rz\rfloor}/g_R .
$$
$\kappa$ 为[整面平移](dshape.md)的常数。任意有限份两两分离的 $D_R$ 和体磁点的联合矩都有极限，局部一致，连续且仅由 $X$ 决定。在同一点不作乘法，也不主张把 $D_R$ 在面上直接积分就有随机分布极限。位移插入记作 $D_X$，无须另取边界子列。特别
$$
 \begin{split}
       K_X(x)&=\langle D_X(0)D_X(x)\rangle\asymp |x|^{-6},\\
       H_X(x,z)&=\langle D_X(x)\phi(z)\rangle_+
                   \asymp \frac{z_3^3 g_X(z_3)}
                                  {(|z_\parallel-x|+z_3)^6},\\
       \int_{\mathbb R^2}H_X(x,z)\,d^2x&=-m_X'(z_3),
                         \qquad m_X(z_3)=\langle\phi(z)\rangle_+ .
                                                                    \tag{1}
 \end{split}
$$
这里 $g_X(s)=\lim g_{\lfloor sR\rfloor}/g_R$。全部三枚分离位移的矩非正，两位移一体磁或一位移两体磁的连通三点也非正。用原正壁 GHS 后取极限即可。每一支撑在壁外的磁窗多项式 $F$ 都满足
$$
           \int_{\mathbb R^2}\langle D_X(x) F\rangle_+\,d^2x
                  =-\partial_a E_+ F(\phi(\cdot+a e_3))|_{a=0}.
                                                                    \tag{2}
$$
右端是同时平移所有测试，非导数场在壁上的迹。

## 2　只需体磁资料

说明普通正壁读数的沿列收敛。先在面上加 $b/(R^2g_R)$ 的正场，固定 $b$ 和有限面片，真空面磁窗由薄层平均及二点上盖 $2\beta<2$ 恢复，边条同样可去。指数矩由 Wick，故倾斜后的有限体窗极限由 $X$ 决定。把片半宽 $L R$ 送大，固定内区的边际误差由任意实场远端赔率压至 $O(L^{-\alpha})$，对任意有界测试成立。然后送 $b\to\infty$，由[正磁面饱和](magneticwall.md)及单调耦合，正壁与该场下每个离壁光滑窗的一次距离一致趋零。任意固定高矩用清洁缓冲赔率。故 $X^+$ 由 $X$ 唯一恢复。普通分离磁点矩由各自清洁盒上的[差分][diff]、固定阶光滑逼近恢复，含任意固定阶内部位置导数。特别 $m_X$ 可微，$-m_X'(s)\asymp g_X(s)/s$，由[混高稿 (2)](dlpair.md)。

先对[形状导数](dshape.md)取 $h=1$，$F$ 为离壁紧支磁窗多项式或分离磁点。整面右侧的尾部，水平距 $\ge L R$，可在先清洁预测后用 (2) 的单块上盖逐站求和，两侧费用均至多 $C/(L R)$。故
$$
 R\,[E_{\rm 上移一层} F-E F]
           -\frac1{R^2}\sum_{w\in\mathbb Z^2}
                         \Gamma(\kappa R^3\rho_w,F)\to0.            \tag{3}
$$
左首项由测试平移收敛，裸点用差分。这个步骤没有先假定位移场存在。

## 3　用低处体磁点恢复一枚位移

固定 $0<a<1/16$，$s=\lfloor aR\rfloor$。令 $\lambda_s$ 如[秩一 (2)](drank.md)，取
$$
     q_R(a)=\lambda_s/(\kappa R^3g_R)\asymp a^3g_X(a)
$$
（右侧比较沿实现列对固定 $a$ 的最终界）。令 $F_0=\phi_R(e_3)$，定义只用体读数的校准
$$
       \widehat q_R(a)=
        \frac{R^{-2}\sum_w\Gamma(\sigma_{(w,s)}/g_R,F_0)}
                   {R[m(R-1)-m(R)]/g_R}.
$$
固定 $a$，上式沿列有正极限 $q_X(a)$。分母由第 2 节，分子用混高上盖可积及分离收敛。并且
$$
          \limsup_R\left|\widehat q_R(a)/q_R(a)-1\right|
                                      \le C a^\gamma .            \tag{4}
$$
对每个 $w$，先把 $F_0$ 变成有界预测，以 $R+|w|$ 的小常数倍为远距应用秩一。故分子相差于 $q_R(a)$ 乘 (3) 的和项至多
$$
       C R^{-2}\sum_w (g_s/g_R)
                      [s/(R+|w|)]^{3+\gamma}
                    \le C q_R(a) a^\gamma .
$$
分母有正下盖。此法不要求 $s^{-3}\lambda_s/g_s$ 先有全极限。

给定不交插入组，$D_R(x)$ 可在全部分离矩中换为
$$
       \frac{\sigma_{(\lfloor Rx\rfloor,s)}-m(s)}
                                {g_R\widehat q_R(a)} .              \tag{5}
$$
误差上极限至多 $C a^\gamma$。确实各端均先投到互离、半径为共同小倍 $R$ 的半盒壁或体盒壁，$D_R$ 的预测模一致有界。由秩一及 (4)，换后预测模也一致有界，差至多 $C a^\gamma+o_R(1)$，最近邻分隔即可相乘。先固定充分小的 $a$ 送 $R\to\infty$，再令 $a\downarrow0$。故全部目标矩收敛到相应纯体读数的极限之极限。对有界连续磁窗函数和窗多项式，若离位移点有正距且处在上半空间紧集内，依然可先用清洁预测及固定缓冲矩，沿列相同。由此亦得分离位置的连续性，$X$ 变化时可用同一对角列。混高界给出 (1)，(3) 及一致尾界给出 (2)。结合[形状导数 (1)](dshape.md)，一阶凸起响应正是 $\langle D_X({\bf1}_I) F\rangle_+$。

## 4　相对尺度律与一个限制

若 $X[r]$ 表长度放大 $r$ 后重新归一的切线，则由原格定义和分离连续性，
$$
        K_{X[r]}(x)=r^6K_X(rx),\qquad
        H_{X[r]}(x,z)=r^3 H_X(rx,rz)/g_X(r).
$$
$X$ 有绕法线的旋转对称时，构造 (5) 自动给相应对称。在旋转、尺度固定端 $Q$，$K_Q(x)=C_D(Q)|x|^{-6}$，$0<c\le C_D(Q)\le C$。更一般地，任何局部壁变量只要 $L$ 为零，远传就至少多衰减 $\gamma$ 个幂。这是原格上的位移唯一性，**不蕴含体场尺度极限的唯一性**。例如 (1) 容许 $r^6 K_X(r e_1)$ 随实际伸缩轨道变化。相应法向应力的识别另见[正壁应力](dlstress.md)。

[trace]: lineentropyfield.md
[diff]: ../../20261213-single-source-dynamics/work/difference.md
