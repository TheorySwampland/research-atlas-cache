# 弱耦合理论的谱极限

**适用范围。** 在[固定底空间](fixed-ball.md)上完成通常两导数极大杨–米尔斯理论的第二步极限。假设第一步给出纯主极点及其正规域。以下使用 Lorentz 时间，能量均相对于真空。$\lambda$ 趋零，$A^2=w+d,\ b=A^2-w^2,\ d=\lambda(1-w)^2,\ U=-3\lambda(1-w)$。记 $h=g_B$、$J$ 为单位三球上的 Hopf 向量。省去共同系数。窗口终点选在极限谱以外。

## 几何界

由 (2) 的水平分解，
$$
|J|_h^2=b/A^2\le1,\qquad
\mathcal A_{\rm hor}=\frac{d-wU}{A^2}\eta,\qquad
\mathcal B=-d\,\eta/A^2.
$$
用 $dw=2\sqrt b\,e^w,\ \eta=A e^\eta/\sqrt b$ 和 $d\eta=\pm2 e^1\wedge e^2/(1-w)$ 的适配正交标架，有
$$
|A\mathcal B|_h\le\sqrt\lambda,\quad
|A\,d\mathcal B|_{w\eta}=\frac{2|d-wd'|}{A^2}\le2,\quad
|A\,d\mathcal B|_{12}=\frac{2d}{A(1-w)}\le2\sqrt\lambda,\quad
|\mathcal A_{\rm hor}|_h\le\sqrt{1-w}.
\tag{1}
$$
最后一式用 $d-wU\le (1-w)A^2$ 及 $b\ge(1-w)A^2$。这些界对 $d$ 乘以 $1-\exp(-(k-1)w/\lambda)$ 也成立，因为这个因子 $\psi$ 满足 $0\le w\psi'\le\psi$。特别是大 KK 势本身并不代表轻场受同样大的力。极限 $d=\lambda(1-w)^2$ 时 $J^\flat=(b/A^2)\eta$，$\nabla J$ 一致有界，可直接用 $b/A^2=1-w^2/A^2$ 微分验证。

## 三重态与双标量

中性三重态的两支在[固定底空间](fixed-ball.md)中已比较。去掉自旋 $j$ 的连续规范轨道相当于取 unitary gauge；这仅用于二次谱。正规涨落的规范参数在边界趋零，主中心化子无连续部分，故没有相应物理零模。其余两带荷标量用 $Z/A$ 为变量，时间质量范数权重为 $(1-w)dw\,d\Omega_3$。径向梯度系数为 $4b$，切向梯度用 $\mathcal A_{\rm hor}$，零阶势为
$$
4-12\lambda+\frac{(1+U)^2}{A^2}
+\frac{4j(j+1) A^2}{w^2}.
$$
这是圆柱曲率、共转角动量和与 $Y_*=2t/w$ 的交换子平方之和。对 $x=A^2/w\ge1$，$M=4j(j+1)\ge8$，有 $Mx+(1+U)^2/x\ge M+1-O(\lambda)$。切向势差用 $|\mathcal A_{\rm hor}|^2\le\mathrm{const}\cdot\lambda/w$ 和 Cauchy 不等式吸收。这个界在 $w<1/2$ 由 $|\mathcal A_{\rm hor}|\lesssim\lambda/(w+\lambda)$ 得到，在 $w\ge1/2$ 由 (2) 直接给出。故整个二次型至少为 $\lambda=0$ 时的 $1-O(\sqrt\lambda)$ 倍。上界用截断光滑试函数逼近。AdS 正常支是 Friedrichs 域，因而极小极大原理给有重数的谱收敛。

## 吃掉 Goldstone 的矢量

令 $m^2=4j(j+1)A^2/w^2$，积分测度 $d\nu=(1-w)dw\,d\Omega_3/A^2$。对空间一形式 $v$ 定义
$$
B_\lambda(v)=\int (|dv|_h^2+m^2|v|_h^2)d\nu,\qquad
M_\lambda(v)=\inf_{\phi}\int (|v-d\phi|_h^2+m^2|\phi|^2)d\nu.
\tag{2}
$$
微分形式范数含标准阶乘。无 KK 项时，消去时间分量的 Gauss 方程正给广义本征值 $B=\omega^2 M$。$M$ 是 $(v,0)$ 到闭子空间 $(d\phi,m\phi)$ 的距离平方。这里 $M$ 只是矢量的动能型，与锥的矩坐标无关。

紧性要用 $M$，不能只对 $dv$ 的有界性断言 $v$ 强收敛。若 $B_\lambda(v)\le C$，则
$$
\int_{w<\sigma}|v|_h^2d\nu\le \sigma C/(4j(j+1)).
$$
这也控制截下的边界段的 $M$ 范数。固定内部紧集上 $v,dv$ 的 $L^2$ 范数有界。取光滑截断并在稍大光滑紧流形内延零作 Hodge 分解。余闭分量有 $H^1$ 界而紧于 $L^2$，恰当分量 $d\psi$ 的势有 $H^1$ 界而紧于 $L^2$。对后者取 $\phi=\psi$ 即可在 $M$ 中控制；局部再截断时 $d(\chi\psi)-\chi d\psi=\psi\,d\chi$ 同样紧。有限覆盖、对角子列和边界质量界给出所需的紧性。

更准确地，对内区固定光滑试函数，$M_\lambda\to M_0$。上极限用极限极小势的截断近似，下极限用极小势的局部弱紧性及耗散的非负性。极限势的有限范数允许在 $w=0$ 截断，因为 $|d\chi|_h^2\lesssim b/w^2\lesssim m^2$ 在倍比截断环上成立，尾积分趋零。同一估计使 $B_0$ 域可由内区试函数逼近。对 $B_\lambda$ 有界的任意序列，上述局部分解在 $M_\lambda$ 内以一致小误差归约到有限个光滑近似向量。由此有弱极限的动能范数收敛和 $B_0$ 下半连续性。应用到任意固定有限组正交本征向量得下界，反向用极小极大试空间给上界。

还需计入 [Córdova–Jafferis (3.19)](https://arxiv.org/html/1305.2886#S3.SS3) 的 KK 耦合。它为常数乘 $\int\mathcal B\wedge F\wedge F$，每项恰含一个电场。写作 $2\operatorname{Re}(D(v), i\omega v-dv_0)_\nu$，则由 (1) 有 $\|D(v)\|_\nu\le C\sqrt\lambda\,B_\lambda(v)^{1/2}$。把 $D$ 补零到 (2) 的二分量空间，消去 $v_0$ 等于先配方再正交投影。频率型成为
$$
B'_\lambda+\omega T_\lambda-\omega^2 M_\lambda,\qquad
B_\lambda\le B'_\lambda\le(1+O(\lambda)) B_\lambda,\qquad
|T_\lambda(v)|\lesssim\sqrt{\lambda B_\lambda(v) M_\lambda(v)} .
$$
$T_\lambda$ 的整体符号不影响估计。除以 $\omega>0$ 后是严格递减的自伴型族。用 $2\omega\sqrt{BM}\le B+\omega^2 M$ 夹住其负惯性指数，即得相同正频谱极限。这一步也说明 KK 耦合没有产生有限窗内逃逸的纵向支。

## 费米子

取空间 Dirac 的自然时间内积。对 $F=0$ 的六维 Weyl 旋量沿纤维作正交分解，水平微分带 $r\mathcal A_{\rm hor}$，竖直项为 $r(1+U)/A$。纤维半径的一阶梯度由纤维体积平方根的幺正变换消去，余下的自旋联络修正是 $A\,d\mathcal B$ 的 Clifford 收缩。这也可从 [Córdova–Jafferis (3.4)–(3.13)、(3.19)](https://arxiv.org/html/1305.2886#S3) 的一阶作用量读出。规范联络平坦，Higgs 项为 $2A\,\sigma\cdot L_j/w$，与竖直质量使用同一个五维质量矩阵。按 $r$ 和对角自旋分块，每块的单粒子算子可写为
$$
\mathscr H_\lambda=\mathscr D_h+\gamma m_\lambda+V_\lambda,\qquad
m_\lambda=\pm\left(2\ell\frac A w+\frac{1+U}{2A}\right),\qquad
\ell=j,\,-j-1.
$$
$\mathscr D_h$ 为无质量空间算子，$\gamma$ 为平行自伴对合且与它反对易，$V_\lambda$ 为 (1) 控制的一致有界零阶修正。物理两手征块的整体符号相反。每块质量恒号且 $|m_\lambda|\ge(2|\ell|-1/2)A/w\ge3/(2\sqrt w)$。对归一化本征态，取反对易子 $\{\mathscr H_\lambda,\gamma\}$ 的期望得
$$
\int |m_\lambda|\,|\Psi|^2\le |\omega|+\|V_\lambda\|.
$$
可先在内区作截断。固定 $\lambda>0$ 处的法向质量约为 $\ell/y$，$|\ell|\ge1$，正规支使边界配对为零；$\lambda=0$ 处也只有正规可积支。此处对 $\gamma$ 的分部积分只要求边界配对消失。故有界频率时 $w<\sigma$ 的范数平方为 $O(\sqrt\sigma)$。内部光滑收敛和局部椭圆估计给强紧性，所有有界本征值极限都是真正的 AdS 本征值。反向在极限算子的紧支撑光滑核心上逼近每个正规本征空间；正规支的幂大于 $1/2$，截断的图范数误差趋零。由自伴谱投影得到反向重数下界。这里用的是一阶方程的质量符号，不对随 $\lambda$ 变化的质量导数作无根据的一致估计。

## 从单粒子到有限窗口

角荷和 $SU(2)_R\times U(1)_r$ 在上述收敛中可保留。特别地，在 $F=0$ 时 $\Pi=h_1-h_2-r$。由 $|J|_h\le1$，对标量有 $|h_1-h_2|\le\omega+O(1)$；对中性矢量，在 (2) 为 $\mathcal L_Jv$ 取 $\phi=\iota_J v$，由 Cartan 公式得 $M_\lambda(\mathcal L_Jv)\le B_\lambda(v)$，加入 KK 项后只改变 $1+O(\sqrt\lambda)$ 的因子。对费米子以空间 Clifford 乘 $J$ 与 $\mathscr H_\lambda$ 取反对易子，质量项消失，剩下两倍沿 $J$ 的导数和由 (1)、$\nabla J$ 控制的有界项。故同有 $|h_1-h_2|\le|\omega|+O(1)$。隐常数允许依赖固定的 $\mathfrak g$。因而每个有限 $K=E+\Pi/3$ 窗只需有限的普通单粒子能量窗。若用 $E-R$，有限种自旋使此步更直接。

[AdS 全谱](ads.md)上所有物理单粒子的 $E-R$ 与 $K$ 均严格正，后代增加的 $K$ 至少为平移次数的 $2/3$。上面的无逃逸结果给足够小固定 $\lambda$ 的一致正隙。于是弱理论中的任一固定窗口只含有界个粒子、有限个模式，Fock 空间逐荷收敛。取避开谱的截点，按超对称正能配对读出 Euler 数。特别是 $A_{\rm charge}+F=0$ 线上，极限只剩 $H=d_i+n,\ C=d_i,\ F=0$ 的玻色单粒子列，$n\ge0$，连同其对称代数。

该论证是**已经匹配成五维弱理论后**的第二步。它不从五维自伴问题推出真六维弱极限没有其他 Hilbert 空间直和项。
