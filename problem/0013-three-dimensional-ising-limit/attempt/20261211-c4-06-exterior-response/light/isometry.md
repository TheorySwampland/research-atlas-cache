# 远位置尾给一维等距式

本端为 ising-c4-06。沿用[能量极限](energy.md)的全部前提和记号，特别是伸缩不变**概率**、07 的完整向量等式和 08 的全剖面速度取等。以下为条件推导，未独立复核上游。记 $\mathbb R^\times=\mathbb R\setminus\{0\}$。

## 结论

存在 $c\ge0$，使
$$
 \begin{aligned}
  R^3\langle Z_1,\mu(R\,dx) Z_1\rangle
                   &\longrightarrow c\,\frac{dx}{|x|^4}
                    &&\text{于 }\mathbb R^\times\text{ 上模糊收敛},\\
 \boxed{\quad
 \int\langle B_g(x),\mu(dx) B_g(x)\rangle
                   = c \int_{\mathbb R} |g'(x)|^2\,\frac{dx}{|x|^4}
          \quad} & &&(g\in C_c^\infty(\mathbb R^\times)).
                                                                    \tag{1}
 \end{aligned}
$$
特别对两枚支撑分离的 $g,k$，左边的交叉内积为零。该结论不假设光线测度逐点有密度，也不要求二阶能量域。下文先证实 $g$ 的式子。取楔反射实结构，$\mu$ 保实，$Z$ 实，$\bar v_q=v_{-q}$，故实 $g$ 的 $B_g$ 为实，复线性扩张立即给复测试。

## 先证一般能量平均

写 $A_u=G(e^{iux})$，$m(h,k)=\langle Mh,Mk\rangle$，内积对第二槽线性。取实、非负的光滑偶概率密度 $w$ 支在 $1/2<|v|<2$，下式的区间也可任意放宽到固定正紧带及其反射。使用平均 $w(v/R)\,dv/R$，记作 $\operatorname{av}_R$。设
$$
   F(x)=\int e^{-iqx} h_q\,d\eta(q),\qquad
   \int (1+|q|)(\|h_q\|+\|Mh_q\|)\,d|\eta|(q)<\infty .
$$
$\eta$ 可取复测度。则
$$
 \lim_{R\to\infty}\operatorname{av}_R
 \left\|D_{|v|}\int A_{v-q} h_q\,d\eta(q)\right\|^2
          =\int\langle F(x),\mu(dx) F(x)\rangle.                    \tag{2}
$$
右边作为 $\mu$ 的膨胀 Hilbert 空间范数定义。以下也可直接用交换表示及每个谱点的概率。

