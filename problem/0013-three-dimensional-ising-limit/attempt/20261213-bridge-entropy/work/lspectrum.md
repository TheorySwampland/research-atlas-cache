# 两个真实横面谱怎样合成斜向比较的势

使用[斜角守恒与回归量](lturn.md)、[原格横面 (1)–(3)][ratio]的候选输入。各个横面只取零切向动量，因而不需要对单条轨道假定洛伦兹质量谱有密度。取同一实际切线，物理应力单位同[轴向稿][axis]。以 $k_2(r)$ 表示单位剪切 $(T_{11}-T_{22})/\sqrt2$ 的水平面二点积分，$k(r)=2\pi\int_r^\infty v b_X(v)dv$ 为迹的同类积分。两份均由真实最近邻键差给出，换算见[原格横面 (3)][ratio]。以 $R_a$ 表示[变号稿](lturn.md)的未来积分，在正半径记作 $\int_1^\infty v^{-a}f(rv)dv/v$。

## 1　精确的正组合

写 $S=r^4 k_2/(2\pi)$，$K_0=r^4 k/(2\pi)$，引入
$$
 H=S+\frac{K_0}6+\frac13 R_2 K_0=S+\frac16 R_2 B .
$$
第一式在横面上只用正系数，第二式用 $K_0=R_4B$。则
$$
 \boxed{\begin{aligned}
    H &= \left(\tfrac13 I-\tfrac16 R_2-\tfrac12 R_4\right) C_0,\\
    C_0 &= \left(3I+\tfrac92 R_1+\tfrac32 R_3\right) H ,
           \qquad C_0=(3P-A)/2 .
 \end{aligned}}                                                     \tag{1}
$$
特别地，$3P-A$ 有统一严格正下盖。第一行有减项，第二行各项都正。若 $D=0$ 在某一开区间成立，就有整轴 $C_0=c$，$H=c/8$。反之亦然，$H$ 由正距离 Laplace 表示实解析。

证明。设分离方向与垂线夹角余弦为 $x$。对单位剪切，三个正交投影的平方绕轴平均为 $3(1-x^2)^2/8,(1-x^4)/2,(1+6x^2+x^4)/8$。例如第一项是 $\tfrac32((1-x^2)\cos 2\varphi/\sqrt2)^2$ 的方位角平均，第二项为 $2(|Jn|^2-(n^\top Jn)^2)$ 的平均，$J$ 为该剪切矩阵。水平面换元至分离距离，混合项反号，得
$$
 8S=3(R_4-2R_6+R_8)Q-4(R_4-R_8)P+(R_4+6R_6+R_8)V .
$$
记 $z=d/d\log r$，在有界光滑函数上 $(a-z)^{-1}=R_a$。代入
$$
 T=R_2(2Z+2z C_0/3),\quad P=C_0+T/2,\quad Q=C_0+3T/2+Z,\quad
 V=((3-z)P-Q-2Z)/2,\quad B=6(3-z)R_6 Z .
$$
合并 $Z$ 项为 $-R_2 B/6$，$C_0$ 的乘子为
$(3-z)(1-z)/(3(4-z)(2-z))$。它与其倒数作部分分式分解即 (1)。这里可先沿对数半径用光滑核卷积，再撤掉卷积，所有正参数的逆都以有界解唯一确定，故没有暗含的幂次解。

[变号稿 (1)](lturn.md)的同一枚反例还满足
$$
             H\ \le\ \frac{C_0}8-\frac7{32}F,\qquad
             R_1 H-H\ \ge\ \frac38F .                             \tag{2}
$$
事实上 $H-C_0/8=-R_2\dot C_0/12-R_4\dot C_0/8$，
$R_1H-H=(R_2+R_4)\dot C_0/6$。代入 $R_2\dot C_0=3F/2$ 和 $R_4\dot C_0\ge3F/4$。所以若在所选反例点 $F>0$，必有某个长距 $H$ 严格更大。这是另一份只用相同实现列的约束。

## 2　整轴取等使两份谱逐点受控

以正测度记
$$
 \frac{k_2(r)}{2\pi}=\int_0^\infty m^3 e^{-mr}d\rho_2(m),\qquad
 \frac{k(r)}{2\pi}=4\int_0^\infty m^3 e^{-mr}d\rho_0(m) .
