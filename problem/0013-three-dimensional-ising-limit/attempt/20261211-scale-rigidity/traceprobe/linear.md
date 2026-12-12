# 一枚面窗与高频的非线性

沿用[单腿速度](velocity.md)与[反对称导数 (1)](bracket.md)。以下单独采用 04 的[三窗融合](../../20261211-scale-information/fisher/carrier.md)（034c4ade）及其上游候选输入，改用面磁场。重点是只检验 $V$ 在一枚窗上的线性可预测性，或在趋向高频时检验非线性余量。这里的线性预测用一切面平移，不要求局域。

## 结论

记 $\mathcal M$ 为 $\{\xi(f):f\in\mathcal S(\mathbb R^2)\}$ 的二次闭线性张成，$\Pi$ 为正交投影。$V$ 按[窗界 (2)](velocity.md)延拓到实 Schwartz 窗，由单位片绝对求和即可。固定非零紧支实光滑窗 $f_0$，或取 Fourier 变换处处非零的一枚实高斯窗。则
$$
       \boxed{\quad X\ \text{有尺度律}
               \quad\Longleftrightarrow\quad V(f_0)\in\mathcal M .\quad} \tag{1}
$$
有一枚固定实 Schwartz 窗 $h$，其 Fourier 支撑紧且避开零。令 $h_{r,x}(y)=r^{-2}h((y-x)/r)$，则还有
$$
       \boxed{\quad X\ \text{无尺度律}
            \ \Longrightarrow\
          \liminf_{r\downarrow0}\|(I-\Pi)V(h_{r,0})\|_2>0 .\quad}   \tag{2}
$$
下盖可依赖 $X$。它是绝对下盖，这里还没有取得除以 $g(r)$ 后的正下盖。

## 线性部分

用面 Fourier 变量 $p$。二点谱在 $p\ne0$ 处有严格正光滑密度 $k(p)$，对 $m\ge0$ 有
$$
       |\partial^m k(p)|\le C_m |p|^{-m} k(p).
$$
可用[体磁谱比较](../../20261211-scale-information/pressure.md)和 [04 动量稿 (6)](../../20261211-scale-information/intertwine/momentum.md) 后沿法向频率积分。具体地，体谱在频率 $r$ 与 $r^{-3}g(1/r)^2$ 可比，无原点原子，故面谱由三维密度的法向积分给出。用薄层概率窗趋向真面时，乘子模至多一，由 $\beta<3/4$ 及滑动幂在无穷远可对法向频率积分。对固定非零的面频率，上式逐阶同理，因三维频率长度不小于 $|p|$。在 $p=0$ 附近有局部可积的上盖 $C|p|^{-2+2\alpha}$。

[速度 (1)](velocity.md) 的混合二点给出
$$
       \Pi V(f)=\xi(B f),\qquad
          \widehat{B f}(p)=b(p)\widehat f(p),\qquad
          b(p)=1+\frac{p\cdot\nabla k(p)}{2 k(p)}.                 \tag{3}
$$
确实面内 $-(x\cdot\nabla)K/2$ 的 Fourier 变换是 $k+(p\cdot\nabla k)/2$。位置核及频率密度在原点的可积上盖均允许分部积分，或者直接对缩放的二点作分布导数。$b$ 有界，且各阶 $|p|^m|\partial^m b|$ 有界。$\xi(Bf)$ 按方差完备化解释。

设 (1) 右侧成立。$V(f)$ 与 $\xi(B f)$ 在 $f=f_0$ 上相同，在所有平移亦同。因 $f\mapsto V(f)$ 对 Schwartz 拓扑连续，凡 $\widehat f$ 支在 $\{\widehat f_0\ne0\}$ 的紧子集中，写成平移卷积即可得同一等式。对紧支的 $f_0$，其 Fourier 变换的零集可有曲线，下一节排除集中其上的谱。

即使只用紧支窗，也可直接在本页使用**旋转不变且无实频率零点的紧支窗**。为证明任意非零 $f_0$ 的说法，下一节通过远距混合处理奇异谱。

