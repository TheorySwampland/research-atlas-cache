# 单面远端磁荷的两种变化

本组研究同一条实际切线的两份独立平面迹。依赖 t13s 的[平面迹](../../20261211-tangent-uniqueness/fk/trace.md)、[单面决定整场](../../20261211-tangent-uniqueness/fk/single.md)、[远端泛函 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)、t13t 的[分离磁核与欧氏性](../../20261211-conformal-locality/result.md)及下述短点对输入。保留各自的候选核验状态。这里不预设尺度律。

## 两个线性泛函

令 $X,Y$ 为同一实际磁切线在同一平面上的两份独立线性迹。面坐标 $z\in\mathbb R^2$。允许将场乘同一个固定正常数。把远端探针也取在此平面上，$\mathcal L_X X(g)=\int g$。对两份迹的联合读数置
$$
 \mathcal L_\pm H=\mathcal L_X(E_Y H)\pm\mathcal L_Y(E_X H),\qquad
 S=X+Y,\quad D=X-Y,\quad D_s(z)=X(e^s z)-Y(e^{-s} z).
$$
本组不除 $\sqrt2$。测试 $G$ 是差场的光滑柱函数，位置窗实、面内光滑紧支，函数及各阶导数至多多项式增长。$\nabla_z G$ 表取一阶变分的密度，若 $G(D)=\Phi(D(g_1),\ldots,D(g_n))$，就是 $\sum_j g_j(z)\partial_j\Phi$。用同一约定作反复微分。写
$$
 \boxed{\begin{aligned}
 B(G)&=\partial_s|_0\,\mathcal L_+ G(D_s),\\
 R(G)&=\mathcal L_- G(D)-\mathcal L_+\big[S(\nabla G(D))\big].
 \end{aligned}}                                                     \tag{1}
$$
$S(\nabla G(D))=\sum_j S(g_j)\partial_j\Phi$。两个泛函都只读 $G$ 的奇部，都杀掉线性项。$B$ 是在不改单位时的伸缩导数。$-R$ 是把两场单位分别乘 $e^s,e^{-s}$ 并对两枚远端泛函分别除以同一乘数以后，所取的相应导数。支撑在某固定紧域时远端泛函对一阶范数有界。公式 (1) 都在普通概率律下先做读数，再作用远端泛函。伸缩的导数只须微分光滑窗，Wick 及面内二点可积上盖 $C|z-w|^{-2b},\, b<3/4$ 足以交换。

取非负光滑紧支面概率窗 $\varphi$，以 $K(r)$ 表迹的二点密度。远端近似为
$$
  \mathcal L_X H=\lim_{l\to\infty}\frac{E[X(\varphi_{l e_1})H]}{K(l)},
  \qquad \varphi_{l e_1}(z)=\varphi(z-l e_1).
                                                                  \tag{2}
$$
这与体窗稿的泛函相同。先在原格用有号投影对保留的有界局部读数作远端逼近，远端各站求和用同一相对误差。固定距离时可用平面迹收敛，最后将远距送无穷，分母用固定平移相对误差消失。延到多项式增长读数时先截断再用同一个一阶范数上盖。上述做法也适用于 $Y$ 及 $\mathcal L_\pm$，导数按零处固定的带导数窗读数处理。

## 比例与尺度律

给定 $\lambda\in\mathbb R$，下列条件等价。

1. $B(G)=\lambda R(G)$ 对所有柱多项式成立。
2. 原体场满足 $e^{\lambda s}X_{\rm bulk}(e^s\,\cdot)\overset{\rm law}=X_{\rm bulk}$ 对所有实 $s$ 成立。

证明时写 $M(g)=E e^{X(g)}$，$L(g)=\mathcal L_X(e^{X(g)})/M(g)$。以 $g_s(z)=e^{-2s}g(e^{-s}z)$ 表保持质量的推前。取 $G(D)=e^{D(g)}$，即逐次取其 Taylor 系数。平面线性迹的高斯型矩上盖也控制固定窗微分后所需的量。由独立性与翻号，
$$
 \frac{B(G)}{2M(g)^2}=\partial_s|_0 L(g_s),\qquad
 \frac{R(G)}{2M(g)^2}=L(g)-D L(g)[g] .                            \tag{3}
$$
因此比例条件正好给出 $\partial_s(e^{-\lambda s}L(e^{\lambda s}g_s))=0$，因为可把 $e^{\lambda s}g_s$ 作为新的零时窗。反向亦可按 Taylor 系数极化。按 (2) 换元，$e^{\lambda s}X(e^s\,\cdot)$ 的倾斜磁荷恰为 $e^{-\lambda s}L(e^{\lambda s}g_s)$。在换元时远窗的固定宽度改变无碍。故只需证明一张面上所有 $L$ 决定迹律。然后由所引单面定理回到体场，包括任意已固定的正常数。

## 不在面内用平方的二次自平均

[体磁荷恢复](../../20261211-tangent-uniqueness/transport/charge.md)中 $4b<3$ 给体积上的短距平方可积性。平面不能直接用 $4b<2$。这里保持一枚额外点与源的支撑分离。

令 $x$ 与 $\operatorname{supp}g$ 相隔正距，$\rho_{h,x}$ 为 $x$ 周围半径 $h$ 的光滑概率窗。用 $m_g(x)$ 表 $D\log M(g)[\delta_x]$，$s_g(x)$ 表 $D L(g)[\delta_x]$。记号可只按 $g$ 的各固定阶 Taylor 系数理解。则
$$
 \lim_{h\downarrow0} D^2L(g)[\rho_{h,x},\rho_{h,x}]
                       =-2s_g(x)m_g(x)                              \tag{4}
$$
逐阶成立。事实上两次微分 $M L=\mathcal L_X(e^{X(g)})$，含 $X(\rho_{h,x})^2$ 的项可同时减去该读数的方差。在每个固定阶，减去后无论是否有远端泛函都趋零。这里应用[热斜率稿 (2)–(3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)的短磁对在任意分离外读数下的绝对幂误差。带远端泛函时，取一圈包住所有局部窗的固定厚开壳，按有号投影将 (2) 的远腿投到壳上，有一致上确界。于是仍为分离外读数，面内其余各窗的固定矩有统一上盖。单腿的极限用分离点连续性或先在点周围固定小壳投影。二点在面内可积，且两个近点的中心化误差为 $O(|z-w|^\xi)$，无需在面内估计平方的方差。

由 $s_0(x)=1$，可形式除法从 (4) 恢复 $m_g(x)$ 的逐阶系数。给定任意有限个两两分离的面窗，取其中一枚作 $x$ 积分，其余窗的线性组合作 $g$，便知分离窗全部联合累积量。按矩与累积量的有限分拆，分离点核亦确定。Wick 与面内二点可积性排除重合超平面上的额外质量。由指数矩即得整张面律。

## 后续

[伸缩正性](opening.md)与[单位变化的正性](weight.md)分别给出 $B,R$ 在同一个三阶导数锥上的符号。还未证明它们必成比例。若每枚实际切线均满足这一比例条件，则还可接 07 端的[慢漂移候选](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。此处未独立复核该长链。