$$
测度定义在 $(0,\infty)$。存在性可直接从两份横面反射正性得到。以有限水平窗按面积除后趋全平面，正距离分离上盖允许取极限，故 $k_i(s+t)$ 正定。等价地在原格上对固定足够大的整数间距后移，用过站镜和键镜给移位 Hankel 正性，以有界性得 $[0,1]$ 的矩表示，再把传递变量写作 $e^{-m/N}$。具体地，用[横面稿 (3)][ratio]的共同定标和两份距离 $r/2,r$ 的上盖，沿子列在有限质量闭区间取弱极限，$m>M$ 在 $r$ 的尾由 $e^{-rM/2}$ 乘 $r/2$ 处上盖控制。固定格单位的后移不改变分离极限，传递变量零处不进入。对正有理距离对角取列后由连续性得全部正距离。$O(r^{-4})$ 排除 Laplace 谱的零原子，按每个 $[M/2,M]$ 在 $r=1/M$ 测试再求和给 $\rho_i((0,M])\le C M$。Laplace 唯一性可在乘 $e^{-m}$ 后推至 $[0,1]$ 用多项式稠密性得到。

定义
$$
 d\nu(m)=d\rho_2(m)+\frac23d\rho_0(m)
        +\frac4{3m^2}\left(\int_{(0,m]} u\,d\rho_0(u)\right)dm .
$$
则 $H/r^4=\int m^3 e^{-mr}d\nu$。确实最后一项由
$\int_u^\infty m e^{-mr}dm=e^{-ur}(u/r+1/r^2)$
和 $R_2K_0/(3r^4)=(3r^2)^{-1}\int_r^\infty s k(s)ds/(2\pi)$ 直接给出。于是
$$
 \boxed{\qquad D\equiv0,\ C_0=c\quad\Longleftrightarrow\quad
                d\nu(m)=\frac c{48}\,dm .\qquad}                   \tag{3}
$$
每一份被加起来的测度都是正的。故整轴取等即迫使**单条**切线的两个谱都绝对连续，且
$$
 0\le\rho'_0(m)\le c/32,\qquad
 0\le\rho'_2(m)\le c/48-\frac4{3m^2}\int_{(0,m]}u\,d\rho_0(u)
 \quad\text{几乎处处}.
$$
非固定时对一切充分大的 $m$，右端与 $c/48$ 至少相差 $c_X/m^2$，即使该质量邻域没有任何迹谱。两谱中任一有奇异部，就可直接排除这一条取等轨道。上游滑动尺度平均所给的谱上盖不能替代这里不取平均的结论。

## 3　缺额和三球曲率的换算

在 (3) 下记 $d\Delta=(c/48)dm-d\rho_2$，取 $J=\int_0^\infty r^4 b_X(r)dr$、$J_2=\int_0^\infty r^3 b_X(r)dr$，允许无穷。则
$$
 \boxed{\quad
   \int d\Delta=\frac J{12},\qquad
   \lim_{M\to\infty}M\,\Delta([M,\infty))=\frac{J_2}6 .
       \quad}                                                       \tag{4}
$$
事实上 $-r^{-1}\partial_r(k/2\pi)=b_X$，故 $J=24\int d\rho_0$，$J_2=8\int m\,d\rho_0$。Tonelli 换序给
$$
 \Delta([M,\infty))=2\rho_0([M,\infty))
                  +\frac4{3M}\int_{(0,M)}u\,d\rho_0(u).
$$
第一矩有限时 $M\rho_0([M,\infty))\to0$，无穷时第二项乘 $M$ 已趋无穷。若 $J_2$ 有限，另有
$\lim_{M\to\infty}(\log M)^{-1}\int_{[1,M]}m\,d\Delta=J_2/6$
由尾积分分部得到。这是一个正的对数发散系数，未假定谱密度逐点渐近。在[三球曲率](krmetric.md)的适用范围，(4) 第一项为 $\kappa_X/(24\pi^3)$。在[短端二阶展开](lrshadow.md)的取等分支，第二项等于外部能量二配对 $p_2/4$。

## 4　谱正性单独到哪里为止

取 $c>0$，任选非零有界光滑 $w\ge0$ 支于 $(1,2)$，$d\rho_0=\epsilon w\,dm$，按 (3) 反解 $d\rho_2$。补偿的两项均有 $O_w(\epsilon)$ 的密度界，故小 $\epsilon$ 时 $\rho'_2\ge c/96$。取 $b_X$ 的形式值为 $-r^{-1}\partial_r(k/2\pi)$，并由[整轴公式 (1)](kequal.md)生成 $Q,P,V$，则轴向守恒及两横面正谱、正下盖均成立。这里只造了这些二点数据，没有构造磁场、球面条件律或实际轨道。因此正测度和守恒不能单独排除 (3)。还需要磁场和应力的共同限制。

[ratio]: ../../20261212-ising-trace-ward/ratio.md
[axis]: ../../20261212-ising-trace-ward/axis.md