## 消去真面上的奇异频率

平移群在 $L^2_0(\pi)$ 上的全部谱测度对二维 Lebesgue 测度绝对连续。为证，只须对稠密的中心化有界局部面柱函数 $Y$ 证明；确实，对每一 Lebesgue 零集，谱投影消去这些函数便消去全空间。

两份 $Y$ 支撑相距 $d$ 很大，在中心分别取半径 $d/8$ 的体壳，并给出两球外的全部资料。由 [t13s 开壳分隔](../../20261211-tangent-uniqueness/box/markov.md)，两内端条件独立。每个条件均值的上确界为 $O_Y(g(d))$，由[相对混合](../../20261211-conformal-locality/field/base.md) 及中心化。面窗可由薄层逼近。故
$$
         |E[Y\tau_z Y]|\le C_Y (1+|z|)^{-2\alpha}.                 \tag{4}
$$
这是二维可平方积分上盖，因为 $2\alpha>1$。谱测度的 Fourier 变换即该相关函数，由 Plancherel 它有二次可积密度。稠密性给出的推广只主张绝对连续。

应用于 $R(f)=(I-\Pi)V(f)$。这是平移协变的中心化二次变量。如果 $R(f_0)=0$，对任一 Fourier 紧支的 $f$ 及频率截断 $\chi$ 支在 $\{\widehat f_0\ne0\}$ 内，由上一节的平移卷积得
$$
                    \chi(P)R(f)=0 .                               \tag{5}
$$
这里 $\chi(P)$ 是对应于平面平移群的卷积算子，亦可取实对称截断。对紧支非零 $f_0$，$\widehat f_0$ 是非零实解析函数（复值），零集有零面积。故 (4) 后的谱结论使 $R(f)=0$。再用光滑高频截断在 Schwartz 拓扑中逼近，得全部 $R(f)=0$。实高斯窗也适用。此处并没有从大分离时未知的 $V$ 自相关衰减推出其谱绝对连续。

## 支在环带内的三窗

04 的[三窗稿 (4)](../../20261211-scale-information/fisher/carrier.md) 在面上同样给出 $h$ 使
$$
 \widehat h\in C_c^\infty(\mathbb R^2\setminus\{0\}),\qquad
          a_Z=\mathcal L_Z(\xi_Z(h)^3)\ge a_*>0
                                                                    \tag{6}
$$
对所有轴距一归一的实际切线 $Z$ 成立，$\mathcal L_Z$ 为远磁荷。核对维数变化如下。

