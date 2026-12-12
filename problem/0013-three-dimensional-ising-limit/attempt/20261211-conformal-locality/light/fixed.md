# 尺度固定点的等虚度系数

采用[红外测试 (1)](residue.md)、[分离迹判据](../stress/trace.md)、[调和迹 (1)](../shellflux/bridge.md)、[单条线段 (1)](single.md)和 02 [参考磁长度 (2)–(6)](../../20261211-ising-c4-02-entropy/scalar.md)的候选前提。只在实际切线 $X$ 的整场已有尺度律时计算，$K_X(r)=r^{-2d}$，$\delta=d-1/2\in[\delta_-,\delta_+]\Subset(0,1/4)$。记 $c_j(X)$ 为 $\mu(\cos qx) J[(1+m^2/q^2)^{-j}]$ 的低质量磁首项系数，$j\ge1$。

## 结论

有一份均值零、方差一的偶概率 $p_X$。取独立的 $Y\sim p_X$ 及 $B\sim\mathrm{Beta}(\delta,1/2-\delta)$。则
$$
   \boxed{\qquad
            c_j(X)=E[(1+BY^2)^{-j}],\qquad
                     0<c_{j+1}(X)<c_j(X)<1 .
   \qquad}                                                         \tag{1}
$$
在全部固定点上一致有 $c_j\downarrow0$ 及 $\inf_X(1-c_1(X))>0$，后一式限非空固定点集。再采用 02 [单磁两频极限 (4)](../../20261211-ising-c4-02-entropy/ray/shape.md)及 07 [静止角能量 (2)](../../20261211-ising-c4-07-radial-comparison/metric/shape.md)的候选前提，有
$$
     \boxed{\qquad
       p_X(dy)=\frac{2\,dy}{\pi(1+y^2)^2},\qquad
             1-c_1(X)=\frac{2\delta}{3+2\delta}.
      \qquad}                                                      \tag{2}
$$
特别，若 $X_0$ 的短距聚点全都是固定点，不要求聚点唯一，则在足够大的所有 $q$，$1-c_1(X_0^{[q]})$ 一致有正下界。若仅有一枚这样的聚点，则可在一条无穷列使用此下界。

## 双向长度交织

分离迹判据给 $\Theta$ 真空列为零，调和迹 (1) 遂给全部开线段的缺陷为零。单条线段稿的等价式使每个 $f_a(m)=e^{-a m^2}$，$a>0$，满足
$$
        \|\Lambda Jf_a\|^2=\int |f_a'|^2\,d\rho_X .
$$
取 $C_\delta=1/(2\pi\Gamma(2\delta))$，则 $d\rho_X=C_\delta m^{2\delta-1}dm$。记 $U f=\sqrt{C_\delta}\,m^{\delta-1/2}f$，$\mathcal B$ 为 02 的参考磁变换，$L=JU^{-1}\mathcal B^*$ 从参考长度 $L^2(dr)$ 等距进入内部空间。在该坐标
$$
     v_a(r)=\mathcal B U f_a(r)=
              \sqrt{C_\delta}\,(2a)^{-\delta} r^{\delta-1/2}
                                  e^{-r^2/(4a)} .
$$
由参考磁支撑 (5)，$\|\mathbf1_{\Lambda>s} L v\|\le\|\mathbf1_{r>s}v\|$。取 $v=v_a$ 将平方按 $2s\,ds$ 积分，两边相等，由上述导数式和参考变换。故每个阈值都取等，先在几乎处处取等再用右连续性。投影的差型非负，在全体 $v_a$ 上取零，且这族向量张成稠密子空间，故 $L^*\mathbf1_{\Lambda>s}L=\mathbf1_{r>s}$。由等距得 $\mathbf1_{\Lambda>s}L=L\mathbf1_{r>s}$。

