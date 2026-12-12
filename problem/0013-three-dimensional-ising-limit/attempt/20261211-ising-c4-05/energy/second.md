# 分离法向通量的二阶型及全平面交换式

**ising-c4-05，条件证明。** 用[真面链式法则 (1)](chain.md)、[两点核 (1)–(3)](kernel.md)、[局部估计 (2)、(5)](block.md)及其输入。$F,G$ 是正高度紧支有界实读数，$u_F=E[F\mid\xi]$。$L_f=-\mathcal R_3(f)$，$M$ 是正参考磁平均 $H$ 的能量测度，$b_F$ 是相对梯度。$f,g$ 为光滑紧支实面权。记
$$
    D(f,g;F,G)=\langle L_f u_F,L_g u_G\rangle
                         -\langle L_f u_G,L_g u_F\rangle .
$$
这里均为二阶空间内积，不预设算子乘积有公共定义域。

**结论。** 若 $f,g$ 支撑相距严格正，则
$$
 \boxed{\begin{aligned}
  \langle L_f u_F,L_g u_G\rangle
    =E\iint f(z)g(y)\big[
       c_F(y,z)c_G(y,z)-2k(y,z)b_F(z)b_G(y)
                   \big] M(dy)M(dz).
 \end{aligned}}                                                    \tag{1}
$$
而对任意 $f,g$，写 $\Delta_{FG}(z,y)=b_F(z)b_G(y)-b_G(z)b_F(y)$，有
$$
 \boxed{\quad
 D(f,g;F,G)=-E\iint (f(z)g(y)-g(z)f(y))
                k(y,z)\Delta_{FG}(z,y)\,M(dy)M(dz).
 \quad}                                                           \tag{2}
$$
右边绝对可积，没有额外对角项。取 $f\to1,g\to z_i$ 的共同截断，左侧为 $\langle u_F,\partial_i u_G\rangle$ 的极限公式，$\partial_i$ 按平移读数支撑取实导数。详见末节。

## 在第一端保留正高度

写 $W=T(f,t)$，高度 $t>0$ 小于两权距离及两读数最低高度的十分之一。按应力的分离壳表示，这是固定 $t$ 时有界、正高度的读数。记
$$
       C_t(F)=\Gamma_\xi(W,F)=u_{WF}-u_W u_F .
$$
当 $t\downarrow0$，$C_t(F)\to-L_f u_F$ 于二阶空间。由[链式法则 (1)](chain.md)及[随机测度 (1)](measure.md)，
$$
 \begin{aligned}
 \langle C_t(F), L_g u_G\rangle
    &= E[M_g(WF,G)-u_W M_g(F,G)-u_F M_g(W,G)]\\
    &=\lim_{h\downarrow0} d(h)\int g(y)
         E[\Gamma_\xi(B,G)\,\kappa_\xi(B,W,F)]\,d^2y ,
                         \qquad B=A_h^y .
 \end{aligned}                                                     \tag{3}
$$
第二行只用条件三点截断的展开，此时 $t$ 固定，三个预测乘子均有界。对每个小 $h$，$B$ 的正高度分离小壳不碰到 $W,F,G$，在所用各项都可作为 $B$ 的替身。

记 $P_f(F,B)=L_f u_{FB}-u_F L_f u_B-u_B L_f u_F$。由[局部稿 (5)](block.md)，(3) 被积式中的 $\kappa_\xi(B,W,F)$ 换成 $-P_f(F,B)$，二阶误差 $O(h^{3/2}t^\kappa)$。另一个因子 $\Gamma_\xi(B,G)$ 在二阶中为 $O(h^{3/2})$，$d(h)\asymp h^{-3}$。因此右边换后总费用 $O(t^\kappa)$，常数不依赖小 $h$。先令 $h\downarrow0$ 取上下极限，再令 $t\downarrow0$，即得
$$
 \langle L_f u_F,L_g u_G\rangle
       =\lim_{h\downarrow0}d(h)\int g(y)
                        E[\Gamma_\xi(B,G) P_f(F,B)]\,d^2y .        \tag{4}
$$

## 第二次链式法则

固定 $h,y$。为书写简洁，在预测函数的多项式表达式中，以 $\partial_z u_J=b_J(z)$ 按乘积求导。这里只表示[单梯度分解 (1)](rank.md)及[链式法则 (1)](chain.md)的代数记号，不声称有改变单个连续面点的方向导数。令
$$
    C_B(G)=\Gamma_\xi(B,G)=u_{BG}-u_Bu_G,\qquad
    \partial_z C_B(G)=b_{BG}(z)-u_B b_G(z)-u_G b_B(z).
$$
将 (4) 中 $P_f$ 展开为三项，分别把 $C_B(G)$、$u_F C_B(G)$、$u_B C_B(G)$ 作为测试，用链式法则整理得
$$
 E[C_B(G) P_f(F,B)]
       =E\int f(z)\left[
           (\partial_z C_B(G))(\partial_z C_B(F))
                      -2 C_B(G)b_B(z)b_F(z)
               \right] M(dz).                                     \tag{5}
