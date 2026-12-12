# 真实表费用的高斯极限梯度

使用[分层替换](separate.md)、[规则表试验 (4)–(5)](../skeleton/decision.md)、[原格磁荷 (2)–(3)](../charge.md)和[点核估计 (1)、(9)](../skeleton/analytic.md)及其工作输入。本页把一次复制后的任意允许测试传到白噪声空间。输出是一条带约束的梯度关系。随后可用任一满足指定散度的正密度为费用下盖，无须预定路径读数。

## 约定与结论

旧表 $E$ 固定，允许两层各有一份固定的二值叶强度 $0<\theta_i\le1$。在真实读标上取 $\theta_i=1$。按[分层旧表 (1)](separate.md)记旧费用 $\mathfrak J_E^0$，旧表完整报告 $Y$ 包含两层各自的叶表，$\nu$ 为其零场律。$F_i$ 是原站磁荷分数，$J_i=E_\nu F_i^2>0$，$i=X,Y$。两层独立。令 $\lambda_X=1,\lambda_Y=\lambda=\lim b_{kR}/b_R$，$R_X=R,R_Y=kR$。

按[规则中心](../skeleton/decision.md)作一次复制得 $E'$，取极限
$$
           \sqrt{N J_i}\,b_{R_i}\to\alpha_i>0 .
$$
设 $\alpha_i$ 充分小。两层的极限场分别写为 $Z_X,Z_Y$，均拉回到 $D=(0,1)^3$ 的单位坐标，保留原场单位。在 $D$ 上取两份独立标准白噪声 $W$，律为 $\Gamma$，写 $\mathcal H=L^2(D;\mathbb R^2)$，$A=\operatorname{diag}(\alpha_X,\alpha_Y)$。相对于 $\Gamma$，记
$$
   p_0=\frac{d\operatorname{Law}(W+AZ)}{d\Gamma},\qquad
   m_i=\frac{d\,[\mathcal L_i\,\operatorname{Law}(W+AZ)]}{d\Gamma}.
$$
右侧第二式表示在信号先验中把第 $i$ 层的期望换成归一磁荷 $\mathcal L_i$，其余保持原律。由[普通核及磁荷核级数 (9)](../skeleton/analytic.md)，这些密度属于 $L^2(\Gamma)$。记 $\nabla_i$ 为白噪声第 $i$ 分量的高斯导数，$\operatorname{div}_i^*=\nabla_i^*$ 为其在高斯测度下的伴随。即常向量 $h$ 的 $\operatorname{div}^* h=W(h)$。

给定 $a,b\ge0$，设两份密度 $p_X(z,W),p_Y(z,W)\ge0$，在 $dz\,d\Gamma$ 上平方可积，且 $E_\Gamma p_i(z,W)=1$ 几乎处处。只要满足
$$
 \boxed{\quad
  \operatorname{div}^*
       \left(\frac{a\alpha_X}{\theta_X}p_X,
                   -\frac{b\alpha_Y}{\lambda\theta_Y}p_Y\right)
        = \frac a{\theta_X}m_X-\frac b{\lambda\theta_Y}m_Y ,
 \quad}                                                            \tag{1}
$$
就有
$$
 \boxed{\quad
     \liminf_R\mathfrak J_{E'}^0(a,b)
                 \ge\int \mathfrak J_E^0(a p_X,b p_Y)\,dz\,d\Gamma .
 \quad}                                                            \tag{2}
$$
式 (1) 只要求两项合起来成立，可以按多项式测试。这里的 $p_i$ 允许依赖权。对于每个固定的旧表，(2) 只在下一步半径趋于无穷时使用。

## 极限允许梯度

取趋近左侧下极限的一列奇测试 $g'$，其与 $\bar D'-g'$ 都逐标递增，$D'$ 为新表叶和。奇部保持同样的预算和磁荷。用[一次复制稿 (9)](../skeleton/decision.md)的基准耦合，把每小区内的独立旧表 $\nu$ 样本同该小区的白噪声标准坐标相联。不同小区独立，白噪声的正交补独立补足。定义
$$
 \begin{aligned}
       G_R &=g'(D')/b_R,\\
       g_l(d)&=N[g'(d,D'_{-l})-g'(0,D'_{-l})],\\
       U_{i,R}(z)&=\frac1{N|C(z)|}\sum_{l\in C(z)}
                                      \ell_i^0(g_l) .
 \end{aligned}
$$
在 $G_R$ 中输入均为基准样本，$C(z)$ 是 $z$ 所在小区。$g_l$ 中的 $d$ 是第 $l$ 个位置整份旧和表。给定其余位置，$g_l$ 属于旧表的允许类。故两个 $U_{i,R}$ 均在 $[0,1]$，向量落在同一紧凸集
$$
     K_E=\{(\ell_X^0(g),\ell_Y^0(g)):
                                  g\text{ 是旧表允许函数}\}.
$$
改变一份旧表时 $G_R$ 的振荡至多 $4/(Nb_R)$，又有 $E G_R=0$，独立变量的有界差分估计给其任一固定矩的一致上盖。常数允许依赖旧表和这一步的复制比。

对 $W$ 取条件期望，再以 $L^2$ 弱收敛抽取子列，记极限为 $G(W),u_i(z,W)$。后者仍逐点落在 $K_E$，可对可数稠密法向所给的半空间逐一检验。则
$$
           \nabla_i G(z)=\frac{\lambda_i\theta_i}{\alpha_i}
                                  u_i(z,W).                         \tag{3}
$$

