# 两个切向平移分量的二阶矩差恰好读出应力迹

取[双面稿](bridge.md)与[Fisher 信息稿](fisher.md)的切线与候选前提。此处增加 t13t 的[迹二点判据][trace]。下文只在不相交的两个开时间区间各作一次双面投影，可以共用端面。所用坐标均为普通欧氏坐标。

## 结论

记 $I=(a,b)$、$m_I=(a+b)/2$，$j=1,2$。取两张真实磁迹，定义

$$
          P_I^j(z)=E[T_{3j}(z,m_I)\mid\xi_a,\xi_b],
                         \qquad z=(z_1,z_2)\in\mathbb R^2 .
$$

这两项均在交换两面时**反号**，且有[双面稿 (1)](bridge.md)的任意幂局部近似。它们的水平积分读出把上面报告的场坐标相对于下面沿第 $j$ 个切向刚性平移的导数。取 $I,J$ 分开，$t=|m_I-m_J|>0$。写 $b_X(r)=\langle\Theta_X(0)\Theta_X(re_3)\rangle$。有

$$
 \boxed{
 \begin{aligned}
    M_X(t)&=\int_{\mathbb R^2} z_1^2
        \left(E[P_I^1(z)P_J^1(0)]-E[P_I^2(z)P_J^2(0)]\right)\,dz\\
        &=\frac{\pi}{2}\int_t^\infty (r-t)^2 r\, b_X(r)\,dr .
 \end{aligned}}                                                     \tag{1}
$$

特别地，$0\le M_X(t)\le C t^{-2}$，且

$$
            M_X'''(t)=-\pi t b_X(t).                               \tag{2}
$$

在任意单个 $t$ 处两项二阶矩相等，当且仅当 $X$ 有尺度律。只需取 $I=(-t,0),J=(0,t)$，也可将第一行写成 $\int(z_1^2-z_2^2) E[P_I^1(z)P_J^1(0)]\,dz$。此时两个读数只用三张面，分别为相邻两张相对于彼此的切向位移读数。

## 位移与配对

交换两面是关于中平面的反射。$T_{3j}$ 只有一个法向指标，故反号。有界壳的替代与局部化对各分量相同。对局部面函数 $F,G\in L^2(\pi)$，令 $\tau_v G$ 表 $G$ 的测试位置平移 $v\in\mathbb R^2$，则

$$
  \int_{\mathbb R^2} E[P_I^j(z) F(\xi_a)G(\xi_b)]\,dz
      =\left.\frac{d}{du}E[F(\xi_a)(\tau_{u e_j}G)(\xi_b)]\right|_{u=0} .
                                                                    \tag{3}
$$

只须把[双面稿 (3)](bridge.md)中速度方向由 $e_3$ 改成 $e_j$，接触公式对刚体平台只留下右端。为免对一般面函数直接微分，先对面磁多项式用法向涂抹，再取极限。可先将等式在小平移区间积分，左侧用点代表上盖 $C(|I|+(|z|-C_0)_+)^{-3}\|F\|_2\|G\|_2$，$C_0$ 包含整个小平移区间内的支撑。平面平移在二次空间上强连续，故左端移位版本连续并可用多项式逼近。积分式传递后再微分即可。取有限方片时按[双面稿 (9)](bridge.md)的同一论证，(3) 左侧的条件插入给出该片相对位移的对数导数。

由[Fisher 稿 (3)–(4)](fisher.md)同样适用于这些分量，

$$
       E[P_I^i(z) P_J^j(0)]
          =\langle T_{3i}(z,m_I)T_{3j}(0,m_J)\rangle .
$$

因此只依赖于两个中点的间距，$I,J$ 的宽度并不进入 (1)。每一个 $t>0$ 上，积分乘二阶水平矩仍绝对可积。

## 只用守恒与旋转

写 $C_{\mu\nu,\rho\sigma}(z,t)=\langle T_{\mu\nu}(z,t)T_{\rho\sigma}(0,0)\rangle$。由[分离核界][kernel]，其 $k$ 阶导数为 $O_k((|z|+t)^{-6-k})$。平移与[两端守恒][stress]给出

$$
        \partial_t^2 C_{3i,3j}
                 =\sum_{a,b=1}^2\partial_{z_a}\partial_{z_b} C_{ai,bj}.
$$

对 (1) 的第一行用两次分部积分，得到

$$
        M_X''(t)=2\int_{\mathbb R^2}
                            ( C_{11,11}(z,t)- C_{12,12}(z,t))\,dz .
                                                                    \tag{4}
$$

按[法向零式 (2)][zero]，任何一端的 $T_{3j}$ 在水平积分后都为零，$j$ 也可为三。故取 $A=(T_{11}+T_{22})/2$，$B=(T_{11}-T_{22})/2$，水平积分后 $A$ 等价于 $\Theta/2$。$A,B$ 的混合项为零，因交换水平轴时 $A$ 不变而 $B$ 反号。水平旋转 $\pi/4$ 把 $B$ 换成 $\pm T_{12}$，两端自配对的积分相同。故 (4) 恰给

$$
       M_X''(t)=\tfrac12\int_{\mathbb R^2}
                    b_X\big(\sqrt{|z|^2+t^2}\big)\,dz
                =\pi\int_t^\infty r b_X(r)\,dr .
$$

由核上盖，$M_X(t)=O(t^{-2})$，一阶导数为 $O(t^{-3})$。从无穷远积分两次得 (1)，再微分得 (2)。由[单距离迹判据][trace]，$b_X\ge0$，且任一非尺度切线上所有正距离处严格为正。这里没有对由某一端取迹所产生的接触分布求导。

## 两个分量各自的量级

同一计算不相减时，第二项的矩为

$$
       M_{\perp}(t)=\int_t^\infty (u-t)\, k_{X,S}(u)\,du ,
        \qquad S_{12}=S_{21}=1/\sqrt2,\quad S_{11}=S_{22}=0 ,
$$

其中 $k_{X,S}$ 是[水平剪切稿 (1)][shear]的量。故 $M_\perp(t)\asymp t^{-2}$，而纵向项为 $M_\perp(t)+M_X(t)$。两项都不会因高处预测变弱而消去。用共用端面的区间时，令 $A_h^j(z)=E[T_{3j}(z,h)\mid\xi_0]$。再由单面 Markov 和镜像反号，

$$
     M_X(t)=-\int_{\mathbb R^2}(z_1^2-z_2^2)
                     E[A_{t/2}^1(z)A_{t/2}^1(0)]\,dz.             \tag{5}
$$

这个式子也表明实数 $M_X(t)$ 的正号不来自两张面的逐项相关为正。

## 缺口

已得到精确非负差。仍未证明任一方向与其正交方向的有权积分相等。特别地，(3) 只给水平总位移的导数。(1) 的二阶空间矩使用具体按应力点条件化的密度，任意具有同一总位移导数的局部密度不能自动代入。

[trace]: ../../20261211-conformal-locality/stress/trace.md
[kernel]: ../../20261211-conformal-locality/stress/kernel.md
[stress]: ../../20261211-conformal-locality/stress/separated.md
[zero]: ../../20261211-conformal-locality/trace/plane.md
[shear]: ../../20261211-conformal-locality/choice/comparison/shear.md
