# 非负位置读数上的偶极下界失效

采用[法向与切向偶极](dipole.md)及其输入，另用 t13s [有号磁首项](../../20261211-tangent-uniqueness/higher/signed.md)、[短磁对的分离误差 (2)–(3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)和主端[面上接触 (4)](../plane/charge.md)。这是条件反例，只排除加强的命题。

## 结论

任取一枚实际切线。存在 $h_j\downarrow0$ 及非负偶的柱多项式族 $H^{(j)}_z$，支撑在固定紧片内，关于差场次数始终为四，令 $N,T$ 如[偶极式 (3)](dipole.md)，则
$$
       c\le N(H^{(j)})\le C,\qquad
                          T(H^{(j)})\le -c/h_j.                  \tag{1}
$$
也有另一组满足相反的 $T\ge c/h_j$。故单靠非负性无法将任意位置读数的切向偶极和从下方按法向控制。以下构造没有满足 $H_z=\nabla_zG$ 的相容性，不排除[主端判据](../plane/ratio.md)。

## 近端的偏移

以 $\rho$ 表非负光滑紧支概率窗，$\rho_h(x)=h^{-2}\rho(x/h)$，$V_h=E X(\rho_h)^2\asymp g(h)^2$。伸缩到 $h$ 后改以 $g(h)$ 作磁单位，沿 $h_j\downarrow0$ 取一条实际切线 $Z$ 作为极限。可先取极限再指定固定形状 $\rho$。对一枚场 $X$ 记
$$
 Q_X(f,g,k)=
   \left(\int f\right)E[X(g)X(k)]
   +\left(\int g\right)E[X(k)X(f)]
   +\left(\int k\right)E[X(f)X(g)]
                          -\mathcal L_X[X(f)X(g)X(k)] .
$$
由 Lebowitz 和 GKS，对三枚非负窗 $Q_X\ge0$，且去掉右边任一正项后的另外两项之和仍为上盖。可选 $\rho$ 使 $Q_Z(\rho,\rho,\rho)>0$。事实上取一枚非负非零 $f$，在其外一枚点 $x$ 附近取光滑概率窗 $k$，由[面上接触 (4)](../plane/charge.md)的一次系数，$Q_Z(f,k,k)\to2\int K_Z(|x-y|)f(y)d^2y>0$。取 $f$ 与充分小的 $k$ 正组合后归一即可。

对任意实窗 $q$，置
$$
   c_h(q)=\frac{\mathcal L_X E_Y[S(q_h)D(\rho_h)^2]}{V_h}
            = 2\int q-\frac{Q_X(q_h,\rho_h,\rho_h)}{V_h}.          \tag{2}
$$
等式由独立性直接展开。沿 $h_j$，$c_h(q)$ 收敛到 $c_*(q)$，即用 $Z$ 和宽度一的相同公式，因远磁荷在固定窗与实际切线紧集上连续，换单位时分子、分母同时改同一倍数。记 $g_b(x)=\rho(x-b e_1)$。$c_*(g_0)<2$，$c_*(g_b)\to2$ 当 $b\to\infty$，后者使用刚才的去一项上盖。沿平移可直接微分固定光滑窗，故存在固定 $b>0$ 令 $q^{(a)}=-\partial_a g_b$ 满足
$$
                           c_*(q^{(1)})>0 .                        \tag{3}
$$

## 分离的两层配对

对 $A_h(q)=S(q_h)D(\rho_h)^2/V_h$，$k$ 为远离原点的固定光滑窗，$a=1,2$，有
$$
 \begin{split}
 \mathcal D_a E_Y[A_h(q)D(k)^2]
       &= c_h(q)\mathcal D_a E_Y[S(\rho_h)D(k)^2]+O_{q,k}(h^\epsilon),\\
 \mathcal L_X E_Y[A_h(q)D(k)^2]&=O_{q,k}(1).
 \end{split}                                                       \tag{4}
$$
说明误差对远端的控制。$A_h(q)-c_h(q)S(\rho_h)$ 的两份单层磁荷都为零，一次及二次范数皆为 $O_q(g(h))$。其中 $Y$ 的系数同 $X$，因为交换两层不变。对固定正距以外的任意两层可积外读数 $W$，有
$$
     \left|E[(A_h(q)-c_h(q)S(\rho_h)) W]\right|
                     \le C_q h^\epsilon E|W| .                     \tag{5}
$$
具体按两个独立层展开，整体翻号奇的每项有一层为奇、一层为偶。对偶层局部因子条件到外部时，用[图样比较 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)把它替换为均值，误差至多常数乘其一次范数和 $1/g(h)$；奇层的投影也有因子 $1/g(h)$。两因子相乘、付局部范数 $O(g(h))$ 后已是正幂。对余下单奇层用[有号首项](../../20261211-tangent-uniqueness/higher/signed.md)，首项由 (2) 精确消去，得 (5)。同样方法使 $E[S(\rho_h)W]$ 有 $C E|W|$ 上盖。

将[偶极 (2)](dipole.md)中的 $J_{a,L}/p_L(0)$ 先预测到包住所有局部窗的一圈固定厚度外壳，此壳与近端有固定正距。预测的上确界按该稿 (2) 后的镜奇估计一致有界，[开壳分隔](../../20261211-tangent-uniqueness/box/markov.md)使替换在与全部内读数配对时精确。取此外壳读数乘 $D(k)^2$ 作 $W$，先用 (5) 再送 $L\to\infty$，得 (4) 首行。磁荷只需用原远端有界预测，给次行。这样没有把一个随 $L$ 发散的一次范数乘进小半径误差。

取 $k$ 支在 $e_1$ 旁半径 $\delta$ 的小圆盘内，是关于该点径向对称的光滑概率窗。直接展开，
$$
  \mathcal D_a E_Y[S(\rho_h)D(k)^2]
    =2\mathcal D_a X(\rho_h)\,E X(k)^2
           -2 (e_1)_a E[X(\rho_h)X(k)]+O(\delta^\xi).              \tag{6}
$$
因为 $\mathcal D_a X(k)=(e_1)_a$，而将 $X(k)^2$ 替换为其均值的配对误差由[短磁对的分离误差 (2)–(3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)给出。此时远端仍在刚才的固定大外壳作有界替换，$X(\rho_h)$ 也可在原点附近与 $k$ 分离的固定小壳上预测成有界量。因此误差常数对小 $h,\delta$ 一致。先固定 $\delta$，送 $h\to0$，首项趋零，因 $\mathcal D_a X(\rho_h)=O(h)$。再把 $\delta$ 选得足够小，第二项在 $a=1$ 时任意接近 $-2K(1)<0$，在 $a=2$ 时为零。

## 非负读数及其费用

在 (3) 选定 $b$ 后，置
$$
             H_z=g_{b,h}(z)\frac{D(\rho_h)^2}{V_h}D(k)^2,\qquad
             g_{b,h}(z)=h^{-2}g_b(z/h).
$$
[偶极 (3)](dipole.md)中含 $\mathcal L_X$ 的项按 (4) 次行有界，因为 $z_a\partial_a g_{b,h}$ 仍是固定窗按 $h$ 缩放。其余项之和为
$$
     \frac1h \sum_{a=1}^2 \mathcal D_a E_Y[A_h(q^{(a)})D(k)^2] .
$$
由 (3)、(4)、(6)，先取固定充分小的 $\delta$ 再沿 $h_j\downarrow0$，该式小于 $-c/h_j$。把远窗中心改为 $-e_1$，第一坐标首项反号，给出正向发散。

最后按[两层配对 (4)](replica.md)证明中的第一层删图表示，在每一原格删图与完整图中先将 $Y$ 翻号，乘积 $D(\rho_h)^2 D(k)^2$ 成为两层正窗的和之积。所有原矩非负，保留四个标全在完整层的项并用 GKS 得下界 $V_h E X(k)^2$。上界由两层各自的 Wick 及删图二点受完整图支配给 $C V_h E X(k)^2$。取极限并积分质量一的 $g_{b,h}$，得 (1) 的 $N$ 估计。

反例的 $H$ 是一枚非负位置窗乘一个非负偶多项式。若 $H=\nabla G$，则 $\nabla_w H_z=\nabla_z H_w$。这里在 $w$ 靠近远窗、$z$ 靠近原点时，右边为零而左边一般非零。后续如从局部正性证 (6)，需先利用这个对称约束。
