# 缩到平面上一点的伸缩响应

固定磁切线 $X$。沿用[边界通量](flux.md)和[伸缩导数](generator.md)中的 $\mathcal D,\mathcal R_\nu(f),D$。本页仅要求此条切线在小尺度满足
$$
                   \limsup_{h\downarrow0} h^6 b_X(h)>0.             \tag{1}
$$
特别地，若尚无一条共形切线，则[紧性二择一](../../trace/compact.md)使每条切线都满足 (1)。

任取平面点 $y_0$、有界正高度紧支读数 $G$ 和有限组光滑 Lipschitz 权 $f$，允许包含全部仿射基。存在有界正高度读数 $H_j$，其支撑缩到 $y_0$，$\|H_j\|_\infty\to0$，使得
$$
 \boxed{\begin{aligned}
     u_{H_j G}&\longrightarrow 0,\\
     \mathcal R_a(f)u_{H_j G}&\longrightarrow
                  \tfrac12\,\partial_a f(y_0)\,u_G
                                              &&(a=1,2),\\
     \mathcal R_3(f)u_{H_j G}&\longrightarrow 0 .
 \end{aligned}}                                                     \tag{2}
$$
这里 $u_F=E[F\mid\xi]$，收敛为 $L^2(\pi)$ 强收敛，首行甚至在上确界中成立。因而 **$D$ 的图在 $L^2(\pi)\oplus L^2(\pi)$ 中稠密，伴随的定义域只有零**。同样结论对紧支光滑切向速度 $v$ 的 $\sum_a\mathcal R_a(v_a)$ 成立，只要 $\operatorname{div}v$ 在某点非零。确实，取该点为 $y_0$，由 (2) 和 $\mathcal D$ 稠密，图闭包包含整条竖直空间，减去竖直向量即可。即使要求 $A$、两个水平平移生成元和任意固定有限组法向通量在见证列上趋零，仍有这个竖直空间。

## 以迹作小盒读数

先取 $y_0=0$。在以 $(0,h)$ 为中心、半径 $h/8$ 的薄壳上，用[外侧条件代表 (2)](../../local/point.md)取 $F_h$ 代表 $h^3\Theta(0,h)$。它翻号偶，均值零，上确界至多常数。记 $U_h=u_{F_h}$、$V_y$ 为水平平移，$Q_{\nu i,h}=\mathcal R_\nu(z_i)U_h$。各 $Q$ 的二次范数一致有界。由平面正交对称和[伸缩期望 (2)](generator.md)，
$$
       E Q_{a i,h}=\tfrac12 c_h\delta_{ai},\qquad
       E Q_{3 i,h}=0,\qquad
       c_h=2 h^3\int_h^\infty k_X(s)\,ds,\quad
       k_X(s)=2\pi\int_s^\infty r b_X(r)\,dr .                       \tag{3}
$$
由 $b_X$ 单调和 $b_X(s)\lesssim s^{-6}$，有 $c_h\le C$、$c_h\gtrsim h^6 b_X(4h)$。按 (1) 选 $h_l\downarrow0$，$h_{l+1}\le h_l/2$ 且 $c_{h_l}\ge c>0$。

对固定光滑紧支平面权 $w$，有
$$
    \left\|\int w(y) V_y(Q_{\nu i,h}-E Q_{\nu i,h})\,d^2y\right\|_2
                                    \longrightarrow0.              \tag{4}
$$
这一步须对随 $h$ 改变的输入证明混合。先把 $Q$ 换成[通量稿 (1)](flux.md)在 $t=\delta h$ 的表达式，误差 $O(\delta^\kappa)$。再截到 $|z|\le M h$，由该稿的远环和，误差 $O_\delta(M^{-2\kappa})$。固定 $\delta,M$ 后，仅有 $O_{\delta,M}(1)$ 的有界应力壳读数及条件协方差的积分费用。更具体地，把每个点先乘 $h^3$，其范数为 $O_\delta(1)$，积分权的总变差为 $O_M(1)$。

对任一上确界至多一、支撑在半宽 $C M h$ 上半盒内的正高度读数，其整面预测可按统一误差 $O((M/B)^{1/2})$ 换成只给半宽 $B h$ 底面片时的预测，$B\gg M$。这是[单面迹稿](../../../20261211-tangent-uniqueness/fk/sharp.md)中比较底面和其余五面的估计，另用立方表面内外条件独立。也可在原格先作替换并直接估计两个平移像的协方差，再以该稿 (7) 对原来的整面预测传递。于是固定 $\delta,M,B$ 时可用半宽 $B h$ 的有界平面读数逼近上述截断表达式，误差随 $B\to\infty$ 一致消失。任意两枚相异固定平移的这些局部读数在 $h\downarrow0$ 时协方差趋零，由[相对混合 (3)](../../field/base.md)。按此顺序去误差并对两平移变量用有界收敛，即证 (4)。

## 水平平均与跨层平均

固定小正数 $R$，取光滑非负概率密度 $\phi_R$ 支撑在半径 $R$ 的平面圆盘中。先用未截幅的读数
$$
               L_h=\int\phi_R(y)\,\tau_y F_h\,d^2y .