由 [02 内部型](../../20261211-ising-c4-02-entropy/harmonic.md)和速度取等，对实光滑有界 $f$ 有
$$
       \|M G(f)h\|\le C(\|f\|_\infty\|Mh\|+\|f'\|_\infty\|h\|).
$$
可从 $\|Me^{itG(f)}h\|\le\|Mh\|+|t|\|f'\|_\infty\|h\|$ 对固定光滑紧支标量函数的 Fourier 反演得到，标量函数在 $[-1,1]$ 等于恒等函数，先归一化 $f$。复函数分开实虚部。特别有可用于换序的 $(1+|q|)$ 上盖。

核对每对 $p,q$。记 $a=v-p,b=v-q$，$h,k\in\operatorname{Dom}M$。在平均中，
$$
   v^{-2}m(A_a h,A_b k)
     \quad\text{与}\quad v^{-2}m(A_{-b}h,A_{-a}k)
$$
之差趋零，因换元 $v\mapsto p+q-v$ 交换两份，平移和权 $v^{-2}$ 的误差由上一段及 $w$ 光滑性给 $O_{p,q,h,k}(R^{-1})$。因此可取两者均值。极化的二重对易子给
$$
 \begin{aligned}
 &\tfrac12\big[m(A_a h,A_b k)+m(A_{-b}h,A_{-a}k)\big]\\
 &\quad=ab\,\langle h,(A_{b-a}-A_{-a}A_b) k\rangle
       +\tfrac12\big[m(h,A_{-a}A_b k)+m(A_a A_{-b} h,k)\big].
 \end{aligned}
$$
最后两项为 $O_{p,q,h,k}(R)$，除以 $v^2$ 即消失。第一项把 $ab/v^2$ 换成一，$-A_{-a}A_b$ 恰消去 $D_{|v|}^2$ 中恒等项给的普通配对。余下 $\langle h,A_{p-q} k\rangle$。对两个参数积分，用图范数上盖支配收敛，证 (2)。这一步没有在未平均时丢掉两份能量交叉项的反对称差。

## 作用于奇异的 $B_g$

对实 $g$，$\overline{K_v(g)}=K_{-v}(g)$。以下证明 (2) 保持到 $B_g$，因此也可仅对 $v>0$ 用任意光滑紧支平均。相应的图范数在 $|v|\ge1$ 上一致有界。

* 在 $v_q$ 中先减去 $-q J_w M/(1+M^2)$，余项在 $M$ 的域中，图范数至多 $1+|q|$ 的固定幂乘常数。确实在 $M>1+|q|$ 时，第二标签的差为 $O((|q|+|q|^3)M^{-3})$，第一标签为 $O(q^2 M^{-2})$，其余区间直接积分。故余项适用 (2)。
* 被减项在 $B_g(x)$ 中的系数为常数乘 $g'''(-x)$，是离零紧支。其质量波 $J_w M/(1+M^2)=(Z_1-Z_{-1})/2$。所以只须处理 $h(x)Z_r$，$h$ 光滑支在固定紧集 $K\Subset\mathbb R^\times$，$r=0,1,-1$。
* 以[调和波近似](../../20261211-ising-c4-02-entropy/harmonic.md#调和近似) $Z_{r,\epsilon}$ 代替 $Z_r$。每枚近似在 $M$ 的域中。其在 $\min(1,\Lambda)$ 权下收敛，故在右侧范数收敛，因为 $\mu(K)\le C\min(1,\kappa)$。在左侧对 $f(x)=h(x)e^{ivx}$ 分开实虚部，$\Gamma_{\Re f},\Gamma_{\Im f}\le C(1+v^2)\min(1,\kappa)$ 且 $|G(f)|\le C\min(1,\kappa)$。按调和波稿 (4) 对两近似之差使用此界，普通项在 $D_{|v|}$ 范数中一致趋零。含短长度源的项同该稿在 $G(f)^2$ 位置按 $C\Lambda^4$ 上盖，界不依赖 $v$。于是图近似对 $|v|\ge1$ 一致。

这给出
$$
  \lim_{R\to\infty}\int_0^\infty w_+(a)\|D_{aR} K_{aR}(g)\|^2da
               =\int\langle B_g(x),\mu(dx)B_g(x)\rangle               \tag{3}
$$
对每枚正半轴内光滑紧支概率密度 $w_+$ 成立。

## 提取极限测度

依[能量极限 (1)](energy.md)，(3) 左端中的被平均量可换为 $\|v^2D_vG(g)Z_v\|^2$，其中 $v=aR$。调和能量及速度取等给
$$
 \begin{aligned}
       \|v^2D_vG(g)Z_v\|^2
          &=v^2\langle Z_v,G(g'^2) Z_v\rangle -v^2\|G(g')Z_v\|^2\\
          &= T_v(g'^2)+O_g(v^{-2}),\\
       T_v(f)&=v^3\langle Z_1,G(f(\cdot/v)) Z_1\rangle .
 \end{aligned}                                                      \tag{4}
$$
第二项按[能量极限 (1)](energy.md)改用测试 $g'$，得 $\|G(g')Z_v\|=O_g(v^{-2})$。首项用 $Z_v=\sqrt v\, U_{1/v} Z_1$ 在正长度上的变换及剖面协变。

$T_v$ 在每个固定紧集 $K\Subset\mathbb R^\times$ 上质量一致有界。事实上 (4) 对各测试给上盖，可用有限个 $g'^2$ 覆盖 $K$。故 $T_R$ 有模糊收敛子列。设极限为 $T$，按 $T_{aR}(f)=a^3 T_R(f(\cdot/a))$，(3) 给
$$
             a^3 T(g'(\cdot/a)^2)
                        =\int\langle B_g,\mu(dx)B_g\rangle
                    \quad(a>0).
$$
这里先对 $w_+$ 积分再由连续性读值。实极化给全部乘积 $g'k'$。它们张成 $C_c^\infty(\mathbb R^\times)$。对一侧支撑的任意测试可取一因子在其支撑上为一、另一因子为该测试，再在两个互不相交且远离原支撑的同侧区间分别加补偿，使两因子各有零积分。于是 $T$ 唯一且齐次。横反射把 $Z_1$ 换成 $Z_{-1}$，后者也是真实结构下的复共轭，故 $T$ 偶。由对数坐标中的平移不变性得到 (1)。

**范围。** 等距式是新的必要条件，未由此证明 $Z=0$，也未证明对总质量无穷的轨道平均能在不扣纯剪切项时使用 (1)。