$$
由有限窗的三点展开和[两点核 (1)](kernel.md)，
$$
      \frac{b_B(z)}{w_h(y)}\to k(y,z),\qquad
      \frac{\partial_z C_B(F)}{w_h(y)}\to c_F(y,z),\qquad
      \frac{C_B(G)}{w_h(y)}\to b_G(y) .
$$
收敛对两权的紧支撑一致，且有确定上盖和连续版本。这里前两项在固定 $h$ 时先将 $z$ 处的磁窗宽度趋零，再令 $h$ 趋零。由两点核的联合收敛，次序合法。对 $y$ 积分时可先用这些有限宽度表达式选取联合可测版本，固定 $y$ 的等式按 Fubini 使用。

在 (4) 中代入 (5)。$d(h)w_h(y)^2\,d^2y$ 沿共同子列局部弱收敛到 $M(dy)$，其局部质量和 $M$ 的局部质量均有一致高矩。故按连续性和一致可积性即可传极限，证 (1)。

## 去掉两权分离的要求

若两权分离，在 (1) 中交换 $F,G$，条件三点项恰好消去，再交换 $z,y$ 平均即得 (2)。对一般紧支光滑权，右端仍绝对可积。确实在固定紧片上
$$
     |\Delta_{FG}(z,y)|\le C |z-y|^\eta,\qquad
     E[k(y,z)M(dy)M(dz)]\le C|z-y|^{-3}\,d^2y\,d^2z
$$
由[单梯度 (2)](rank.md)及[两点核 (2)](kernel.md)。权的差额再给 $O(|z-y|)$，因此 $|z-y|\le s$ 的费用 $O(s^\eta)$。以下核对左边没有漏掉支在对角的分布。

在固定紧片上以宽 $s$ 的方片取有界重数光滑分割 $\chi_i$，中心 $x_i$，权和梯度分别至多 $C,C/s$。分割后的 $f_i=f\chi_i$、$g_i=g\chi_i$ 在该尺度有一致界。若 $|x_i-x_j|\le C_0s$，由[局部估计 (2)](block.md)，对任意支在这两片内、分别有同样尺度界的 $a_i,b_j$，
$$
             |D(a_i,b_j;F,G)|\le C s^{1+\eta}.
$$
确实，两处的 $L$ 在二阶范数中各为 $O(s^{1/2})$，都可将 $F,G$ 响应换成 $b_F(x_i),b_G(x_i)$ 乘同一 $H$ 的响应，费用分别为 $O(s^{1/2+\eta})$，第二片的系数另用 Hölder 性。两个首项在交换式中相消。

近对的 $f_i$ 可换为 $f(x_i)\chi_i$，余项按上段再多一因子 $s$，因 $\|f_i-f(x_i)\chi_i\|_\infty+s\|\nabla(f_i-f(x_i)\chi_i)\|_\infty=O(s)$。$g_j$ 同理。对 $(i,j)$ 与 $(j,i)$ 共同求和，常系数之差 $f(x_i)g(x_j)-g(x_i)f(x_j)$ 也是 $O(s)$，其余每项仍有 $O(s^{1+\eta})$。按 $O(s^{-2})$ 对求和，近对费用趋零。远对可用分离式，取 $C_0$ 足够大。右侧的近对同样交换 $i,j$ 后只在两点距 $O(s)$ 内，受前述绝对积分上盖控制。令 $s\downarrow0$ 证 (2)。

## 水平平移

记 $f_R=\chi(\cdot/R)$，$\chi$ 光滑紧支且在单位圆盘内为一，$g_R(z)=z_i f_R(z)$，$i=1,2$。则
$$
        \lim_{R\to\infty}D(f_R,g_R;F,G)
                            =\langle u_F,\partial_i u_G\rangle .    \tag{6}
$$
先用[通量稿 (3)–(5)](../../20261211-conformal-locality/choice/comparison/flux.md)的远环求和得 $L_{f_R}\to A$ 和 $L_{g_R}\to B_i:=L_{z_i}$，只在每个固定读数上取二阶极限。对正高度光滑磁柱函数，该稿末节的刚体公式给 $-B_i$ 是按 $(v_3,v_i)=(z_i,-t)$ 旋转读数的导数，$-A$ 是法向平移导数。两次导数可对分离磁配对计算。旋转速度矩阵作用在法向单位向量上等于 $-e_i$，故 $[A,B_i]=\partial_i$ 于这些矩阵元上。对磁多项式可用[分离刚体平移](../../20261211-conformal-locality/local/translation.md)的有界壳替代导数，也可先用有界光滑有限维柱函数，在旋转和平移时直接微分磁窗并用 Wick 高矩。由两生成元的对称性得到 (6)。任意有界读数作同上界柱函数逼近，用通量稿的固定截断与一致远尾传递即可。

所以 (2) 的右侧用 $(f_R,g_R)$ 截断时，给出平移矩阵元的实积分表达。此处仅取共同截断极限，未把两份仿射权各自的项拆成全平面绝对积分。