$$
$\tau_y$ 是体读数的水平平移。固定 $h$ 时所有读数离平面有正距，可在通量的固定截断表达式中交换积分，再用[通量稿](flux.md)的一致误差去截断。由[乘积稿 (1)、(5)](product.md)，
$$
 \begin{aligned}
  \mathcal R_\nu(f)u_{L_hG}
    &= u_G \int \phi_R(y)\bigg[
          f(y)V_y\mathcal R_\nu(1)U_h
           +\sum_{i=1}^2(\partial_i f)(y)V_y Q_{\nu i,h}
                                \bigg]\,d^2y\\
    &\hspace{8mm}+u_{L_h}\mathcal R_\nu(f)u_G+o_{L^2}(1).
 \end{aligned}                                                      \tag{5}
$$
后一乘积趋零。事实上 $u_{L_h}$ 一致有界且趋零于二次范数，由反射
$$
              \langle U_h,V_y U_h\rangle
                    =h^6 b_X\!\left(\sqrt{|y|^2+4h^2}\right)
$$
的水平积分至多 $C h^2$。相同估计适用于任何固定紧支光滑权。故在 $\nu=a$ 时 (5) 中 $f(y)$ 所乘的水平导数项，分部积分后亦趋零。斜率项由 (3)、(4) 可将各 $Q$ 换成其均值。

在 $\nu=3$ 时，常速项使用 $\mathcal R_3(1)U_h=-A U_h$。对 $h,h'>0$，有
$$
       \left|\langle A U_h,V_y A U_{h'}\rangle\right|
           \le C h^3(h')^3 (|y|+h+h')^{-8}.
$$
这是正时间半群、反射及[分离核的二阶导数](../../stress/kernel.md)，与[伸缩稿 (4)](generator.md)同理。用固定的 $\phi_R f$ 作两侧水平平均后，绝对值至多
$$
           C_{R,f}\left(\min(h,h')/\max(h,h')\right)^3 .
$$
故沿 $h_l$ 各项除以 $c_{h_l}$ 后取前 $N$ 项的算术平均，该常速项的二次范数至多 $C_{R,f} N^{-1/2}$。其余项用上段极限。所得读数平均的响应在切向极限为
$$
            \frac{u_G}{2}\int\phi_R(y)\partial_a f(y)\,d^2y ,
$$
法向极限为零。

## 同时令体读数的上确界消失

仍固定 $R$。把 $L_h$ 截幅到 $[-(h/R)^{1/4},(h/R)^{1/4}]$，记作 $\widetilde L_h$。有
$$
               \|\widetilde L_h-L_h\|_2=O_{R,m}(h^m)
                      \qquad\text{对每个固定 }m>0.                  \tag{6}
$$
取 $d=\sqrt{Rh}$，把水平积分按边长 $d$ 的方片拆分，片权为 $w_i$，故 $\sum w_i=1$、$\max w_i\le C_R d^2/R^2$。染为固定多色，使同色片的 $4d$ 邻域分离。对同色片依次给出此前片内的全部积分读数，当前片的条件均值绝对值至多 $C(h/d)^3 w_i$。这是[点插入 (1)](../../local/point.md)对此前读数的任一有界测试所得，因其支撑在当前片各点半径 $d$ 以外。各项的绝对值至多 $C w_i$。减去所示条件均值后的鞅差和，按有界差指数估计，偏差 $c(h/R)^{1/4}$ 的尾概率至多 $2\exp(-c_R(R/h)^{1/2})$。条件均值总量更小。各色相加即得 (6)。

说明截幅不损失 (5)。对 $J_h=(\widetilde L_h-L_h)G$，支撑落在某个固定紧盒内，高度至少 $c h$，上确界有界。对 $t\ll h$、$B\gg1$，由[通量稿 (3)–(5)](flux.md)得
$$
     \|\mathcal R_\nu(f)u_{J_h}\|_2
         \le C\left[
          h^{-2}(t/h)^\kappa+
          t^{\kappa-1} B^{-2\kappa}
          +B^3 t^{-3}\|J_h\|_2\right].                              \tag{7}
$$
第一项在固定有界区覆盖 $O(h^{-2})$ 枚半宽 $c' h$ 面块，从高度 $t$ 积至零。无穷远的各环用 (3) 和一次增长权，取高度差时只用有界梯度。第二项是高度 $t$ 在水平半径 $B$ 以外的尾。第三项在其内直接用 $O(t^{-3})$ 壳代表及条件期望压缩。取 $t=h^{1+3/\kappa}$、$B=t^{-1/\kappa}$，再用 (6)，即知 (7) 趋零。

因而对固定 $R$ 可取
$$
         H_{R,N}=\frac1N\sum_{l=l_0}^{l_0+N-1}
                          \frac{\widetilde L_{h_l}}{c_{h_l}},
                         \qquad h_{l_0}<R/10 .
$$
$N\to\infty$ 时其上确界趋零，响应仍有前段给出的极限。最后取 $R\downarrow0$，对固定有限组权选足够大的 $N=N(R)$，得 (2)。平移给一般 $y_0$。

本页指出若 (1) 成立，则不可闭性可以在任意小处产生，且对任意远读数保留。尚未证明实际切线的这个伴随必有非零定义向量。