为证此式，先取支撑互离的光滑函数 $h_0,\ldots,h_n$，每枚任选一个噪声分量，第零枚用 $i$。写 $B(W)=\prod_{r=1}^n W(h_r)$。要证
$$
    E[G W_i(h_0)B(W)]
       =\frac{\lambda_i\theta_i}{\alpha_i}
                    E\int_D h_0(z)u_i(z,W) B(W)\,dz .
$$
把每个测试先投到小区常数。充分细时所用小区集合仍互离。按[逐槽替换 (5)–(6)](../skeleton/projection.md)将第零槽的白噪声换成
$$
             \frac{1}{\sqrt{N J_i}}\sum_l h_{0,C(l)} F_i(Y_l).
$$
$h_{0,C}$ 为区平均。替换的二阶误差趋零，与其它槽的独立性使乘上 $B$ 后仍然成立。配对 $G_R$ 用其二阶上盖。由于第零槽与其余测试支撑互离，可以在这一步精确使用
$$
   E_\nu[F_i(Y_l)g'(D')\mid(Y_r)_{r\ne l}]
                              =\theta_i\ell_i^0(g_l)/N .
$$
得到的系数正是 $\theta_i/(b_R\sqrt{N J_i})\to\lambda_i\theta_i/\alpha_i$。其余槽在计算条件期望时也可以保留，因它们不读第零槽涉及的任何小区。取弱极限即得所需等式。

在固定 $n$ 下，这些分离乘积的线性组合稠密于 $\mathcal H^{\otimes(n+1)}$。可先用有限分区，去掉任意两槽落入同一小区的部分，再在不同小区内部作光滑逼近。等式左侧是全部槽对称后的多重积分，右侧只把后 $n$ 槽作多重积分，故均连续于相应的二范数。于是等式延至每一阶。按 Wiener 混沌逐阶的高斯分部积分公式，$G$ 的形式梯度就是 (3) 右边。后者平方可积，因而 $G$ 确在一阶高斯 Sobolev 空间，且 (3) 成立。

## 真实磁荷与白噪声密度

对每一层，
$$
         \ell_i^0(g'(D')_{\rm true})
                  \longrightarrow
             \frac{1}{\lambda_i\theta_i} E_\Gamma[G m_i] .         \tag{4}
$$
这里下标表示使用实际新表的零场磁荷。说明 (4) 的极限顺序。先用[远端逼近 (2)](../charge.md)把 $b_{R_i}\ell_i$ 在新表盒中的作用替换成固定物理距离 $L$ 的远磁窗，按该稿的二点配对归一。误差至多 $C L^{-\epsilon}$ 乘测试绝对值期望。对真实 $g'/b_R$，二阶上盖由[一次复制稿 (5)](../skeleton/decision.md)给出。叶表也成立，因对 $\bar D'\pm g'$ 仍可在叶图用正关联，线性平均的独立叶噪声只增加 $O(1/N)$ 方差。固定 $L$ 后远磁窗可按高矩截断。

现在对这枚有界远窗替身应用 t13v 的[整表试验替换](../../../20261211-ising-kac-fold/experiment.md)与[分层替换](separate.md)。高斯端在上面同一基准耦合中给白噪声乘以高斯似然，信号是 $A_R Z^R$ 的小区平均，$A_R=\operatorname{diag}(\sqrt{N J_i}\,b_{R_i})$。这一步先将 $G_R$ 也截断，以便直接使用总变差。去截断时，高斯端用 $G_R$ 在基准耦合中的任意固定矩和未标记似然的二阶上盖，真实端用前述二阶界。对固定 $L$ 再去掉远磁窗截断，高斯端可先用 Hölder 给 $G_R$ 在该端的一致二阶界，再用远磁窗在其原边际中的二阶尾界。真实端同理。因此可在高斯端改回有号代表 $b_{R_i}\ell_i$，误差仍为 $O(L^{-\epsilon})$。这次应用远端估计时，先给定近盒的信号，把耦合中全部额外噪声平均掉。高斯试验只读近盒及其固定小增厚，故可用同一远端估计。

高斯端此时是 $G_R$ 乘以有号似然 $m_{i,R}$。由[矩阵稿的核收敛](../skeleton/gram.md#矩阵映射在小强度下的展开)，有 $m_{i,R}\to m_i$ 强收敛于 $L^2(\Gamma)$。确实，各固定 Hermite 阶由普通矩与磁荷矩核的强收敛给出，小区投影不改极限。尾部用普通 Wick 配对及带磁荷时指定一枚未配槽，二范数为至多 $C^n\sqrt{n!}$ 乘一个多项式因子，再乘通道因子 $\|A_R\|^n/\sqrt{n!}$ 可求和。这个论证也适用于不作小区投影的整个格胞白噪声，以及多保留一枚空间磁槽但对它也作二阶积分的密度。由弱强配对、$b_R/b_{R_i}\to1/\lambda_i$，最后送 $L\to\infty$，得到 (4)。

## 任意容许的散度

代入 (4)，新费用沿子列趋于
$$
    b+E_\Gamma G\left(\frac a{\theta_X}m_X-
                                \frac b{\lambda\theta_Y}m_Y\right).
$$
用 (1)、(3) 后恰为
$$
              \int [a\,u_X p_X+b(1-u_Y)p_Y]\,dz\,d\Gamma.
$$
由 $u\in K_E$，几乎处处的括号不低于旧费用，得到 (2)。实际应用时可先在费用权 $a+b=1$ 的有限网上规定下盖，再用费用的一致 Lipschitz 性和所需比较函数的连续性把误差传给全区间。利用的是给定旧表后可取下一半径任意大。这里没有给出从任意满足 (3) 的 $G$ 回到实际表的反向构造。
