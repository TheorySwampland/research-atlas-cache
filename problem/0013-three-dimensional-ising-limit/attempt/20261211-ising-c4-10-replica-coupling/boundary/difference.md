# 用有限实点与普通夹角检验纵频重合

ising-10（t17r）内部稿。沿用[真面逐频公式 (1)–(2)](fiber.md)的候选输入。这里把逐频归一换成对两枚实向量各取一次普通范数。测试本身只需要有限个正高度实磁点、真面半群和普通内积。所需的下界严格小于一。没有得到实际模型满足下界的证明。

## 测试

取给定的倍率 $L>1$、$0<a<b$，固定 $d>0$ 使 $db<\pi$。$x$ 是真面第一坐标，$\tau_s$ 平移 $s$。以[逐频稿](fiber.md#真面检验)的轴上磁预测为端，写
$$
 \begin{gathered}
      U_c=E[X(0,0,R/(2c))\mid\xi],\qquad
      V_1=e^{-(L-1)\mathcal L_{q_j}/R}U_1,\quad V_2=U_L,\\
      c_1=1,\quad c_2=L,\quad B_R=2I-\tau_{d/R}-\tau_{-d/R},\\
      n_c(t)=\left\lfloor
           \frac{R^2}{2cd}\tan\frac{dt}{2}\right\rfloor,\qquad
      Z_i(t)=B_R^{\,n_{c_i}(t)} V_i ,\qquad a\le t\le b .
 \end{gathered}
$$
$R$ 只需趋于无穷，允许按正整数取。$\mathcal L_{q_j}$ 的权只依赖横坐标 $y$，故可先作全部差分再走半群。固定 $j,R$ 时 $t$ 积分为有限和。令
$$
           C_{R,j}(t)=\frac{\langle Z_1(t),Z_2(t)\rangle^2}
                            {\|Z_1(t)\|^2\|Z_2(t)\|^2} .
$$
分母恒正，由纵频严格正密度和差分乘子仅有离散零点得到。记 $A_X(t)$ 为[逐频稿 (1)](fiber.md#真面检验)右端的极限**缺口**。则
$$
       \boxed{\qquad
          \lim_{j\to\infty}\lim_{R\to\infty} C_{R,j}(t)
             =\frac{2\sqrt L}{1+L}(1-A_X(t))
                     \quad\text{于 }L^1([a,b],dt) .
              \qquad}                                             \tag{1}
$$
因此一枚给定实际切线有尺度律，当且仅当
$$
          \lim_{j\to\infty}\lim_{R\to\infty}
                  \frac1{b-a}\int_a^b C_{R,j}(t)\,dt
                                      \ge\frac{2\sqrt L}{1+L}.     \tag{2}
$$
这恰是等号情形。取全部实际切线后，按[固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)给完整 C。这里的系数来自两枚实点窗的不同频率宽度。

## 对数频率权的集中

记 $m_{ik}$ 为 $V_i,V_k$ 的纵向交叉谱，沿用[逐频稿](fiber.md#移动的频率谱)约定。定义 $v>0$ 时
$$
       b_{ik}^{R,j}(v)=
            R\exp\!\left[\frac{R^2v}2(c_i^{-1}+c_k^{-1})\right]
                                   \frac{dm_{ik}}{dn}(Rv).
$$
在每个正紧段，这三份密度随 $R\to\infty$ 在一次范数趋于 $b_{ik}^j(v)$，即逐频稿经推进后、$j$ 固定时的光动量谱密度。该稿证明在所测频段上把 $\varphi$ 取成一即可。两份磁点、真面及半群都在纵反射下协变，两个 $V_i$ 都实且纵反射偶。故原交叉谱为实偶测度。

还须控制频段之外。因真面半群收缩且与 $P_x$ 强对易，对角项可将 $V_i$ 换成 $U_{c_i}$ 作上盖。对所有 $R\ge1$ 有
$$
      |b_{ik}^{R,j}(v)|
                   \le C_L v^{-1}(1+v^{1/2+\delta_+}) .             \tag{3}
$$
确实对角上盖为
$$
   R\int e^{-R(\sqrt{R^2v^2+k^2+m^2}-Rv)/c_i}
                       \frac{dk\,d\rho_X(m)}{\sqrt{R^2v^2+k^2+m^2}} .
$$
以 $z=(k^2+m^2)^{1/2}$，指数中的正代价至少为 $c_L\min(z^2/v,z)$，前因子至多 $v^{-1}$。用[磁质量增长 (1)](../../20261211-conformal-locality/light/scalar.md#磁质量)分别对两个指数积分即可，交叉用 Cauchy。

令 $p(v)=4\sin^2(dv/2)$。在正频侧，以
$$
       W_c(t,v)=\left(\frac{p(v)}{p(t)}\right)^{n_c(t)}
                            e^{-R^2(v-t)/(2c)},\qquad
       \widetilde Z_i(t)=
          p(t)^{-n_{c_i}(t)}e^{R^2t/(2c_i)}Z_i(t)
$$
用于证明。标量归一对夹角无影响。两侧频率相同，故
$$
   \frac R2\langle\widetilde Z_i(t),\widetilde Z_k(t)\rangle
          =R\int_0^\infty W_{c_i}(t,v)W_{c_k}(t,v)b_{ik}^{R,j}(v)\,dv .
                                                                    \tag{4}
$$
原向量是实点差分，无需在测试时对指数作数值补偿。

在首个周期 $(0,2\pi/d)$，
$$
   \partial_v\log W_c=n_c(t)d\cot(dv/2)-R^2/(2c),\qquad
   \partial_v^2\log W_c=-n_c(t)d^2\csc^2(dv/2)/2 .
$$
故首导数在 $v=t$ 一致有界，第二导数在整段至多为 $-c_*R^2$，其中 $c_*>0$，且 $R$ 足够大。因此 $W_c\le C e^{-c_*'R^2(v-t)^2}$。取 $0<v_*<a/2$ 足够小，在 $v\le v_*$ 另有 $\partial_v\log W_c\ge c_*''R^2/v$，故
$$
             W_c(t,v)\le C e^{-c_*'''R^2}(v/v_*)^{c_*''R^2}.
$$
和 (3) 合用可统一去掉小端。在其余周期用 $W_c(t,v+2\pi/d)=e^{-R^2\pi/(cd)}W_c(t,v)$，按 (3) 求和即能去掉这些周期。

## 普通夹角的系数

首周期内固定 $x$，
$$
           W_c(t,t+x/R)
                  \longrightarrow
                      \exp\!\left[-\frac{d\,x^2}{4c\sin(dt)}\right]
$$
在 $[a,b]$ 上一致，由两阶 Taylor 公式及第三阶在稍大紧段的 $O(R^2)$ 上盖。置 $\lambda(t)=d/(4\sin(dt))$。由 (3)、(4) 和上述两端估计，
$$
      \frac R2\langle\widetilde Z_i,\widetilde Z_k\rangle
            \longrightarrow
          \frac{\sqrt\pi\, b_{ik}^j(t)}
                    {\sqrt{\lambda(t)(c_i^{-1}+c_k^{-1})}}
                                      \quad\text{于 }L^1([a,b]).   \tag{5}
$$
确实在首周期稍缩后的紧段，积分核由 $C R e^{-c R^2(v-t)^2}$ 控制，列积分一致有界。因此可用 $b_{ik}^j$ 替换 $b_{ik}^{R,j}$ 并再用连续函数逼近，连续输入则按 $x=R(v-t)$ 支配收敛。首周期右端的余段直接由 (3) 及其与 $[a,b]$ 的正距处理。这里不需要逐频点态极限，也不要求不同 $R$ 的谱密度有同一连续模。

(5) 中对角极限几乎处处正，故归一平方内积依测度收敛，再由 $[0,1]$ 上盖得一次收敛。两个交叉 Gaussian 因子的乘积除以两个对角因子的乘积，恰为 $2\sqrt L/(1+L)$。最后在逐频稿的 $j$ 极限中还原 $1-A_X$，得 (1)。这只控制了必要的系数，仍须证明有号差分下的实际下盖。