先取单位质量的非负光滑面窗 $\phi$，紧支。由 [10 复合稿](../../20261211-ising-c4-10-replica-coupling/plane/compose.md) 所用的平面远磁荷和[三次缺口](../../20261211-ising-c4-10-replica-coupling/plane/noise.md#同时压低两个梯度系数)，
$$
        \mathcal L_Z(\xi_Z(\phi)^3)-3 E\xi_Z(\phi)^2\le-c_0<0 .
$$
这是对三个互隔正面积小片用三近一远的严格差，其余用符号。三份 $\phi$ 分别移到 $0,L e_1,2L e_1$，以 $1,1,-2$ 相加为 $h_0$。依 04 同稿，间距 $L\to\infty$ 时不同中心的余项由局部混合趋零。因此 $\int h_0=0$ 且 $\mathcal L_Z(\xi_Z(h_0)^3)$ 一致有正下盖。把 $h_0$ 在小频率 $\epsilon$ 附近以光滑乘子截去。被删除部分为 $\epsilon^3 u_\epsilon(\epsilon x)$，$u_\epsilon$ 是 Schwartz 有界族。在长度 $R=1/\epsilon$ 下，磁读数的固定阶范数是 $O(\epsilon g_Z(R))$，最大支撑的远磁荷代价为 $O(1/g_Z(R))$；非紧支时按二幂切片另付固定次数的多项式，仍有可和尾。其余窗在原单位有一致矩，故总误差 $O(\epsilon)$。再在高频以光滑截断作 Schwartz 逼近，给 (6)。

对于三枚实窗 $\mathbf h=(h_1,h_2,h_3)$ 在 Schwartz 有界族变化，置
$$
 U_r(f;\mathbf h)=g(r)^{-2}\int f(x)
                     \prod_{i=1}^3 \xi(h_{i,r,x})\,d^2 x,\quad
 Z=X(r\,\cdot)/g(r),\quad
 a_Z(\mathbf h)=\mathcal L_Z\Big(\prod_i\xi_Z(h_i)\Big).
$$
对固定光滑紧支 $f$ 有
$$
            \|U_r(f;\mathbf h)-a_Z(\mathbf h)\xi(f)\|_2=o(1) .       \tag{7}
$$
同 04 的[三窗稿 (5)](../../20261211-scale-information/fisher/carrier.md) 先取固定支撑大小 $H$ 的窗，误差常数允许随 $H$ 增大固定次幂。每个中心的读数减去同荷乘 $r$ 级磁平均后，局部二次范数 $O_H(g(r))$，在两中心距 $d\gg_H r$ 时协方差 $O_H(g(d)^2(r/d)^{2\eta})$，采用 [t13s 局部奇投影](../../20261211-tangent-uniqueness/transport/local.md)。前一项在距离 $O_H(r)$ 的积分为 $O_H(r^2 g(r)^2)$。后一项取 $\eta$ 足够小使 $2\beta+2\eta<2$ 即可在面上积分。把磁平均换回 $\xi(f)$ 用 $f$ 的一阶连续模。Schwartz 情形同 (6) 按支撑二幂和。这里无需用面上二点的平方可积性。

## 证明高频下盖

若沿某列 $r\downarrow0$ 有 $\|(I-\Pi)V(h_{r,0})\|_2=o(1)$，用 (6) 的同一窗，在 [反对称导数 (1)](bracket.md) 的零均值恒等式中取 $U_r(f;h,h,h)\Psi$，$\Psi\in\mathscr E$ 固定。对每个 $r$，多项式乘三角多项式可由磁窗参数求导或直接按指数矩使用零均值公式。含 $V$ 的项按二次 Cauchy 即可，无须声称该乘积本身在闭算子域内。因 (7)，导数作用在 $\Psi$ 上的项为
$$
        a_Z E[\xi(f)\mathscr A\Psi]+o(1).
$$
在三条微观腿上把 $V$ 换成 $\xi B$，余项乘两份磁场、$g(r)^{-2}$ 和有界 $\Psi$ 后总和为 $o(1)$，由平移协变、Cauchy 和 Wick 四次矩。设 $\widehat h_r^B(p)=b(p/r)\widehat h(p)$。在 (3) 的导数界及 (6) 的频率支撑下，这是 Schwartz 有界族。按中心分部积分，
$$
       \mathscr L (h_{r,x})=(\mathscr L h)_{r,x}
                                     +x\cdot\nabla_x h_{r,x} .
$$
于是其余项的和为
$$
      E\!\left[\Psi\left(
       U_r(\mathscr L f;h,h,h)+3 U_r(f;\mathscr L h+h_r^B,h,h)
                       \right)\right]+o(1).
$$
用 (7) 及 $a_Z\ge a_*$，取子列使
$$
       \frac{3 a_Z(\mathscr L h+h_r^B,h,h)}{a_Z}\longrightarrow\Delta .
$$
各磁荷一致有界，故总能如此。上述零均值等式趋于
$$
         E[\xi(f)\mathscr A\Psi]+E[\Psi(\xi(\mathscr L f)+\Delta\xi(f))]=0.
$$
和 [闭包公式](bracket.md) 相减即得 $V(f)=\Delta\xi(f)$，因为 $\mathscr E$ 稠密。所用子列不依赖 $f,\Psi$。这证明 (2)，并对已知 $V=\xi B$ 的情况给出 (1)。
