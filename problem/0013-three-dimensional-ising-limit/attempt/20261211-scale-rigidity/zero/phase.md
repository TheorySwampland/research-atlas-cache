# 实零集的定向、整数计数与柯西输入

采用[严格远端 Rayleigh 界 (1)](remote.md)的前提，$M(v)=E e^{iX(v)}$，$H(v)=\mathcal L_X(\sin X(v))$，$v$ 是任意实光滑紧支窗。这些是实际切线上的条件结论。正源一条射线的正实部见 t13t 的[奇阶稿][odd]。这里处理整个有号实源空间以及实零集上的取向。

## 连续相位和有号整数

$M,H$ 不同时为零。定义 $\theta_X(v)$ 为 $M(v)+iH(v)$ 的连续辐角，从 $\theta_X(0)=0$ 提升。具体可以沿 $s\mapsto sv$ 积分辐角导数；任意两条紧支实源路径可在它们的线性空间内作同伦。有限维方向上它是实解析的，且
$$
    D\theta_X(v)[g]=
       \frac{M(v)D H(v)[g]-H(v)D M(v)[g]}{M(v)^2+H(v)^2} .
                                                                  \tag{1}
$$
因此 $\theta_X$ 在非负非零方向严格递增，在翻号下变号，对刚体运动不变。对任意固定有界盒中的实源，振幅有共同上界时，(1) 对非负方向在同盒上有正的统一下界乘 $\int g$，因为分母一致有上界。若把场单位乘 $c>0$，则 $M_{cX}(v)=M_X(cv)$，$H_{cX}(v)=c^{-1}H_X(cv)$。

对 $M(v)\ne0$ 写
$$
     k_X(v)=\left\lfloor\frac{\theta_X(v)}{\pi}+\frac12\right\rfloor .
                                                                  \tag{2}
$$
这就是从原点到 $v$ 穿越特征函数零集的有号次数，正方向穿越加一。允许切触，按 (2) 统计两侧的净变化。$k$ 局部常数，对场单位改变有 $k_{cX}(v)=k_X(cv)$，且 $\operatorname{sign} M(v)=(-1)^{k_X(v)}$。对非负射线 $t g$，$k_X(tg)$ 在 $t>0$ 时为 $t$ 以内的正根个数，所有根都是单根。若 $v\circ\vartheta=-v$ 对某个刚体运动成立，则 $\theta_X(v)=0$，故 $M(v)>0$。

从原格读取 (2) 时，用 $M_s(v)=E e^{iX_s(v)}$ 及 $H_s(v)=\ell(\sin X_s(v))/u_s$，其中 $u_s$ 是[磁荷传递][mag]的场乘子。沿固定源的线段，二者及一阶导数沿取得 $X$ 的列一致收敛，由固定支撑的泛函界和 Wick。极限向量在紧线段上远离零，所以充分晚的格上相位可沿同一路径定义，且只要终点 $M(v)\ne0$，整数最终等于 (2)。不需要对全部格距同时选取一个无碰撞域。

## 远隔求和的整数精确相加

取两枚固定实窗 $v,w$，且 $M(v)M(w)\ne0$。当 $|y|$ 充分大时，
$$
                        k_X(v+\tau_y w)=k_X(v)+k_X(w).              \tag{3}
$$
在全部切线中只要两个模都有固定正下界，所需距离可统一选取。沿路径 $v+\tau_y s w$，$0\le s\le1$，[多盒公式](../response/addition.md)给
$$
 \binom{M(v+\tau_y sw)}{H(v+\tau_y sw)}
 =
 \begin{pmatrix} M(v)&0\\ H(v)&M(v)\end{pmatrix}
 \binom{M(sw)}{H(sw)}+o(1) .
$$
这是未除均值的式子，沿途允许 $M(sw)=0$。向量极限一致远离零。左乘矩阵行列式严格正，第一坐标只乘常数 $M(v)$，所以保持竖轴穿越的取向与净数；路径起点的整数为 $k_X(v)$。一致小误差不改变净数，因为端点不在竖轴。得到 (3)。对固定有限枚窗的相加可逐步选间距，或在固定比例同时拉开，用多盒展开及同一论证。

## 正方向的上半平面

记 $J(v)=H(v)/M(v)$。取实 $v$ 和非零非负实窗 $f_1,\ldots,f_l$。则
$$
        J\left(v+\sum_j z_j f_j\right),\qquad \operatorname{Im}z_j>0
                                                                  \tag{4}
$$
是全纯的，虚部严格为正。有限图上，实际复磁场 $i(v+\sum z_j f_j)$ 的实部非正，零坐标先用严格负场逼近。多变量 Lee–Yang 及单站分式给每站磁化的实部非正，故除以 $i$ 再除正数后的虚部非负，详见[正实部证明][odd]。有限自由耗尽及格极限时，分母不能恒零，因为在实参数上沿一个正方向由 (1) 不可能恒零。多变量 Hurwitz 于是保持无零，可先在每个有限图用同一理由排除恒零，或仅在极限邻域中对所有充分晚的近似使用。取一枚远端自旋的磁化除以正的零场二点，按[远端传递][mag]先在原格送远端，再送格距，给 (4) 的非负虚部。实点上非极点处的正方向导数由 (1) 严格为正，故虚部在开域内严格为正。

特别地，$M$ 在每条平行正方向的实直线上只有单根，$J$ 在那里没有极点抵消。若 $a$ 为根，$w=v+a f$，写
$$
                    J(v+z f)=\frac{p}{a-z}+O(1) ,
                    \qquad p=-\frac{H(w)}{D M(w)[f]}>0 .           \tag{5}
$$

## 柯西输入的精确推前

取 $T_j$ 为独立柯西实变量，中心 $a_j$、尺度 $b_j>0$。则
$$
   J\left(v+\sum T_j f_j\right)
      \quad\text{是中心 }\operatorname{Re}w,\ \text{尺度 }
         \operatorname{Im}w\text{ 的柯西变量},\qquad
   w=J\left(v+\sum (a_j+i b_j)f_j\right).                           \tag{6}
$$
直接证明如下。对 $u\ge0$，$\exp(iuJ)$ 在上半平面有界。对每个变量分别作 Poisson 积分，先避开实边界再由有界收敛取边值。实参数分母的零集在 Lebesgue 测度下为零，由 (1) 逐线即得。因此左侧的特征函数在 $u\ge0$ 等于 $\exp(iu w)$，在 $u<0$ 由共轭决定。特别地若 $v=0$、全部 $a_j=0$，则 $w=i Q_X(\sum b_j f_j)$。这给出了同一正源任意分割下完全相同的输出律，不等于不同切线给出同一尺度参数。

还有一条在零及极点处都适用的等式。令 $\mathcal B(v)=(M(v)+iH(v))/(M(v)-iH(v))$。对 $f\ge0$ 非零，
$$
       \int_{\mathbb R}
             \frac{|\mathcal B(v+t f)-\mathcal B(v)|^2}{t^2}\,dt
                             =4\pi D\theta_X(v)[f].                 \tag{7}
$$
确实 $\mathcal B=(1+iJ)/(1-iJ)$ 在上半平面有界，实边界上模一，因 (1) 在每一实点解析。以高度 $b$ 作 Poisson 平均，平方差均值为 $2-2\operatorname{Re}(\overline{\mathcal B(v)}\mathcal B(v+i b f))$。除以 $b$ 送零，用单调收敛和 $\mathcal B=e^{2i\theta_X}$ 得 (7)。特别地 $v=0$ 时该积分恰为 $4\pi\int f$，与切线选择无关。

[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