因 $L$ 同时交织伸缩，对有界连续 $g$，$L^*\mu(g(x/\Lambda))L$ 与全部长度乘法和正伸缩对易，故是常数乘恒等。确实前者给出乘法，后者在 $\log r$ 上给全部平移不变。用任一固定单位向量读取这些常数即为 $p_X(g)$。方差及均值来自真实内部二阶矩与质心，偶性来自横反射。由 06 [位置零集 (1)–(2)](../../20261211-c4-06-exterior-response/scalar/atom.md)及 $\ker\Lambda=0$，$p_X(\{0\})=0$。在此步骤只压缩一份读数，未认定单磁空间约化所有剖面。

## 红外第一槽

任取 $q>0$。以第一槽 $J f_T$，$T\to\infty$，用[红外测试的 Gaussian 版](residue.md#单个长度窗)。第二槽用
$$
      V_{q,j}=\frac1{\Gamma(j)}\int_0^\infty
                        s^{j-1} e^{-s} J f_{s/q^2}\,ds .
$$
按参考长度配对，$A_q=\mu(\cos qx)$ 贡献 $p_X(\cos(qrY))$，这里简记为对变量 $Y$ 的积分。在分子分母都去掉第一槽的 $T^{-\delta}$ 后，第一槽上的 $e^{-r^2/(4T)}$ 可换成一。确实与第二槽相乘的剩余测度为常数乘
$$
      \frac{s^{j-1}e^{-s}}{\Gamma(j)}\,ds\,
        (s/q^2)^{-\delta} r^{2\delta-1}e^{-q^2r^2/(4s)}dr .
$$
取 $v=q^2r^2/(4s)$ 可知总质量有限。去掉余弦后的归一配对极限为一，因为红外磁测度集中于 $m=0$，第二槽的磁函数在那里等于一。因此只须将这份测度归一。所得 $s,v$ 是独立的单位率 Gamma 变量，形状分别为 $j,\delta$。于是
$$
                     c_j=E[\cos(2Y\sqrt{s v})].
$$
把 $v$ 写成 $B G$，其中 $G\sim\mathrm{Gamma}(1/2,1)$ 独立于 $B,s,Y$。由两枚独立 Gamma 变量换成和与比例，$BG$ 正有上述分布。给定 $s,Y,B$，$2\sqrt G$ 随机加对称号是方差二的 Gaussian，故余弦均值为 $e^{-s B Y^2}$。再对 $s$ 积分即为 (1)。$B Y^2>0$ 几乎处处，给严格性和逐点趋零。固定点集闭，$c_j$ 连续，单调收敛到零在紧集上一致。对短距聚点的结论也由紧性和连续性成立。

## 加入真实角分布

上节的 $L$ 在对数长度坐标直接交织乘法与平移，故 02 的伸缩乘子 $m_0(\xi)$ 是常单位列，所有上半平面高度也相同。于是 [02 固定比损失 (1)](../../20261211-ising-c4-02-entropy/loss/average.md) 中的损失为零，整锥期望有限且为零。对单点磁权应用 02 两频极限 (4)，取 $F=\mu(g(x/\Lambda))$。左侧是常数 $p_X(g)$，右侧在正象限由连续性可取两频相同，得 $q_F$。单磁标签的自旋为零，07 静止角能量 (2) 给 $q_F=\int g(y)\,2dy/(\pi(1+y^2)^2)$。这里用的是两频极限本身；仅有带整锥损失因子的 $\mu_F=\mu p_1(g)$ 在零损失时不给此识别。

固定 $0<t<1$，分式分解或对 $\int_{\mathbb R}(y^2+a^2)^{-1}dy=\pi/a$ 求导给
$$
              \int\frac{2\,dy}{\pi(1+y^2)^2(1+t^2 y^2)}
                         =\frac{1+2t}{(1+t)^2}.
$$
令 $t=\sqrt B$，$u=2t/(1+t)$。Beta 密度经换元给 $u\sim\mathrm{Beta}(2\delta,1/2-\delta)$，故
$$
      1-c_1=E[u^2]/4=
          \frac{2\delta(2\delta+1)}{4(\delta+1/2)(\delta+3/2)}
                   =\frac{2\delta}{3+2\delta}.
$$
式 (1) 的严格界和固定点邻域的结论不需要本节输入。
