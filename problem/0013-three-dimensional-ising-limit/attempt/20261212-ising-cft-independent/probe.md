# 局部能量能同时检测时间和平面转动

取[柱应力 (1)–(4)](charge.md)、[平膜静态二点](static.md)、[角动量方差 (1)](gaussian.md)及[热权 (1)–(4)](average.md)全部输入。球面单位半径，$\mathcal V$ 为指定轴转动的 Killing 向量。取一个非零实光滑紧支径向函数 $f$ 在二维单位圆盘内，$f_{n,s}$ 为在球面 $n$ 的指数坐标中压至半径 $s$ 的同一测试，不另乘面积因子。令
$$
   A_n=\frac{t^2}{s}\int f_{n,s}(x)
                      \big(\mathcal S_t S_{00}(x)-\omega(S_{00}(x))\big)dx,
   \qquad
   B_n=i s [\, -bD+cJ_3,\ A_n\,],\qquad b^2+c^2=1 .
 \tag{1}
$$
两者均为 Hermitian 矩阵。只取 $|\mathcal V(n)|\ge v_0>0$ 的中心。存在 $C_0,c_0>0$，在 $s$ 充分小、$s\ge C_0t$ 时，
$$
             \boxed{\qquad
            \omega(A_n^2)\ge c_0,\qquad \omega(B_n^2)\ge c_0 .
                       \qquad}
 \tag{2}
$$
两者及 $s i[D,B_n],s i[J_3,B_n]$ 与相应的 $A_n$ 一阶导数，均为[归一局部插入 (1)](average.md)的有界项之和，故有每个固定 $p,a$ 的热范数共同上盖。在此处期望的平方只在时间涂抹以后取。

## 平膜的三份积分

用[静态稿](static.md)的分离极限，$\delta_{ij}$ 表二维切空间度量。则
$$
 \begin{aligned}
       \int C_{00,00}(1/2,x)\,d^2x &=6 f_X,\\
       \int C_{0i,0j}(1/2,x)\,d^2x &=-3 f_X\delta_{ij},\\
       \int C_{00,0j}(1/2,x)\,d^2x &=0.
 \end{aligned}
 \tag{3}
$$
第一行是[无对数稿 (5)](no-log.md)，末行由横向旋转反射。中间常数的负号来自欧氏反射对每个 $0i$ 分量给负号。

为核算中间常数，将对数迹的两次角微分放在相隔半周的两条边上。按[逐带 Ward 式 (3)](sewing.md)，每次微分给 $\int S_{0i}\mathcal V^i\,dn$ 的时间平滑，整体符号对两边相同。事实上速度为指定转动乘径向截断，只有截断导数给无迹应变，转动长度中的 $r$ 与柱时间换算正好抵消。可将两个截断导数先取光滑、最后分别集中于相隔半周的两个时刻，因为两处在固定 $t$ 下有正距。因此
$$
    -E_t J_3^2
       =\int_{S^2\times S^2}
          \mathcal V^i(n)\mathcal V^j(n')
          \langle \mathsf T_{0i}(t/2,n);
                            \mathsf T_{0j}(0,n')\rangle_t\,dn\,dn'.
 \tag{4}
$$
将 (4) 乘 $t^4$，在 $n'$ 处取 $n$ 的坐标为 $t x$。$\mathsf T$ 两枚都乘 $t^3$ 后趋于平膜分量，标架相对转角趋零，面积给 $t^2$。由[闭圈指数混合](thermal-cluster.md)对扣均值的点代表，模一致按 $e^{-c|x|}$ 支配。极限表的横向二阶张量由 $O(2)$ 必为常数乘单位。$\int|\mathcal V|^2dn=8\pi/3$，左边趋于 $-2A=-8\pi f_X$，得 (3)。

## 半周二次型

暂去掉 $\mathcal S_t$，仍用相同的全热均值中心化，记矩阵为 $A^0_n,B^0_n$。写
$$
                \mathcal B_t(Y)=\operatorname{Tr}
                                (\rho^{1/2}Y^*\rho^{1/2}Y).
$$
它是正的矩阵元平方和。[柱面守恒 (2)](charge.md)给
$$
 B^0_n=\frac{t^2}{s}\left[
              -i b S_{a0}(s\nabla^a f_{n,s})-
                    c S_{00}(s\mathcal L_{\mathcal V} f_{n,s})\right].
$$
这两种读数均自动居中，分别用热态在时间和转动下的不变性。再作一次 $D$ 交换子时，第一项用[守恒第二式](charge.md)，内容是 $S_{ab}$ 对 $s^2\nabla^a\nabla^b f_{n,s}$ 的积分。另一项用第一式。空间转动交换子只移到张量测试。所得测试均一致有界，支撑仍在该片上，交换子热均值仍为零。由半周期分离的两点指数尾，所有这些矩阵的 $\mathcal B_t$ 一致有界，和[热权稿 (3)](average.md)的二阶空间积分一样。时间涂抹与两种导数对易。

在 $s\to0,\ t/s\to0$ 时，
$$
 \begin{aligned}
       \mathcal B_t(A^0_n)
                     &=6f_X\int f^2+o(1),\\
       \mathcal B_t(B^0_n)
                     &=3f_X b^2\int|\nabla f|^2
                             +6 f_X c^2\int|\mathcal V(n)\cdot\nabla f|^2
                             +o(1).
 \end{aligned}
 \tag{5}
$$
对 (3) 作同一换元时，第一点在半径 $s$ 片上积分，坐标除 $s$。第二点相对第一点的坐标除 $t$，经 $t/s\to0$ 后两测试在各自局部极限相同。远尾仍由 (4) 后的上盖控制。$-i$ 与欧氏时间奇分量的反自伴性使第二行两次动量读数的有效系数是 $-1$ 乘 (3) 的负值。混合项为零。对允许的转动标架、中心和单位系数组均一致，可抽收敛子列验证。$f$ 径向非零，投到任一单位方向的梯度平方积分是总量一半，所以上面两行均有固定正下界。

## 从半周到实时间平滑

对有限能带 Hermitian 矩阵 $Y$，按 $D$ 的能量差 $u=t(E_i-E_j)$ 比较 $\omega((\mathcal S_tY)^2)$ 和 $\mathcal B_t(Y)$ 的非负求和权，前者多的乘子为 $e^{\pm u/2-2u^2}$。其与一之差的绝对值至多 $C|u|$。故
$$
        \left|\omega((\mathcal S_tY)^2)-\mathcal B_t(Y)\right|
            \le C\,\frac ts
                  \sqrt{\mathcal B_t(Y)\mathcal B_t(s[D,Y])} .
$$
正和截断再送极限即可用于 $A^0_n,B^0_n$。右边趋零，(5) 因而给 (2)。具体先得任意 $s\downarrow0,\ t/s\downarrow0$ 的统一正下极限，所以可固定充分大 $C_0$ 及充分小的 $s$ 门槛。
